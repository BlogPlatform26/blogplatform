from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import Post


class CalendarColumnLayoutTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(username="calendar_columns")
        cls.post = Post.objects.create(
            author=cls.author, title="Calendar entry", content="<p>Content</p>", status="published"
        )

    def test_sidebar_space_is_reserved_only_for_left_layouts(self):
        for theme in ("default", "dark", "classic"):
            for suffix in ("", "_right"):
                template = theme + suffix
                self.author.profile.template = template
                self.author.profile.save(update_fields=["template"])
                for url in (
                    reverse("user_blog", args=[self.author.username]),
                    reverse("post_detail", args=[self.post.pk]),
                ):
                    with self.subTest(template=template, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertContains(response, 'class="calendar-box')
                        self.assertContains(response, 'class="archive-box')
                        self.assertContains(response, 'blog-post-entry')
                        html = response.content.decode(response.charset)
                        rule = "min-width: calc(260px + var(--bs-gutter-x))"
                        if suffix:
                            self.assertNotIn(rule, html)
                            continue
                        self.assertIn(rule, html)
                        before, after = html.split(rule, 1)
                        self.assertIn(
                            "(min-width: 992px) and (max-width: 1329.98px)",
                            before.rsplit("@media", 1)[-1],
                        )
                        self.assertIn(
                            ".blog-main-layout-row > .blog-main-content-column { flex: 1 1 0; }",
                            after.split("</style>", 1)[0],
                        )

    def test_simple_calendar_shares_a_scroll_region_with_weekday_labels(self):
        for theme in ("simple_pattern", "simple_image"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for url in (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[self.post.pk]),
            ):
                with self.subTest(theme=theme, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertContains(response, 'aria-label="Dani kalendara" tabindex="0"')
                    html = response.content.decode(response.charset)
                    region = html.split('class="calendar-scroll-region"', 1)[1]
                    self.assertLess(
                        region.index('class="calendar-weekdays"'),
                        region.index('class="calendar-grid"'),
                    )
                    self.assertIn("min-width: 344px", html)
                    self.assertIn("flex: 0 0 100%; order: -2;", html)
                    self.assertIn(".calendar-box--simple .calendar-day-today { transform: none; }", html)
