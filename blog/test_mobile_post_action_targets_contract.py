from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import Like, Post, Profile


class MobilePostActionTargetsContractTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(username="post-action-target-author")
        cls.post = Post.objects.create(
            author=cls.author,
            title="Mobile post action targets",
            content="<p>Target contract</p>",
            status="published",
        )

    def assert_signature_wraps(self, content):
        self.assertIn('<span class="post-author-line">', content)
        self.assertRegex(
            content,
            r"\.post-author-line,\s*\.post-author-line :is\(\.premium-name-wrap, \.premium-username\)"
            r"\s*\{\s*min-width: 0;\s*max-width: 100%;\s*overflow-wrap: anywhere;",
        )

    def test_every_registered_design_receives_shared_mobile_action_contract(self):
        url = reverse("user_blog", args=[self.author.username])

        for template_key, _label in Profile.TEMPLATE_CHOICES:
            with self.subTest(template=template_key):
                self.author.profile.template = template_key
                self.author.profile.save(update_fields=["template"])
                response = self.client.get(url)
                content = response.content.decode(response.charset)

                self.assertEqual(response.status_code, 200)
                self.assert_signature_wraps(content)
                desktop = content.partition("(min-width: 992px) and (hover: hover) and (pointer: fine)")[2]
                links = desktop.partition("html body .post-actions > a {")[2].partition("}")[0]
                self.assertIn("padding-block: 2px;", links)
                self.assertIn("margin-block: -2px;", links)
                self.assertIn("BLOGPLATFORM_MOBILE_POST_ACTION_TARGETS_START", content)
                self.assertIn("@media (hover: none), (max-width: 991.98px), (pointer: coarse)", content)
                self.assertIn("html body .post-actions > form > button", content)
                self.assertIn("html body .post-actions > a", content)
                actions = content.split("BLOGPLATFORM_MOBILE_POST_ACTION_TARGETS_START", 1)[1]
                self.assertIn("min-height: 48px !important;", actions.split("BLOGPLATFORM_MOBILE_POST_ACTION_TARGETS_END", 1)[0])

    def test_photo_signatures_match_the_fixed_author_link_background(self):
        from blog.templatetags.custom_tags import _luminance, byline_palette

        for theme, paper, mode in (
            ("zlatni_horizont", "#1b0d07", "light"),
            ("iznad_oblaka", "#fff7fc", "dark"),
            ("sumska_svjetlost", "#f5fbef", "dark"),
        ):
            for background in ("transparent", "#182033", "#fafafa"):
                with self.subTest(theme=theme, background=background):
                    palette = byline_palette(theme, {"content_background_color": background})
                    self.assertEqual(palette["background"], paper)
                    self.assertEqual(palette["premium"], mode)
                    for key in ("ink", "accent"):
                        levels = [_luminance(color) + 0.05 for color in (palette[key], paper)]
                        self.assertGreaterEqual(max(levels) / min(levels), 4.5)

    def test_premium_byline_uses_the_rendered_surface(self):
        from blog.templatetags.custom_tags import byline_palette

        for theme in ("default", "default_right", "classic", "classic_right", "magazin"):
            self.assertEqual(byline_palette(theme, {"content_background_color": "#111111"}), {"premium": "dark"})
        for theme in ("dark", "dark_right"):
            self.assertEqual(byline_palette(theme, {"content_background_color": "#ffffff"}), {"premium": "light"})
        for theme in ("simple_retro", "jedro_u_suton", "polarna_svjetlost", "unknown"):
            self.assertIsNone(byline_palette(theme, {}))

        for theme in ("soho", "planine_u_magli"):
            for bg, mode in (("#112233", "light"), ("#777777", "solid"), ("#fffbe5", "dark")):
                with self.subTest(theme=theme, bg=bg):
                    palette = byline_palette(theme, {"content_background_color": bg, "body_text_color": "#fffbe5"})
                    self.assertEqual(palette["premium"], mode)
                    if theme == "planine_u_magli":
                        self.assertEqual(palette["background"], bg)
                        self.assertEqual(palette["ink"], {"light": "#fffbe5", "solid": "#000000", "dark": "#5f6975"}[mode])

        self.assertEqual(byline_palette("planine_u_magli", {"body_text_color": "#5f6975"}), {"premium": "dark"})
        custom = byline_palette("planine_u_magli", {"body_text_color": "#334455", "content_background_color": "invalid"})
        self.assertEqual(custom["background"], "#faf9f7")
        self.assertEqual(custom["ink"], "#334455")

    def test_detail_route_uses_same_shared_action_markup(self):
        response = self.client.get(
            reverse("post_detail", args=[self.post.pk]), follow=True
        )
        content = response.content.decode(response.charset)
        self.assertEqual(response.status_code, 200)
        self.assertIn("BLOGPLATFORM_MOBILE_POST_ACTION_TARGETS_START", content)
        self.assert_signature_wraps(content)
        self.assertIn('class="text-decoration-none js-scroll-to-comments"', content)

    def test_comments_jump_targets_only_the_detail_heading(self):
        for theme in ("default", "ponocna_elegancija", "jedro_u_suton"):
            with self.subTest(theme=theme):
                self.author.profile.template = theme
                self.author.profile.save(update_fields=["template"])
                listing = self.client.get(reverse("user_blog", args=[self.author.username]))
                detail = self.client.get(reverse("post_detail", args=[self.post.pk]), follow=True)
                self.assertContains(listing, "<h6>Komentari:</h6>")
                self.assertNotContains(listing, '<h6 tabindex="-1">Komentari:</h6>')
                self.assertContains(detail, '<h6 tabindex="-1">Komentari:</h6>', count=1)
                self.assertContains(detail, "#comments-detail > h6:focus-visible")
                self.assertContains(detail, "heading.focus({ preventScroll: true })")

    def test_quick_keyboard_jump_does_not_inherit_smooth_scrolling(self):
        for theme in ("litica_noci", "podvodna_tisina"):
            with self.subTest(theme=theme):
                self.author.profile.template = theme
                self.author.profile.save(update_fields=["template"])
                detail = self.client.get(reverse("post_detail", args=[self.post.pk]), follow=True)
                self.assertContains(
                    detail,
                    "html:has(#comments-detail):has(:is(.post-author-link, .post-actions) :focus-visible) {"
                    "\n    scroll-behavior: auto;",
                )
                self.assertContains(detail, 'id="comments-detail"')
                self.assertContains(detail, 'behavior: instant ? "instant" : "smooth"')
                listing = self.client.get(reverse("user_blog", args=[self.author.username]))
                self.assertNotContains(listing, 'id="comments-detail"')

    def test_space_action_backing_is_scoped_to_the_tablet_layout(self):
        self.author.profile.template = "svemirski_horizont"
        self.author.profile.save(update_fields=["template"])
        for url in (
            reverse("user_blog", args=[self.author.username]),
            reverse("post_detail", args=[self.post.pk]),
        ):
            with self.subTest(url=url):
                response = self.client.get(url, follow=True)
                self.assertEqual(response.status_code, 200)
                css = response.content.decode()
                backing = "background-color: rgba(4, 12, 28, 0.76);"
                self.assertEqual(css.count(backing), 1)
                before = css.partition(backing)[0]
                self.assertTrue(before.rstrip().endswith(".blog-post-entry .post-actions {"))
                query = before.rpartition("@media")[2].partition("{")[0]
                self.assertEqual(query.strip(), "(min-width: 768px) and (max-width: 991.98px)")

    def test_like_label_agrees_with_style_on_list_and_detail(self):
        reader = User.objects.create_user(username="like-reader")
        self.client.force_login(reader)
        urls = (
            reverse("user_blog", args=[self.author.username]),
            reverse("post_detail", args=[self.post.pk]),
        )
        for liked in (True, False):
            with self.subTest(liked=liked):
                self.client.post(reverse("like_post", args=[self.post.pk]))
                self.assertEqual(Like.objects.filter(user=reader, post=self.post).exists(), liked)
                for url in urls:
                    response = self.client.get(url, follow=True)
                    if liked:
                        self.assertContains(response, "Ne svi\u0111a mi se (1)")
                        self.assertContains(response, "fw-bold liked-active")
                    else:
                        self.assertContains(response, "Svi\u0111a mi se (0)")
                        self.assertNotContains(response, "fw-bold liked-active")
