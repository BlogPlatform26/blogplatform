from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend", TURNSTILE_ENABLED=False)
class RegistrationReadbackTests(TestCase):
    def test_errors_are_connected_and_retry_sends_only_to_pending_user(self):
        User.objects.create_user(username="occupied")
        data = {
            "username": "occupied", "email": "qa@example.invalid", "blog_name": "Test",
            "password1": "Example-2084-test", "password2": "different",
        }
        response = self.client.post(reverse("register"), data)
        for key in ("username_helptext", "username_error", "password1_helptext",
                    "password2_helptext", "password2_error"):
            self.assertContains(response, f'id="id_{key}"', count=1)
        self.assertEqual(len(mail.outbox), 0)
        data.update(username="qa_reg", password2=data["password1"])
        response = self.client.post(reverse("register"), data, follow=True)
        self.assertRedirects(response, reverse("activation_sent"))
        self.assertFalse(User.objects.get(username="qa_reg").is_active)
        self.assertContains(response, data["email"])
        self.assertEqual([msg.to for msg in mail.outbox], [[data["email"]]])
        resent = self.client.post(reverse("activation_sent"), follow=True)
        self.assertContains(resent, "Aktivacijski mail je poslan.", count=1)
        self.assertEqual([msg.to for msg in mail.outbox], [[data["email"]]] * 2)

    def test_duplicate_email_does_not_also_report_an_empty_field(self):
        User.objects.create_user(username="occupied", email="used@example.invalid")
        for address, expected in (("used@example.invalid", "ve\u0107 postoji"), ("", "obavezna")):
            with self.subTest(address=address):
                response = self.client.post(reverse("register"), {"email": address})
                errors = response.context["form"].errors["email"]
                self.assertEqual(len(errors), 1)
                self.assertIn(expected, errors[0])

    def test_invalid_activation_links_have_a_login_action_inside_the_card(self):
        for route in ("activate", "reactivate_account"):
            with self.subTest(route=route):
                response = self.client.get(reverse(route, args=["invalid", "invalid"]))
                self.assertTemplateUsed(response, "blog/base.html")
                self.assertContains(response, "activation-card-wrapper")
                self.assertContains(response, "Idi na prijavu")
                self.assertNotContains(response, 'class="mb-3 text-warning"')
