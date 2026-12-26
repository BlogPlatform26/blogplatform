from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class FooterNavigationTests(TestCase):
    def test_legal_pages_offer_links_for_the_current_session(self):
        reader = User.objects.create_user(username="footer-reader")
        legal = ("terms_of_use", "privacy_policy", "content_rules")
        for signed_in in (False, True):
            if signed_in:
                self.client.force_login(reader)
            for name in legal:
                with self.subTest(page=name, signed_in=signed_in):
                    response = self.client.get(reverse(name))
                    self.assertEqual(response.status_code, 200)
                    self.assertContains(response, '<footer class="bp-site-footer"', count=1)
                    html = response.content.decode(response.charset)
                    footer = html.partition("<footer ")[2].partition("</footer>")[0]
                    for dest in ("home", *legal):
                        self.assertIn(f'href="{reverse(dest)}"', footer)
                    for dest in ("profile", "edit_profile", "login", "register"):
                        expected = signed_in == (dest in ("profile", "edit_profile"))
                        self.assertEqual(f'href="{reverse(dest)}"' in footer, expected)
                    self.assertIn('href="mailto:', footer)

        self.assertRedirects(
            self.client.get(reverse("profile")),
            reverse("user_blog", args=[reader.username]),
        )
        self.assertEqual(self.client.get(reverse("edit_profile")).status_code, 200)
