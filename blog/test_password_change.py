from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class PasswordChangeAccessibilityTests(TestCase):
    def setUp(self):
        self.password = "Synthetic-fixture-983!"
        user = get_user_model().objects.create_user("test_password_change", password=self.password)
        self.client.force_login(user)

    def test_password_descriptions_resolve_once(self):
        url = reverse("password_change")
        for data, invalid in [
            (None, set()),
            (("wrong", "New-fixture-927!", "different"), {"old_password", "new_password2"}),
            ((self.password, "123", "123"), {"new_password2"}),
            (("", "", ""), {"old_password", "new_password1", "new_password2"}),
        ]:
            with self.subTest(invalid=invalid):
                if data is None:
                    response = self.client.get(url)
                else:
                    fields = ("old_password", "new_password1", "new_password2")
                    response = self.client.post(url, dict(zip(fields, data)))
                form = response.context["form"]
                self.assertEqual(set(form.errors), invalid)
                for field in form:
                    descriptions = (field.aria_describedby or "").split()
                    for suffix, present in [("helptext", field.help_text), ("error", field.errors)]:
                        target = f"{field.auto_id}_{suffix}"
                        self.assertEqual(target in descriptions, bool(present))
                        self.assertContains(response, f'id="{target}"', count=int(bool(present)))
                    for error in field.errors:
                        self.assertContains(response, error)
