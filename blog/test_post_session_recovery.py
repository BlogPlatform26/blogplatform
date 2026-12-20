from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from blog.models import Post


class PostSessionRecoveryTests(TestCase):
    def setUp(self):
        self.owner = get_user_model().objects.create_user(username="recovery", password="qa-only")
        self.post = Post.objects.create(author=self.owner, title="Original", content="Original", status="draft")
        self.new = reverse("create_post")
        self.edit = reverse("edit_post", args=[self.post.pk])
        self.settings = reverse("blog_settings") + "?tab=postovi&post_filter="
        self.settings_edit = self.settings + f"edit&post_id={self.post.pk}"
        self.forms = [self.new, self.edit, self.settings_edit]

    def test_expired_post_resumes_get_without_replaying_save(self):
        for url in [*self.forms, self.settings + "new"]:
            with self.subTest(url=url):
                self.client.logout()
                response = self.client.post(url, {"title": "Changed", "save_draft": "1"})
                self.assertEqual(response.status_code, 302)
                self.assertTrue(response.url.startswith(reverse("login") + "?next="))
                login = self.client.post(response.url, {"username": self.owner.username, "password": "qa-only"})
                self.assertRedirects(login, url)
                self.assertEqual(Post.objects.get().title, "Original")

    def test_login_ignores_external_unknown_and_other_authors_edits(self):
        other = get_user_model().objects.create_user(username="other")
        self.post.author = other
        self.post.save()
        for target in ["//example.com/new/", "https://example.com/new/", self.edit, self.settings_edit,
                       self.settings + "new&foo=1", "/post/99999999999999999999999999/edit/"]:
            with self.subTest(target=target):
                self.client.logout()
                response = self.client.post(reverse("login"), {"username": self.owner.username, "password": "qa-only"},
                                            QUERY_STRING="next=" + target.replace("&", "%26"))
                self.assertRedirects(response, reverse("home"), fetch_redirect_response=False)

    def test_only_successful_revisions_are_acknowledged(self):
        self.client.force_login(self.owner)
        for index, url in enumerate(self.forms):
            data = {"title": "Revised", "content": "<p>Body</p>", "editor_revision": str(index) * 32}
            if url == self.settings_edit:
                data.update(update_post_id=self.post.pk, save_as_draft="1")
            else:
                data.update(save_draft="1")
            response = self.client.post(url, dict(data, video_url="bad"))
            self.assertContains(response, 'data-bound="true"')
            self.assertNotIn(data["editor_revision"], self.client.session.get("saved_editor_revisions", []))
            self.assertEqual(self.client.post(url, data).status_code, 302)
            self.assertIn(data["editor_revision"], self.client.session["saved_editor_revisions"])
            self.assertContains(self.client.get(url), data["editor_revision"])
        self.assertEqual(len(self.client.session["saved_editor_revisions"]), 3)
        self.client.post(self.new, dict(data, save_draft="1", editor_revision="invalid"))
        self.assertEqual(len(self.client.session["saved_editor_revisions"]), 3)
