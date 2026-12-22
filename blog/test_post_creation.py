import re
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from blog.models import Category, Post, PostCreation


class PostCreationTests(TestCase):
    def setUp(self):
        self.author = get_user_model().objects.create_user(username="creation")
        self.client.force_login(self.author)
        self.direct = reverse("create_post")
        self.dashboard = reverse("blog_settings") + "?tab=postovi&post_filter=new"
        self.autosave = reverse("autosave_post_draft")
        self.category = Category.objects.create(name="QA", slug="qa", group="znanje")
        self.data = dict(title="Same title", content="<p>Saved</p>", save_draft="1")

    def key(self, response):
        keys = re.findall(r'name="creation_key" value="([a-f0-9]{32})"', response.content.decode())
        self.assertEqual(len(keys), 1)
        return keys[0]

    def test_forms_reject_replays_and_preserve_pending_input_and_original(self):
        for url in (self.direct, self.dashboard):
            with self.subTest(url=url):
                key = self.key(self.client.get(url))
                data = dict(self.data, creation_key=key)
                invalid = self.client.post(url, dict(data, video_url="wrong"))
                self.assertEqual(self.key(invalid), key)
                self.assertFalse(PostCreation.objects.filter(key=key).exists())
                self.assertEqual(self.client.post(url, data).status_code, 302)
                post = PostCreation.objects.get(author=self.author, key=key).post
                for title in ("Same title", "Keep pending text"):
                    replay = self.client.post(url, dict(data, title=title, editor_revision="a" * 32))
                    self.assertContains(replay, 'post-creation-conflict" role="alert" tabindex="-1" autofocus')
                    self.assertContains(replay, title)
                    self.assertEqual(self.key(replay), key)
                    target = reverse("edit_post", args=[post.pk]) if url == self.direct else f"post_id={post.pk}"
                    self.assertContains(replay, target)
                    self.assertNotIn("a" * 32, self.client.session.get("saved_editor_revisions", []))
                post.refresh_from_db()
                self.assertEqual(post.title, "Same title")
                new_key = self.key(self.client.get(url))
                self.assertNotEqual(new_key, key)
                self.assertEqual(self.client.post(url, dict(data, creation_key=new_key)).status_code, 302)
        self.assertEqual(Post.objects.count(), 4)

    def test_shared_dashboard_revision_blocks_cross_tab_publish_and_is_scoped_to_author(self):
        data = dict(self.data, local_draft_revision="b" * 32, creation_key="c" * 32)
        self.assertEqual(self.client.post(self.dashboard, data).status_code, 302)
        data.pop("save_draft")
        data.update(publish_post="1", category=self.category.pk, creation_key="d" * 32)
        self.assertContains(self.client.post(self.dashboard, data), "post-creation-conflict")
        self.assertEqual(Post.objects.get().status, "draft")
        self.client.force_login(get_user_model().objects.create_user(username="different"))
        self.assertEqual(self.client.post(self.dashboard, data).status_code, 302)
        self.assertEqual(Post.objects.filter(status="published").count(), 1)

    def test_creation_rolls_back_on_error_and_accepts_retry(self):
        data = dict(self.data, creation_key="e" * 32)
        with patch("blog.services.apply_tags_to_post", side_effect=RuntimeError("write failed")):
            with self.assertRaises(RuntimeError):
                self.client.post(self.direct, data)
        self.assertFalse(PostCreation.objects.exists())
        self.assertFalse(Post.objects.exists())
        self.assertEqual(self.client.post(self.direct, data).status_code, 302)
        self.assertEqual(PostCreation.objects.get().post, Post.objects.get())

    def test_keyed_autosave_conflicts_without_draft_id_but_can_update_the_saved_row(self):
        data = dict(self.data, creation_key="f" * 32)
        saved = self.client.post(self.autosave, data).json()
        replay = self.client.post(self.autosave, data)
        self.assertEqual(replay.status_code, 409)
        self.assertTrue(replay.json()["conflict"])
        self.assertContains(self.client.post(self.dashboard, data), "post-creation-conflict")
        data.update(autosave_draft_id=saved["draft_id"], edit_version=saved["edit_version"], title="Updated")
        self.assertEqual(self.client.post(self.dashboard, data).status_code, 302)
        self.assertEqual(Post.objects.get().title, "Updated")
        self.assertEqual(PostCreation.objects.count(), 1)
