from tempfile import TemporaryDirectory

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from blog.models import Category, Post


def video_upload(name="video.mp4", brand=b"isom"):
    return SimpleUploadedFile(
        name, b"\x00\x00\x00\x10ftyp" + brand + b"\x00" * 4 + b"\x00\x00\x00\x09mdat\x00\x00\x00\x00\x09moov\x00",
    )


class PostVideoUploadTests(TestCase):
    def setUp(self):
        media = self.enterContext(TemporaryDirectory())
        self.enterContext(self.settings(MEDIA_ROOT=media))
        self.author = User.objects.create_user(username="video_author")
        self.category = Category.objects.create(name="Video", slug="video")
        self.client.force_login(self.author)
        self.settings_url = reverse("blog_settings") + "?tab=postovi&post_filter=new"

    def post_data(self, title="Video objava", content="<p>Prije [video:1] poslije</p>"):
        return {"title": title, "content": content, "category": self.category.pk}

    def test_publishes_files_at_their_markers_and_keeps_youtube(self):
        response = self.client.post(self.settings_url, {
            **self.post_data(content='<p>Prije [video:1] poslije <a title="[video:3]" href="/">Link</a></p>'),
            "publish_post": "1",
            "video_1": video_upload(),
            "video_3": video_upload("telefon.MOV", b"qt  "),
            "video_url": "https://youtu.be/dQw4w9WgXcQ",
        })
        self.assertEqual(response.status_code, 302)
        post = Post.objects.get(author=self.author)
        first, third = post.videos.all()
        self.assertEqual([first.position, third.position], [1, 3])
        self.assertTrue(third.file.name.endswith(".mov"))

        page = self.client.get(reverse("post_detail_slug", args=[post.pk, "video-objava"]))
        self.assertContains(page, first.file.url)
        self.assertContains(page, 'controls playsinline preload="metadata"', count=2)
        html = page.content.decode()
        self.assertLess(html.index("Prije "), html.index(first.file.url))
        self.assertLess(html.index(first.file.url), html.index(" poslije"))
        self.assertLess(html.index(" poslije"), html.index(third.file.url))
        self.assertContains(page, 'title="[video:3]"')
        self.assertContains(page, 'src="https://www.youtube.com/embed/dQw4w9WgXcQ"')
        blog = self.client.get(reverse("user_blog", args=[self.author.username]))
        self.assertContains(blog, first.file.url)

    def test_draft_upload_can_be_replaced_and_removed_without_shifting_slots(self):
        response = self.client.post(reverse("create_post"), {
            **self.post_data(content=""),
            "save_draft": "1",
            "video_1": video_upload(),
            "video_2": video_upload(),
        })
        self.assertEqual(response.status_code, 302)
        post = Post.objects.get(author=self.author)
        self.assertEqual(post.status, "draft")
        first, second = post.videos.all()
        edit_url = reverse("blog_settings") + f"?tab=postovi&post_filter=edit&post_id={post.pk}"
        self.assertContains(self.client.get(edit_url), 'name="video_1-clear"')

        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(edit_url, {
                **self.post_data(content="<p>[video:2]</p>"),
                "update_post_id": post.pk,
                "video_1-clear": "on",
                "video_2": video_upload(),
            })
        self.assertEqual(response.status_code, 302)
        replacement = post.videos.get()
        self.assertEqual(replacement.position, 2)
        self.assertNotEqual(second.file.name, replacement.file.name)
        self.assertFalse(first.file.storage.exists(first.file.name))
        self.assertFalse(second.file.storage.exists(second.file.name))
        self.assertTrue(replacement.file.storage.exists(replacement.file.name))

    def test_rejects_nonvideo_upload_without_creating_a_post(self):
        response = self.client.post(self.settings_url, {
            **self.post_data(),
            "publish_post": "1",
            "video_1": SimpleUploadedFile("document.mp4", b"<html>not a video</html>"),
        })
        self.assertContains(response, "Odaberi video u formatu MP4 ili MOV.")
        self.assertFalse(Post.objects.filter(author=self.author).exists())
