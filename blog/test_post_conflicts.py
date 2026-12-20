import re

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from blog.models import Post, PostImage, Tag


class PostConflictTests(TestCase):
    def setUp(self):
        self.author = get_user_model().objects.create_user(username="qa-conflict")
        self.client.force_login(self.author)
        self.post = Post.objects.create(author=self.author, title="Original", content="Original")
        self.direct = reverse("edit_post", args=[self.post.pk])
        self.new = reverse("blog_settings") + "?tab=postovi&post_filter=new"
        self.dashboard = reverse("blog_settings") + f"?tab=postovi&post_filter=edit&post_id={self.post.pk}"

    def version(self, response):
        versions = re.findall(r'name="edit_version" value="([a-f0-9]{64})"', response.content.decode())
        self.assertEqual(len(versions), 1)
        return versions[0]

    def data(self, url, title, version):
        data = {"title": title, "content": "<p>Body</p>", "edit_version": version}
        if url == self.dashboard:
            data.update(update_post_id=self.post.pk, save_as_draft="1")
        else:
            data.update(save_draft="1")
        return data

    def test_editors_preserve_newer_version_and_return_bound_stale_text(self):
        for first, second in [(self.direct, self.dashboard), (self.dashboard, self.direct)]:
            with self.subTest(first=first):
                version = self.version(self.client.get(first))
                self.assertEqual(self.version(self.client.get(second)), version)
                title = "Saved " + first
                self.assertEqual(self.client.post(first, self.data(first, title, version)).status_code, 302)
                data = self.data(second, "Stale title", version)
                data.update(editor_revision="a" * 32, tags_input="stale")
                for attempt in range(2):
                    response = self.client.post(second, data)
                    self.assertContains(response, "Otvori spremljeni post")
                    self.assertContains(response, 'role="alert" tabindex="-1" autofocus')
                    self.assertNotContains(response, "post_id=" + str(self.post.pk) + "#settingsEditPostForm")
                    self.assertContains(response, "Stale title")
                    self.assertEqual(self.version(response), version)
                    self.assertNotIn("a" * 32, self.client.session.get("saved_editor_revisions", []))
                self.post.refresh_from_db()
                self.assertEqual(self.post.title, title)
                self.assertFalse(self.post.tags.exists())

    def test_validation_retry_does_not_upgrade_stale_version(self):
        version = self.version(self.client.get(self.dashboard))
        Post.objects.filter(pk=self.post.pk).update(status="deleted")
        invalid = self.client.post(self.dashboard, self.data(self.dashboard, " ", version))
        self.assertEqual(self.version(invalid), version)
        retry = self.client.post(self.dashboard, self.data(self.dashboard, "Corrected", version))
        self.assertContains(retry, "Otvori spremljeni post")
        self.post.refresh_from_db()
        self.assertEqual(self.post.status, "deleted")

    def test_tag_and_gallery_only_updates_conflict_but_views_do_not(self):
        version = self.version(self.client.get(self.direct))
        self.post.tags.add(Tag.objects.create(name="newer"))
        response = self.client.post(self.direct, self.data(self.direct, "Old tags", version))
        self.assertContains(response, "Otvori spremljeni post")
        self.assertEqual(self.post.tags.get().name, "newer")
        version = self.version(self.client.get(self.direct))
        extra = PostImage.objects.create(post=self.post, image="synthetic.png")
        data = self.data(self.direct, "Old gallery", version)
        data["delete_post_image_ids"] = [extra.pk]
        self.assertContains(self.client.post(self.direct, data), "Otvori spremljeni post")
        self.assertTrue(self.post.images.filter(pk=extra.pk).exists())
        version = self.version(self.client.get(self.direct))
        Post.objects.filter(pk=self.post.pk).update(views=123)
        response = self.client.post(self.direct, self.data(self.direct, "Fresh", version))
        self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual((self.post.title, self.post.views), ("Fresh", 123))

    def test_versioned_autosave_and_explicit_draft_retry_cannot_overwrite_a_newer_edit(self):
        endpoint = reverse("autosave_post_draft")
        version = self.version(self.client.get(self.direct))
        data = dict(self.data(self.new, "Autosaved", version), autosave_draft_id=self.post.pk)
        saved = self.client.post(endpoint, data).json()
        self.assertNotEqual(saved["edit_version"], version)
        data["title"] = "Outdated"
        self.assertEqual(self.client.post(endpoint, data).status_code, 409)
        self.assertContains(self.client.post(self.new, data), "Otvori spremljeni post")
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Autosaved")
        self.assertEqual(Post.objects.count(), 1)

    def test_published_autosave_does_not_duplicate_on_retry(self):
        version = self.version(self.client.get(self.direct))
        Post.objects.filter(pk=self.post.pk).update(status="published")
        data = dict(self.data(self.new, "Stale retry", version), autosave_draft_id=self.post.pk)
        response = self.client.post(self.new, data)
        self.assertContains(response, "Skica više nije dostupna")
        self.assertEqual(self.version(response), version)
        self.assertContains(response, f'id="autosavedraftId" value="{self.post.pk}"')
        self.assertEqual(self.client.post(reverse("autosave_post_draft"), data).status_code, 409)
        self.assertEqual(Post.objects.get().status, "published")
