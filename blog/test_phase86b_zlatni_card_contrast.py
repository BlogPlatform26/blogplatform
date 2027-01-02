from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import Post


class Phase86bZlatniCardContrastTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(username="phase86b-author")
        cls.post = Post.objects.create(
            author=cls.author,
            title="Zlatni zapis",
            content="<p>Sadrzaj</p>",
            status="published",
        )

    def test_blog_and_detail_render_zlatni_contrast_contract(self):
        self.author.profile.template = "zlatni_horizont"
        self.author.profile.save(update_fields=["template"])

        for url in (
            reverse("user_blog", args=[self.author.username]),
            reverse("post_detail", args=[self.post.pk]),
        ):
            with self.subTest(url=url):
                response = self.client.get(url, follow=True)
                self.assertEqual(response.status_code, 200)
                content = response.content.decode(response.charset)
                self.assertIn("Phase 86b", content)
                self.assertIn(".post-actions button.btn-link", content)
                self.assertIn('[id^="comments-"] .small.text-muted', content)
                self.assertIn(".calendar-title--nav .calendar-month-nav-link", content)
                self.assertIn("background: rgba(34, 14, 4, 0.78) !important", content)

    def test_sunset_calendar_and_date_respect_independent_color_settings(self):
        from blog.services import set_blog_preferences

        theme = "zlatni_horizont"
        self.author.profile.template = theme
        self.author.profile.save(update_fields=["template"])
        for changes, calendar, date in (
            ({}, True, True),
            ({"post_date_color_1": "#123456"}, True, False),
            ({"post_date_effect": "gradient"}, True, False),
            ({"box_title_color": "#123456"}, False, True),
        ):
            set_blog_preferences(self.author, {"design_customizations": {theme: changes}})
            with self.subTest(changes=changes):
                response = self.client.get(reverse("user_blog", args=[self.author.username]))
                html = response.content.decode()
                self.assertEqual(".calendar-box {\n    background: #1b0d07 !important;" in html, calendar)
                self.assertEqual(".blog-date-effect-solid {\n        background: #1b0d07 !important;" in html, date)

    def test_short_post_surfaces_leave_existing_actions_and_custom_headings_alone(self):
        from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS
        from blog.templatetags.custom_tags import discussion_surface

        for theme in ("zlatni_horizont", "planine_u_magli", "nebeski_mir", "vodopad_u_magli",
                      "sumska_svjetlost", "iznad_oblaka"):
            defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
            with self.subTest(theme=theme):
                surface = discussion_surface(theme, defaults)
                self.assertEqual(surface["actions"], theme not in {"sumska_svjetlost", "iznad_oblaka"})
                self.assertEqual(surface["heading"], theme != "iznad_oblaka")
                self.assertFalse(discussion_surface(theme, dict(defaults, post_title_color="#123456"))["heading"])
        self.assertIsNone(discussion_surface("polje_lavande", {}))

    def test_other_design_does_not_receive_zlatni_contract(self):
        self.author.profile.template = "iznad_oblaka"
        self.author.profile.save(update_fields=["template"])
        response = self.client.get(reverse("user_blog", args=[self.author.username]))
        self.assertNotIn("Phase 86b", response.content.decode(response.charset))
