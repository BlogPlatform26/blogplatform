from io import BytesIO
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.files.storage import InMemoryStorage, default_storage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from blog.models import Category, Post, PostImage


def photo(number):
    data = BytesIO()
    Image.new("RGB", (4, 3), (number, 50, 90)).save(data, format="PNG")
    return SimpleUploadedFile(f"photo{number}.png", data.getvalue(), content_type="image/png")


@override_settings(STORAGES={
    "default": {"BACKEND": "django.core.files.storage.InMemoryStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
})
class GalleryTests(TestCase):
    def setUp(self):
        self.assertIsInstance(default_storage, InMemoryStorage)
        self.user = get_user_model().objects.create_user(username="gallery-author")
        self.client.force_login(self.user)
        self.category = Category.objects.create(name="Gallery", slug="gallery", group="znanje")
        self.post = Post.objects.create(author=self.user, title="Original", status="draft", content="Original")
        self.main = default_storage.save("main.png", ContentFile(photo(0).read()))
        Post.objects.filter(pk=self.post.pk).update(image=self.main)
        self.old = PostImage.objects.create(post=self.post, image=photo(1))
        self.direct = reverse("edit_post", args=[self.post.pk])
        self.settings = reverse("blog_settings") + "?tab=postovi&post_filter="
        self.new = self.settings + "new"
        self.edit = self.settings + f"edit&post_id={self.post.pk}"

    def submit(self, url, images, **overrides):
        data = dict(title="New title", content="<p>New text</p>", images=images,
                    category=self.category.pk, save_draft="1")
        if url == self.edit:
            del data["save_draft"]
            data.update(update_post_id=self.post.pk, save_as_draft="1")
        data.update(overrides)
        return self.client.post(url, data)

    def rejected(self, url, response):
        self.assertEqual(response.status_code, 200)
        form = response.context["form" if url == self.direct else "post_form"]
        self.assertIn("images", form.errors)
        self.assertContains(response, 'aria-describedby="galleryError"')
        self.assertContains(response, 'id="galleryError"', count=1)
        self.assertContains(response, "New title")
        self.assertEqual(Post.objects.count(), 1)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Original")
        self.assertEqual(self.post.image.name, self.main)
        self.assertEqual(list(self.post.images.values_list("pk", flat=True)), [self.old.pk])
        self.assertTrue(default_storage.exists(self.main))
        self.assertTrue(default_storage.exists(self.old.image.name))

    def test_bad_middle_file_blocks_creation_and_pending_deletions(self):
        for url in (self.new, self.direct, self.edit):
            with self.subTest(url=url):
                bad = SimpleUploadedFile("bad.png", b"broken", content_type="image/png")
                response = self.submit(url, [photo(2), bad, photo(3)], delete_image="on",
                                       delete_post_images=[self.old.pk], delete_post_image_ids=[self.old.pk])
                self.rejected(url, response)
                self.assertContains(response, "Slika 2")

    def test_six_files_in_one_picker_are_rejected(self):
        for url in (self.new, self.direct, self.edit):
            with self.subTest(url=url):
                response = self.submit(url, [photo(i) for i in range(6)])
                self.rejected(url, response)
                self.assertContains(response, "5 slika")

    @patch.dict("os.environ", {"MAX_IMAGE_UPLOAD_SIZE_MB": "1"})
    def test_size_limit_applies_to_each_file_on_autosave_retry(self):
        large = SimpleUploadedFile("large.png", photo(3).read() + bytes(1024 * 1024), content_type="image/png")
        response = self.submit(self.new, [photo(2), large], autosave_draft_id=self.post.pk)
        self.rejected(self.new, response)
        self.assertContains(response, "1MB")

    def test_exact_limit_keeps_order_and_edit_can_add_to_existing_gallery(self):
        for url in (self.new, self.direct, self.edit):
            with self.subTest(url=url):
                images = [photo(i) for i in range(2, 7)]
                expected = [file.read() for file in images]
                for file in images:
                    file.seek(0)
                response = self.submit(url, images)
                self.assertRedirects(response, self.settings + "draft", fetch_redirect_response=False)
                saved = Post.objects.exclude(pk=self.post.pk).get() if url == self.new else self.post
                rows = list(saved.images.order_by("pk"))
                self.assertEqual([item.image.read() for item in rows[-5:]], expected)
                if url != self.new:
                    self.assertEqual(rows[0].pk, self.old.pk)

    def test_gallery_failure_rolls_back_dashboard_creation(self):
        with patch("blog.services.PostImage.objects.create", side_effect=RuntimeError("storage unavailable")):
            with self.assertRaisesRegex(RuntimeError, "storage unavailable"):
                self.submit(self.new, [photo(2)])
        self.assertEqual(Post.objects.count(), 1)
