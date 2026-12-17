import re
from unittest.mock import patch
from urllib.parse import urlsplit

from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from django.utils.http import urlsafe_base64_encode

from blog.models import AccountStatus


@override_settings(
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    CACHES={"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache", "LOCATION": "account-mail"}},
    SITE_URL="http://testserver",
)
class AccountMailTests(TestCase):
    def setUp(self):
        self.password = "Test-Mailing-29833"
        self.original = "before@example.invalid"
        self.user = User.objects.create_user("mail_test", email=self.original, password=self.password)
        self.new = "qa" + "x" * 56 + "@example.invalid"

    def mail_path(self, index=-1):
        return urlsplit(re.search(r"https?://\S+", mail.outbox[index].body).group()).path

    def request_change(self, address):
        response = self.client.post(reverse("edit_profile"), {
            "username": self.user.username, "email": address, "blog_name": "Test",
        })
        self.assertRedirects(response, reverse("profile"), fetch_redirect_response=False)
        self.user.refresh_from_db()
        self.assertEqual(self.user.profile.pending_email, address)
        self.assertEqual(self.user.email, self.original)

    def test_change_resend_expiry_confirmation_and_readback(self):
        self.client.force_login(self.user)
        self.request_change(self.new)
        self.assertEqual([msg.to for msg in mail.outbox], [[self.new], [self.original]])
        for route in ("edit_profile", "home"):
            response = self.client.get(reverse(route))
            self.assertContains(response, f"<bdi>{self.new}</bdi>", count=1)
            self.assertContains(response, f'action="{reverse("resend_confirmation_email")}"', count=1)
        with self.settings(PASSWORD_RESET_TIMEOUT=-1):
            expired = self.client.get(self.mail_path(0), follow=True)
        self.assertContains(expired, "Link nije valjan ili je istekao.")
        self.assertContains(expired, "bp-page-message alert alert-danger", count=1)
        self.assertContains(expired, 'aria-label="Zatvori obavijest"', count=1)
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, self.original)
        resent = self.client.post(reverse("resend_confirmation_email"), follow=True)
        self.assertContains(resent, "Mail za potvrdu je ponovno poslan.", count=1)
        self.assertEqual(len(mail.outbox), 3)
        self.assertEqual(mail.outbox[-1].to, [self.new])
        confirmed = self.client.get(self.mail_path(), follow=True)
        self.assertContains(confirmed, "Email adresa je uspješno potvrđena.", count=1)
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, self.new)
        self.assertIsNone(self.user.profile.pending_email)
        self.assertNotContains(confirmed, 'class="bp-pending-email"')
        self.client.post(reverse("resend_confirmation_email"))
        self.assertEqual(len(mail.outbox), 3)

    def test_existing_pending_request_with_email_already_stored(self):
        self.client.force_login(self.user)
        self.user.profile.pending_email = self.user.email
        self.user.profile.save(update_fields=["pending_email"])
        uid = urlsafe_base64_encode(str(self.user.pk).encode())
        token = default_token_generator.make_token(self.user)
        response = self.client.get(reverse("confirm_email_change", args=[uid, token]))
        self.assertRedirects(response, reverse("profile"), fetch_redirect_response=False)
        self.user.refresh_from_db()
        self.assertIsNone(self.user.profile.pending_email)
        self.assertEqual(self.user.email, self.original)

    def test_only_latest_requested_address_is_confirmed(self):
        self.client.force_login(self.user)
        self.request_change(self.new)
        self.request_change("updated@example.invalid")
        self.client.get(self.mail_path(0))
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, self.original)
        self.assertEqual(self.user.profile.pending_email, "updated@example.invalid")
        self.client.get(self.mail_path(2))
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "updated@example.invalid")
        self.assertIsNone(self.user.profile.pending_email)

    def test_address_taken_while_waiting_for_confirmation(self):
        self.client.force_login(self.user)
        self.request_change(self.new)
        # Follow the initial edit redirect before opening the confirmation email.
        sent = self.client.get(reverse("profile"), follow=True)
        self.assertContains(sent, "Poslan je email za potvrdu nove adrese.", count=1)
        User.objects.create_user("other_user", email=self.new)
        response = self.client.get(self.mail_path(0))
        self.assertRedirects(response, reverse("edit_profile"), fetch_redirect_response=False)
        dashboard = self.client.get(response.url)
        self.assertContains(dashboard, 'bp-page-message alert alert-danger alert-dismissible fade show" role="alert"')
        self.assertContains(dashboard, 'aria-label="Zatvori obavijest"', count=1)
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, self.original)

    def login_for_reactivation(self, status, active):
        self.user.is_active = active
        self.user.save(update_fields=["is_active"])
        AccountStatus.objects.update_or_create(user=self.user, defaults={
            "status": status, "deactivated_at": timezone.now(),
            "deletion_requested_at": timezone.now() if status == AccountStatus.STATUS_DELETE_REQUESTED else None,
        })
        response = self.client.post(reverse("login"), {"username": self.user.username, "password": self.password})
        self.assertNotIn("_auth_user_id", self.client.session)
        return response

    def check_reactivation(self, status, active, expected):
        response = self.login_for_reactivation(status, active)
        self.assertContains(response, "Email je poslan na", count=1)
        self.assertContains(response, 'class="container py-4 reactivation-card"')
        self.assertNotContains(response, "alert-warning")
        self.assertEqual([msg.to for msg in mail.outbox], [[self.original]])
        path = self.mail_path()
        with self.settings(PASSWORD_RESET_TIMEOUT=-1):
            self.assertContains(self.client.get(path), "Link nije valjan")
        self.assertEqual(AccountStatus.objects.get(user=self.user).status, status)
        self.assertNotIn("_auth_user_id", self.client.session)
        result = self.client.get(path, follow=True)
        self.assertContains(result, expected, count=1)
        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)
        self.assertEqual(self.client.session["_auth_user_id"], str(self.user.pk))
        state = self.user.account_status_state
        self.assertEqual(state.status, AccountStatus.STATUS_ACTIVE)
        self.assertIsNone(state.deactivated_at)
        self.assertIsNone(state.deletion_requested_at)

    def test_reactivate_deactivated_account(self):
        self.check_reactivation(AccountStatus.STATUS_DEACTIVATED, False, "Račun je ponovno aktiviran.")

    def test_cancel_pending_deletion(self):
        self.check_reactivation(AccountStatus.STATUS_DELETE_REQUESTED, True, "Brisanje računa je otkazano")

    @patch("blog.view_handlers.auth_views._send_account_reactivation_email", side_effect=OSError("internal"))
    def test_failed_delivery_offers_retry_without_a_success_claim(self, send):
        with self.assertLogs("blog.view_handlers.auth_views", level="ERROR"):
            response = self.login_for_reactivation(AccountStatus.STATUS_DEACTIVATED, False)
        self.assertContains(response, "Slanje nije uspjelo")
        self.assertNotContains(response, "Email je poslan")
        self.assertNotContains(response, "internal")
        self.assertContains(response, "Natrag na prijavu")
        self.assertEqual(mail.outbox, [])
