from io import BytesIO
from zipfile import ZipFile

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import AccountStatus, Post, UserBlock, UserRestriction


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

    def test_failed_deactivation_identifies_the_field_without_echoing_secrets(self):
        url = reverse("deactivate_account")
        initial = self.client.get(url)
        self.assertContains(initial, 'value="stats-owner" autocomplete="username" hidden readonly')
        self.assertNotContains(initial, 'value="deaktiviraj"')
        for phrase, target in (("bad-input", "confirm"), (" DEAKTIVIRAJ ", "password")):
            with self.subTest(target=target):
                response = self.client.post(url, {"confirm_text": phrase, "password": "wrong-secret"})
                self.assertContains(response, 'aria-invalid="true" autofocus', count=1)
                self.assertContains(response, f'aria-describedby="{target}Help {target}Error"')
                self.assertContains(response, f'role="alert" id="{target}Error"', count=1)
                self.assertContains(response, 'value="deaktiviraj"', count=int(target == "password"))
                self.assertNotContains(response, "wrong-secret")
                self.assertNotContains(response, "bad-input")
                self.owner.refresh_from_db()
                self.assertTrue(self.owner.is_active)
                self.assertEqual(self.client.session["_auth_user_id"], str(self.owner.pk))

    def test_passwordless_deactivation_still_requires_the_confirmation_phrase(self):
        self.owner.set_unusable_password()
        self.owner.save(update_fields=["password"])
        self.client.force_login(self.owner)
        response = self.client.post(reverse("deactivate_account"), {"confirm_text": "wrong"})
        self.assertContains(response, 'aria-describedby="confirmHelp confirmError"')
        self.assertNotContains(response, 'id="passwordInput"')
        self.assertNotContains(response, 'autocomplete="username"')
        self.owner.refresh_from_db()
        self.assertTrue(self.owner.is_active)

    def test_security_actions_identify_the_account_and_only_remove_the_selected_relation(self):
        url = reverse("blog_settings") + "?tab=postavke&settings_tab=sigurnost"
        people = [User.objects.create_user(username=name)
                  for name in ("ana", "b_" + "W" * 118, "iva", "r_" + "Z" * 118)]
        for person in people:
            person.profile.blog_name = "Isti naziv"
            person.profile.save(update_fields=["blog_name"])
        for person in people[:2]:
            UserBlock.objects.create(blocker=self.owner, blocked=person)
        for person in people[2:]:
            UserRestriction.objects.create(owner=self.owner, restricted=person)

        page = self.client.get(url)
        for action, prompt, field, pair in (
            ("Odblokiraj", "odblokirati korisnika", "unblock_user_id", people[:2]),
            ("Makni ograničenje", "maknuti ograničenje korisniku", "remove_restriction_user_id", people[2:]),
        ):
            with self.subTest(field=field):
                for person in pair:
                    self.assertContains(page, f'aria-label="{action} @{person.username}"', count=1)
                    self.assertContains(page, f"{prompt} @{person.username}?", count=1)
                result = self.client.post(url, {field: pair[1].pk}, follow=True)
                self.assertRedirects(result, url)
                self.assertNotContains(result, f'aria-label="{action} @{pair[1].username}"')
                self.assertContains(result, f'aria-label="{action} @{pair[0].username}"', count=1)
        self.assertEqual(list(UserBlock.objects.filter(blocker=self.owner)
                              .values_list("blocked_id", flat=True)), [people[0].pk])
        self.assertEqual(list(UserRestriction.objects.filter(owner=self.owner)
                              .values_list("restricted_id", flat=True)), [people[2].pk])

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
