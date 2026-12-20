from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils.html import escape

from blog.models import Comment, Post


class DeleteConfirmationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = get_user_model().objects.create_user(username="confirm_owner")
        cls.reader = get_user_model().objects.create_user(username="confirm_reader")
        cls.post = Post.objects.create(author=cls.owner, title="Test post", content="Body", status="published")
        cls.comment = Comment.objects.create(author=cls.reader, post=cls.post, content="<b>Comment</b>")
        cls.post_url = reverse("delete_post", args=[cls.post.pk])
        cls.comment_url = reverse("delete_comment", args=[cls.comment.pk])
        cls.public_url = reverse("post_detail_slug", args=[cls.post.pk, "test-post"])

    def assert_confirmation(self, url, preview, target):
        response = self.client.get(url)
        self.assertContains(response, 'content="width=device-width, initial-scale=1"')
        self.assertContains(response, f"<blockquote>{escape(preview)}</blockquote>")
        self.assertContains(response, f'<a href="{escape(target)}">Odustani</a>')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertLess(response.content.index(b"Odustani"), response.content.index(b'type="submit"'))

    def test_published_cancel_links(self):
        self.client.force_login(self.owner)
        self.assert_confirmation(self.post_url, self.post.title, self.public_url)
        self.client.force_login(self.reader)
        self.assert_confirmation(self.comment_url, self.comment.content, f"{self.public_url}#comment-{self.comment.pk}")
        self.assertTrue(Comment.objects.filter(pk=self.comment.pk).exists())

    def test_nonpublic_cancel_returns_owner_to_matching_filter(self):
        self.client.force_login(self.owner)
        for status in ("draft", "scheduled", "deleted"):
            with self.subTest(status=status):
                title = "<script>" + "x" * 180
                Post.objects.filter(pk=self.post.pk).update(status=status, title=title)
                target = reverse("blog_settings") + "?tab=postovi&post_filter=" + status
                self.assert_confirmation(self.post_url, title, target)
                self.assertEqual(self.client.get(target).status_code, 200)
                self.post.refresh_from_db()
                self.assertEqual(self.post.status, status)

    def test_comment_on_withdrawn_post_has_no_private_destination(self):
        Post.objects.filter(pk=self.post.pk).update(status="draft")
        self.client.force_login(self.reader)
        self.assert_confirmation(self.comment_url, self.comment.content, reverse("home"))

    def test_guest_and_wrong_owner_cannot_confirm_or_delete(self):
        for url, other in ((self.post_url, self.reader), (self.comment_url, self.owner)):
            self.client.logout()
            self.assertEqual(self.client.get(url).status_code, 302)
            self.client.force_login(other)
            self.assertEqual(self.client.get(url).status_code, 404)
            self.assertEqual(self.client.post(url).status_code, 404)
        self.assertTrue(Comment.objects.filter(pk=self.comment.pk).exists())
        self.assertTrue(Post.objects.filter(pk=self.post.pk).exists())
