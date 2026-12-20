from datetime import timedelta
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.files.storage import InMemoryStorage, default_storage
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from blog.models import Category, Post, PostImage


@override_settings(STORAGES={
    "default": {"BACKEND": "django.core.files.storage.InMemoryStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
})
class PostActionTests(TestCase):
    def setUp(self):
        self.assertIsInstance(default_storage, InMemoryStorage)
        self.author = get_user_model().objects.create_user(username="action-author")
        self.client.force_login(self.author)
        self.category = Category.objects.create(name="Action", slug="action", group="znanje")
        self.post = Post.objects.create(author=self.author, title="Original", status="draft", content="Original")
        self.main = default_storage.save("main.jpg", ContentFile(b"main"))
        self.extra = default_storage.save("extra.jpg", ContentFile(b"extra"))
        Post.objects.filter(pk=self.post.pk).update(image=self.main)
        self.image = PostImage.objects.create(post=self.post, image=self.extra)
        self.direct = reverse("edit_post", args=[self.post.pk])
        self.settings = reverse("blog_settings") + "?tab=postovi&post_filter="
        self.dashboard = self.settings + f"edit&post_id={self.post.pk}"

    def edit_data(self, dashboard):
        actions = ({"update_post_id": self.post.pk, "save_as_draft": "0", "delete_post_images": [self.image.pk]}
                   if dashboard else {"publish_post": "1", "delete_post_image_ids": [self.image.pk]})
        return dict(actions, title="Revision", content="<p>Revised</p>", delete_image="on", category=self.category.pk)

    def assert_original(self):
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Original")
        self.assertEqual(self.post.image.name, self.main)
        self.assertTrue(self.post.images.filter(pk=self.image.pk).exists())
        self.assertTrue(default_storage.exists(self.main))
        self.assertTrue(default_storage.exists(self.extra))

    def test_invalid_video_and_missing_publication_category_preserve_both_images(self):
        for url in (self.direct, self.dashboard):
            for field, value in (("video_url", "https://example.invalid/video"), ("category", "")):
                with self.subTest(url=url, field=field):
                    data = self.edit_data(url == self.dashboard)
                    data[field] = value
                    response = self.client.post(url, data)
                    self.assertEqual(response.status_code, 200)
                    self.assertIn(field, response.context["form" if url == self.direct else "post_form"].errors)
                    self.assert_original()
                    self.assertContains(response, self.main)
                    self.assertContains(response, self.extra)

    def test_edit_controls_and_return_after_rejected_publish(self):
        for url in (self.direct, self.dashboard):
            with self.subTest(url=url):
                response = self.client.get(url)
                for field in ("id_title", "id_content", "id_tags_input", "id_publish_at", "editImages"):
                    self.assertContains(response, f'for="{field}"')
                    self.assertContains(response, f'id="{field}"', count=1)
                self.assertContains(response, " glavnu sliku</span>")
                self.assertContains(response, " dodatnu sliku 1</span>")
        draft_link = self.settings.replace("&", "&amp;") + "draft"
        self.assertContains(self.client.get(self.direct), f'href="{draft_link}"')
        rejected = self.client.post(self.direct, dict(self.edit_data(False), category=""))
        self.assertContains(rejected, f'href="{draft_link}"')
        self.assert_original()

    def test_existing_missing_file_does_not_block_edit_or_explicit_removal(self):
        Post.objects.filter(pk=self.post.pk).update(image="missing.jpg")
        for url in (self.direct, self.dashboard):
            with self.subTest(url=url):
                data = self.edit_data(url == self.dashboard)
                data.pop("delete_image")
                data.pop("delete_post_images" if url == self.dashboard else "delete_post_image_ids")
                response = self.client.post(url, data)
                self.assertEqual(response.status_code, 302)
                self.post.refresh_from_db()
                self.assertEqual(self.post.image.name, "missing.jpg")
                self.assertEqual(self.post.title, "Revision")
                self.assertTrue(self.post.images.filter(pk=self.image.pk).exists())
        data = self.edit_data(False)
        data.pop("delete_post_image_ids")
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(self.direct, data)
            self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertFalse(self.post.image)
        self.assertTrue(default_storage.exists(self.extra))

    def test_invalid_replacement_does_not_bypass_image_validation(self):
        from django.core.files.uploadedfile import SimpleUploadedFile

        for url in (self.direct, self.dashboard):
            with self.subTest(url=url):
                invalid = SimpleUploadedFile("new.jpg", b"invalid", content_type="image/jpeg")
                response = self.client.post(url, dict(self.edit_data(url == self.dashboard), image=invalid))
                self.assertEqual(response.status_code, 200)
                self.assertIn("image", response.context["form" if url == self.direct else "post_form"].errors)
                self.assert_original()

    def test_edit_rollback_preserves_records_and_files(self):
        for url in (self.direct, self.dashboard):
            with self.subTest(url=url):
                with self.captureOnCommitCallbacks(execute=True):
                    with patch("blog.services.Tag.objects.get_or_create", side_effect=RuntimeError("test rollback")):
                        with self.assertRaisesRegex(RuntimeError, "test rollback"):
                            self.client.post(url, dict(self.edit_data(url == self.dashboard), tags_input="example"))
                self.assert_original()

    def test_successful_removal_waits_for_commit_and_only_targets_this_post(self):
        other = Post.objects.create(author=self.author, title="Other", content="Other", status="draft")
        keep = PostImage.objects.create(post=other, image="other.jpg")
        data = self.edit_data(False)
        data["delete_post_image_ids"].append(keep.pk)
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(self.direct, data)
            self.assertEqual(response.status_code, 302)
            self.assertTrue(default_storage.exists(self.main))
            self.assertTrue(default_storage.exists(self.extra))
        self.post.refresh_from_db()
        self.assertFalse(self.post.image)
        self.assertFalse(self.post.images.exists())
        self.assertTrue(other.images.filter(pk=keep.pk).exists())
        self.assertFalse(default_storage.exists(self.main))
        self.assertFalse(default_storage.exists(self.extra))

    def test_dashboard_removal_preserves_another_posts_reference(self):
        other = Post.objects.create(author=self.author, title="Other", content="Other", status="draft")
        PostImage.objects.create(post=other, image=self.main)
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(self.dashboard, self.edit_data(True))
            self.assertEqual(response.status_code, 302)
        self.assertTrue(default_storage.exists(self.main))
        self.assertFalse(default_storage.exists(self.extra))

    def test_direct_creation_destinations_and_schedule_readback(self):
        when = (timezone.localtime() + timedelta(days=3)).strftime("%Y-%m-%dT%H:%M")
        for status, action, destination in (
            ("draft", {"save_draft": "1"}, self.settings + "draft"),
            ("scheduled", {"publish_post": "1", "publish_at": when}, self.settings + "scheduled"),
            ("published", {"publish_post": "1"}, reverse("home")),
        ):
            with self.subTest(status=status):
                data = dict(action, title=status, content="Content", category=self.category.pk)
                response = self.client.post(reverse("create_post"), data)
                self.assertRedirects(response, destination, fetch_redirect_response=False)
                saved = Post.objects.get(author=self.author, title=status)
                self.assertEqual(saved.status, status)
                if status == "scheduled":
                    self.assertEqual(timezone.localtime(saved.publish_at).strftime("%Y-%m-%dT%H:%M"), when)
