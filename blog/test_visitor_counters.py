from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, set_blog_preferences
from blog.templatetags.custom_tags import visitor_surface


class VisitorCounterTests(TestCase):
    def test_photo_surfaces_respect_custom_box_colors(self):
        for theme in ("iznad_oblaka", "planine_u_magli", "sumska_svjetlost", "vodopad_u_magli", "nebeski_mir"):
            with self.subTest(theme=theme):
                defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
                self.assertIsNotNone(visitor_surface(theme, defaults))
                for field in ("box_title_color", "box_background_color"):
                    self.assertIsNone(visitor_surface(theme, {**defaults, field: "#14283b"}))
        self.assertIsNone(visitor_surface("default", DEFAULT_DESIGN_CUSTOMIZATIONS["default"]))

    def test_published_widget_uses_saved_palette_and_position(self):
        owner = User.objects.create_user(username="counter_author")
        owner.profile.template = "iznad_oblaka"
        owner.profile.save(update_fields=["template"])
        prefs = {
            "design_customizations": {"iznad_oblaka": DEFAULT_DESIGN_CUSTOMIZATIONS["iznad_oblaka"].copy()},
            "analytics_live_counter_enabled": True,
            "analytics_active_pages_enabled": True,
            "analytics_stat_card_size": "large",
            "analytics_widget_side": "footer_full",
        }
        url = reverse("user_blog", args=[owner.username])
        set_blog_preferences(owner, prefs)
        page = self.client.get(url)
        self.assertContains(page, "live-analytics-widget live-analytics-widget--full", count=1)
        self.assertContains(page, 'class="live-analytics-stats live-analytics-stats--large"', count=1)
        self.assertContains(page, "--analytics-stat-label-color: var(--analytics-stat-value-color)")
        prefs["design_customizations"]["iznad_oblaka"]["box_title_color"] = "#14283b"
        set_blog_preferences(owner, prefs)
        page = self.client.get(url)
        self.assertContains(page, "--box-title-color: #14283b")
        self.assertNotContains(page, "--analytics-stat-label-color: var(--analytics-stat-value-color)")

    def test_map_statistics_destination_is_only_linked_for_owner(self):
        owner = User.objects.create_user(username="map_owner")
        reader = User.objects.create_user(username="map_reader")
        set_blog_preferences(owner, {"analytics_map_enabled": True, "analytics_geo_enabled": False})
        blog_url = reverse("user_blog", args=[owner.username])
        stats_url = reverse("blog_settings") + "?tab=statistika"
        link = f'href="{stats_url}#statistics-country-breakdown"'
        guest_page = self.client.get(blog_url)
        self.assertContains(guest_page, 'class="analytics-map-unavailable small" hidden', count=1)
        self.assertNotContains(guest_page, link)
        self.client.force_login(reader)
        self.assertNotContains(self.client.get(blog_url), link)
        self.client.force_login(owner)
        self.assertContains(self.client.get(blog_url), link, count=1)
        destination = self.client.get(stats_url)
        self.assertContains(destination, 'id="statistics-country-breakdown" tabindex="-1"', count=1)
        self.assertContains(destination, 'aria-labelledby="statistics-country-heading"', count=1)
        self.assertContains(destination, 'id="statistics-country-heading"', count=1)
