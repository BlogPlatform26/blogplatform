from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import Post, Profile
from blog.services import set_blog_preferences


class CalendarResponsiveTargetsContractTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(
            username="calendar-target-author",
            password="test-password",
        )
        cls.post = Post.objects.create(
            author=cls.author,
            title="Calendar target post",
            content="<p>Calendar target content</p>",
            status="published",
        )
        set_blog_preferences(cls.author, {"blog_archive_mode": "both"})

    def test_every_registered_design_uses_shared_mobile_and_tablet_target_contract(self):
        url = reverse("user_blog", args=[self.author.username])

        for template_key, _label in Profile.TEMPLATE_CHOICES:
            with self.subTest(template=template_key):
                self.author.profile.template = template_key
                self.author.profile.save(update_fields=["template"])

                response = self.client.get(url)
                content = response.content.decode()

                self.assertEqual(response.status_code, 200)
                self.assertRegex(
                    content,
                    r'@media \(max-width: 991.98px\), \(any-pointer: coarse\)\s*\{\s*'
                    r':is\(\.blog-profile-panel__actions, \.magazin-profile-actions, \.soho-profile-actions\) '
                    r':is\(button, a\[role="button"\]\)\s*\{\s*min-width: 48px;\s*min-height: 48px;',
                )
                self.assertIn("BLOGPLATFORM_MOBILE_CALENDAR_TARGETS_START", content)
                targets = content.split("BLOGPLATFORM_MOBILE_CALENDAR_TARGETS_START", 1)[1]
                touch, archive = targets.split("@media (max-width: 991.98px) {", 1)
                self.assertIn("@media (max-width: 991.98px), (any-pointer: coarse)", touch)
                self.assertIn(".calendar-month-nav-link", touch)
                self.assertIn('a[class*="calendar-day"]', touch)
                self.assertIn('a[class*="archive-link"]', archive)
                self.assertIn("@media (min-width: 992px) and (any-pointer: coarse)", archive)
                self.assertIn("calendar-scroll-region:has(a)", archive)
                self.assertIn("@container month-nav", archive)
                self.assertRegex(
                    content,
                    r'(?s)calendar-scroll-region" role="region".*?calendar-weekdays".*?calendar-grid".*?<a[^>]+calendar-day',
                )
                self.assertEqual(touch.count("min-width: 44px !important;"), 2)
                self.assertEqual(touch.count("min-height: 44px !important;"), 2)
                self.assertRegex(content, r'class="[^"]*calendar-month-nav-link')
                self.assertRegex(content, r'<a[^>]+class="[^"]*calendar-day')
                self.assertRegex(content, r'<a[^>]+class="[^"]*archive-link')
