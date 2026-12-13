from io import BytesIO
from zipfile import ZipFile

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import AccountStatus, Post


class StatisticsAndAccountTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username="stats-owner", password="test-pass")
        self.client.force_login(self.owner)

    def test_statistics_empty_and_long_titles(self):
        url = reverse("blog_settings")
        empty = self.client.get(url, {"tab": "statistika"})
        self.assertContains(empty, "nema kvizova")
        self.assertContains(empty, 'class="statistics-table-wrap" role="region"', count=2)
        for kind in ("quiz", "poll"):
            Post.objects.create(author=self.owner, post_type=kind, title=kind + "W" * 94,
                                status="published", views=12)
        full = self.client.get(url, {"tab": "statistika"})
        for kind in ("quiz", "poll"):
            self.assertContains(full, kind + "W" * 94)
        self.assertContains(full, "Ukupno sadržaja: 2")

    def test_settings_export_matches_download_for_current_user(self):
        settings = self.client.get(reverse("blog_settings"),
                                   {"tab": "postavke", "settings_tab": "sigurnost"})
        url = reverse("export_my_posts")
        self.assertContains(settings, f'href="{url}"')
        self.assertNotContains(settings, "JSON/CSV")
        other = User.objects.create_user(username="other-blog")
        Post.objects.create(author=other, title="Other", status="published")
        for count in (0, 1):
            if count:
                Post.objects.create(author=self.owner, title="Owner post", status="draft")
            response = self.client.get(url)
            self.assertEqual(response["Content-Type"], "application/zip")
            with ZipFile(BytesIO(response.content)) as archive:
                self.assertIsNone(archive.testzip())
                self.assertIn("index.html", archive.namelist())
                self.assertIn("README.txt", archive.namelist())
                posts = [n for n in archive.namelist() if n.startswith("postovi_html/")]
                self.assertEqual(len(posts), count)
                if count:
                    self.assertIn(b"Owner post", archive.read(posts[0]))

    def test_account_gets_return_to_security_without_changing_user(self):
        state, _ = AccountStatus.objects.get_or_create(user=self.owner)
        confirm = self.client.get(reverse("deactivate_account"))
        self.assertContains(confirm, "?tab=postavke&settings_tab=sigurnost")
        page = self.client.get(reverse("request_delete_account"))
        self.assertContains(page, "?tab=postavke&amp;settings_tab=sigurnost")
        self.assertNotContains(page, 'name="confirm_text"')
        self.assertEqual(self.client.post(reverse("request_delete_account")).status_code, 405)
        self.owner.refresh_from_db()
        state.refresh_from_db()
        self.assertTrue(self.owner.is_active)
        self.assertEqual(state.status, AccountStatus.STATUS_ACTIVE)
        self.assertIsNone(state.deletion_requested_at)
        self.client.logout()
        self.assertEqual(self.client.get(reverse("request_delete_account")).status_code, 302)
