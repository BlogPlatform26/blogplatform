from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthorSettingsRetryTests(TestCase):
    def test_first_error_gets_focus_only_on_a_failed_settings_save(self):
        user = User.objects.create_user(username="author-focus")
        self.client.force_login(user)
        url = reverse("blog_settings") + "?tab=autor"
        saved = {"save_author_profile": "1", "author_birth_date": "2000-02-29", "author_bio": "Saved"}
        self.assertEqual(self.client.post(url, saved).status_code, 302)
        for errors, first in (
            ({"author_birth_date": "10000-01-01", "author_full_name": "A" * 181}, "author_full_name"),
            ({"author_birth_date": "10000-01-01"}, "author_birth_date"),
            ({"author_website": "a" * 321}, "author_website"),
        ):
            with self.subTest(first=first):
                response = self.client.post(url, {**saved, **errors, "author_bio": "Draft"})
                form = response.context["author_form"]
                self.assertEqual([f.name for f in form if f.field.widget.attrs.get("autofocus")], [first])
                self.assertIn("autofocus", str(form[first]))
                self.assertContains(response, 'field.scrollIntoView({block: "center"')
                self.assertContains(response, f'aria-describedby="id_{first}_error"')
                self.assertContains(response, "Draft")
        page = self.client.get(url)
        self.assertNotContains(page, 'field.scrollIntoView({block: "center"')
        fresh = page.context["author_form"]
        self.assertFalse(any(f.field.widget.attrs.get("autofocus") for f in fresh))
        self.assertIn('value="2000-02-29"', str(fresh["author_birth_date"]))
        self.assertEqual(fresh["author_bio"].value(), "Saved")
        self.assertEqual(self.client.post(url, {**saved, "author_bio": "Corrected"}).status_code, 302)
        user.profile.refresh_from_db()
        self.assertEqual(user.profile.author_bio, "Corrected")
        self.assertEqual(user.profile.author_birth_date.isoformat(), "2000-02-29")

    def test_invalid_profile_preserves_input_and_shows_field_error(self):
        user = User.objects.create_user(username='author-retry')
        profile = user.profile
        profile.author_bio = 'Saved biography'
        profile.save()
        self.client.force_login(user)
        url = reverse('blog_settings') + '?tab=autor'
        response = self.client.post(url, {
            'save_author_profile': '1',
            'author_bio': 'Unsaved biography to retain',
            'author_birth_date': 'not-a-date',
            'author_contact': 'Synthetic contact draft',
            'allow_author_questions': 'on',
        })
        profile.refresh_from_db()
        self.assertEqual(profile.author_bio, 'Saved biography')
        self.assertEqual(response.status_code, 200)
        form = response.context['author_form']
        self.assertTrue(form.is_bound)
        self.assertEqual(form['author_bio'].value(), 'Unsaved biography to retain')
        self.assertEqual(form['author_contact'].value(), 'Synthetic contact draft')
        self.assertIn('author_birth_date', form.errors)
        self.assertContains(response, 'id_author_birth_date_error')
        corrected = self.client.post(url, {
            'save_author_profile': '1',
            'author_bio': 'Unsaved biography to retain',
            'author_birth_date': '2000-01-02',
            'author_contact': 'Synthetic contact draft',
            'allow_author_questions': 'on',
        })
        self.assertEqual(corrected.status_code, 302)
        profile.refresh_from_db()
        self.assertEqual(profile.author_bio, 'Unsaved biography to retain')
        self.assertEqual(profile.author_contact, 'Synthetic contact draft')
        self.assertEqual(profile.author_birth_date.isoformat(), '2000-01-02')
        self.assertTrue(profile.allow_author_questions)
