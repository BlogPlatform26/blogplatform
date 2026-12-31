from pathlib import Path

from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import AmbientMusicTrack
from blog.services import get_blog_preferences


class DesignSettingsMobileTouchContractTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user(username="design-touch-owner", password="test-password")

    def test_design_subtabs_share_scoped_mobile_targets(self):
        self.client.force_login(self.owner)
        for design_tab in ("predlosci", "uredivanje", "ugodaj"):
            with self.subTest(design_tab=design_tab):
                response = self.client.get(
                    reverse("blog_settings"), {"tab": "dizajn", "design_tab": design_tab}
                )
                self.assertEqual(response.status_code, 200)
                html = response.content.decode(response.charset)
                self.assertIn('class="design-settings-scope"', html)
                self.assertIn('blog/css/blog_settings.css', html)
                self.assertIn('?v=preferences-1', html)

        css = (
            Path(settings.BASE_DIR) / "blog" / "static" / "blog" / "css" / "blog_settings.css"
        ).read_text(encoding="utf-8")
        for selector in (
            ".design-settings-scope > .nav-tabs .nav-link",
            '.design-settings-scope > form > button[type="submit"]',
            ".design-settings-scope a.btn",
            ".design-settings-scope .ambience-card .btn",
            ".design-settings-scope .ambience-card .form-select",
        ):
            self.assertIn(selector, css)
        self.assertIn("min-height: 48px;", css)
        self.assertIn(".design-card--compact:has(input:focus-visible)", css)
        self.assertNotIn(".design-card input {", css)

    def test_selects_have_matching_labels(self):
        self.client.force_login(self.owner)
        for tab, names in (
            ("postovi", ["posts_per_page"]),
            ("posjetitelji", ["analytics_widget_side", "analytics_stat_card_size", "analytics_map_variant"]),
        ):
            page = self.client.get(reverse("blog_settings"), {"tab": "postavke", "settings_tab": tab})
            for name in names:
                self.assertContains(page, f'<label for="{name}"')
                self.assertContains(page, f'<select id="{name}"')

    def test_widget_positions_keep_short_labels_and_round_trip(self):
        self.client.force_login(self.owner)
        url = reverse("blog_settings") + "?tab=postavke&settings_tab=posjetitelji"
        for value, label in (
            ("left_top", "Lijevo gore"),
            ("left_bottom", "Lijevo dolje"),
            ("footer_full", "Iznad podnožja"),
            ("right_top", "Desno gore"),
            ("right_bottom", "Desno dolje"),
        ):
            with self.subTest(value=value):
                self.client.post(url, {"analytics_widget_side": value})
                self.assertEqual(get_blog_preferences(self.owner)["analytics_widget_side"], value)
                page = self.client.get(url)
                self.assertContains(page, f'<option value="{value}" selected>{label}</option>', html=True)
                self.assertContains(page, 'name="analytics_widget_side" aria-describedby="widgetPlacementHelp"')
                self.assertContains(page, 'id="widgetPlacementHelp"', count=1)

    def test_keyboard_picker_uses_one_radio_per_design_and_persists_choice(self):
        self.client.force_login(self.owner)
        url = reverse("blog_settings") + "?tab=dizajn&design_tab=predlosci"
        page = self.client.post(url, {"design": "dark"}, follow=True)
        self.assertContains(page, '<input type="radio" name="design"', count=37)
        self.assertContains(page, 'name="design" value="dark" checked')
        self.client.post(url, {"design": "unknown-design"})
        self.assertContains(self.client.get(url), 'name="design" value="dark" checked')

    def test_zero_volume_round_trip_and_unavailable_music(self):
        self.client.force_login(self.owner)
        url = reverse("blog_settings") + "?tab=dizajn&design_tab=ugodaj"
        track = AmbientMusicTrack.objects.create(
            track_id="quiet-test", title="A & B", audio_file="placeholder.mp3"
        )
        data = {"ambient_music_enabled": "1", "ambient_music_track": track.track_id,
                "ambient_music_volume": "0"}
        page = self.client.post(url, data, follow=True)
        self.assertContains(page, 'id="ambientMusicVolume" value="0"')
        self.assertContains(page, 'aria-label="Odaberi A &amp; B"')
        before = get_blog_preferences(self.owner)
        self.assertTrue(before["ambient_music_enabled"])
        self.assertEqual(before["ambient_music_volume"], 0)
        for bad_track in ("", "unavailable"):
            invalid = dict(data, ambient_music_track=bad_track, ambient_music_volume="80")
            response = self.client.post(url, invalid, follow=True)
            self.assertContains(response, "Promjene nisu spremljene.")
            current = get_blog_preferences(self.owner)
            for key in data:
                self.assertEqual(current[key], before[key])
        self.client.post(url, {"ambient_music_track": "", "ambient_music_volume": "0"})
        self.assertFalse(get_blog_preferences(self.owner)["ambient_music_enabled"])
