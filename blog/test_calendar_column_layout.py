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

    def test_today_is_identified_for_single_multiple_and_empty_days(self):
        from django.utils import timezone

        url = reverse("user_blog", args=[self.author.username])
        today = timezone.localdate()
        self.author.profile.template = "polarna_svjetlost"
        self.author.profile.save(update_fields=["template"])
        single = self.client.get(url)
        self.assertContains(single, 'aria-current="date"', count=1)
        self.assertContains(single, 'calendar-day-has-post calendar-day-today" aria-current="date"')
        self.assertContains(single, 'background-color: #f1fbff;')
        self.assertContains(single, 'a.calendar-day-today:focus-visible')
        Post.objects.create(author=self.author, title="Another", status="published")
        multiple = self.client.get(url)
        self.assertContains(multiple, 'aria-current="date"', count=1)
        self.assertContains(multiple, f'&day={today.day}"')
        Post.objects.filter(author=self.author).update(status="draft")
        self.assertContains(self.client.get(url), 'class="calendar-day calendar-day-today" aria-current="date"')
        other = self.client.get(url, {"year": today.year, "month": today.month % 12 + 1})
        self.assertNotContains(other, 'aria-current="date"')

    def test_calendar_return_is_available_outside_photo_themes(self):
        for theme in ("planine_u_magli", "default_right"):
            with self.subTest(theme=theme):
                self.author.profile.template = theme
                self.author.profile.save(update_fields=["template"])
                response = self.client.get(reverse("user_blog", args=[self.author.username]))
                self.assertTemplateUsed(response, "blog/components/calendar_return_focus.html")
                self.assertContains(response, "a.calendar-day:focus { scroll-margin-block: 8px; }", count=1)
                self.assertContains(response, 'class="calendar-day calendar-day-has-post')

    def test_fixed_sidebar_boxes_and_titles_fit_narrow_columns(self):
        from blog.models import UserBox

        UserBox.objects.create(
            user=self.author, position="right", order=0, title="Panel" * 12,
            content='<p><a href="/profile/">' + "Profil" * 12 + "</a></p>",
        )
        self.post.title = "Naslov" * 12
        self.post.save(update_fields=["title"])
        for theme in ("default", "classic", "dark", "default_right", "classic_right", "dark_right"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for url in (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[self.post.pk]),
            ):
                with self.subTest(theme=theme, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertContains(response, self.post.title)
                    self.assertContains(response, "Profil" * 12)
                    css = " ".join(response.content.decode(response.charset).split())
                    self.assertIn(
                        ".sidebar-box:is(.sidebar-left-align, .sidebar-right-align) "
                        "{ max-width: 100%; }", css,
                    )
                    self.assertIn(".blog-post-header .blog-post-title { overflow-wrap: anywhere; }", css)
                    panel = css.split('id="publishedBoxStyles">', 1)[1].split('</style>', 1)[0]
                    self.assertIn('overflow-wrap: anywhere;', panel)
                    self.assertIn('scroll-margin-block: 8px;', panel)
                    self.assertIn('a[href]:focus-visible { outline: 2px solid currentColor;', panel)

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

    def test_dense_week_has_one_scrollable_grid_for_dark_classic_and_retro(self):
        from datetime import timedelta
        from django.utils import timezone

        monday = timezone.localtime().replace(day=1, hour=12)
        monday -= timedelta(days=monday.weekday() + 14)
        Post.objects.filter(author=self.author).delete()
        posts = [
            Post.objects.create(
                author=self.author, title=f"Day {offset}", status="published",
                publish_at=monday + timedelta(days=offset),
            )
            for offset in range(7)
        ]
        for theme in ("dark", "classic", "simple_retro"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for url in (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[posts[-1].pk]),
            ):
                with self.subTest(theme=theme, url=url):
                    response = self.client.get(
                        url, {"year": monday.year, "month": monday.month}, follow=True
                    )
                    self.assertContains(response, 'aria-label="Dani kalendara" tabindex="0"', count=1)
                    html = response.content.decode(response.charset)
                    region = html.split('class="calendar-scroll-region"', 1)[1]
                    weekdays, grid = region.split('class="calendar-grid"', 1)
                    self.assertIn('class="calendar-weekdays"', weekdays)
                    for post in posts:
                        self.assertIn(f'href="{reverse("post_detail", args=[post.pk])}"', grid)
                    self.assertIn("(any-pointer: coarse)", html)
                    self.assertIn("repeat(7, minmax(44px, 1fr))", html)
