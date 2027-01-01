from pathlib import Path

from django.conf import settings
from django.contrib.auth.models import User
from django.template.loader import render_to_string
from django.test import TestCase
from django.urls import reverse

from blog.models import Comment, Post
from blog.services import get_default_design_customizations, set_blog_preferences


class MobileCommentContractTests(TestCase):
    CONTRAST_SURFACES = {
        "jedro_u_suton": "#fff7e9",
        "stara_aleja": "#251d18",
        "nebeski_mir": "#f9fbff",
        "sumska_svjetlost": "#f6f8f1",
        "polarna_svjetlost": "#101c2f",
        "zlatno_polje": "#fff6df",
    }

    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(
            username="mobile-comment-author", password="test-password"
        )
        cls.post = Post.objects.create(
            author=cls.author,
            title="Mobile comment contract",
            content="<p>Post body</p>",
            status="published",
        )
        cls.comment = Comment.objects.create(
            post=cls.post,
            author=cls.author,
            content="A readable mobile comment",
        )

    def test_shared_component_exposes_edit_action_in_three_design_families(self):
        self.client.force_login(self.author)
        url = reverse("user_blog", args=[self.author.username])

        for template in ("default", "dark", "ponocna_elegancija"):
            with self.subTest(template=template):
                self.author.profile.template = template
                self.author.profile.save(update_fields=["template"])
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                content = response.content.decode(response.charset)
                self.assertIn(f'data-edit-comment-toggle="{self.comment.pk}"', content)
                self.assertIn(f'data-edit-comment-form="{self.comment.pk}"', content)
                self.assertIn("bounds.bottom > window.innerHeight", content)
                self.assertIn("editForm.scrollIntoView({ block: 'center'", content)
                styles = content.partition("PHASE 26D FORCE COMMENT ACTIONS HOVER START")[2]
                touch = styles.partition("@media (hover: none), (max-width: 991.98px), (pointer: coarse) {")[2]
                touch = touch.partition("\n}")[0]
                self.assertIn(".comment-edit-form button", touch)
                self.assertIn(".bp-modern-comment-submit", touch)
                self.assertIn("min-height: 48px !important;", touch)
                self.assertIn("font-size: 16px !important;", touch)
                self.assertIn("visibility: visible !important;", content)
                self.assertIn("pointer-events: auto !important;", content)
                self.assertIn("min-width: 48px !important;", content)
                self.assertIn("font-size: 16px !important;", content)

    def test_reader_gets_one_edit_target_on_list_and_detail(self):
        reader = User.objects.create_user(username="comment-reader")
        comment = Comment.objects.create(post=self.post, author=reader, content="Reader")
        self.client.force_login(reader)
        for url in (
            reverse("user_blog", args=[self.author.username]),
            reverse("post_detail", args=[self.post.pk]),
        ):
            with self.subTest(url=url):
                response = self.client.get(url, follow=True)
                self.assertContains(response, f'id="comment-{comment.pk}"', count=1)
                self.assertContains(response, f'aria-controls="edit-comment-{comment.pk}"', count=1)
                self.assertContains(response, f'id="edit-comment-{comment.pk}"', count=1)
                self.assertContains(response, 'aria-label="Uredi komentar"')
                self.assertContains(response, 'aria-label="Tekst komentara" required')
                self.assertNotContains(response, f'data-edit-comment-toggle="{self.comment.pk}"')

    def test_invalid_edit_preserves_comment_and_allows_canonical_return(self):
        reader = User.objects.create_user(username="comment-reader")
        comment = Comment.objects.create(
            post=self.post, author=reader, content="Original", is_anonymous=True
        )
        url = reverse("edit_comment", args=[comment.pk])
        target = reverse("post_detail_slug", args=[self.post.pk, "mobile-comment-contract"])
        target += f"#comment-{comment.pk}"
        self.client.force_login(reader)
        response = self.client.post(url, {"content": "   "})
        self.assertContains(response, 'name="viewport"')
        self.assertContains(response, 'id="id_content_error"')
        self.assertContains(response, f'href="{target}"')
        self.assertNotContains(response, 'name="anonymous"')
        comment.refresh_from_db()
        self.assertEqual(comment.content, "Original")
        response = self.client.post(url, {"content": "Updated"})
        self.assertRedirects(response, target, fetch_redirect_response=False)
        comment.refresh_from_db()
        self.assertEqual(comment.content, "Updated")
        self.assertTrue(comment.is_anonymous)
        self.client.force_login(self.author)
        self.assertEqual(self.client.post(url, {"content": "Other"}).status_code, 404)

    def test_long_words_and_mentions_share_the_card_width_on_list_and_detail(self):
        reader = User.objects.create_user(username="reader" * 17)
        word = "abc" * 34
        self.comment.content = f"Short {word} @{reader.username}"
        self.comment.save(update_fields=["content"])
        self.client.force_login(self.author)
        for template in ("dark", "dark_right", "soho", "polarna_svjetlost", "default"):
            self.author.profile.template = template
            self.author.profile.save(update_fields=["template"])
            for url in (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[self.post.pk]),
            ):
                with self.subTest(template=template, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertContains(response, f'<span class="bp-comment-word">{word}</span>')
                    self.assertContains(response, 'class="bp-mention-link bp-comment-word"')
                    self.assertContains(response, f'@{reader.username}</a>')
                    html = response.content.decode(response.charset)
                    selector = ".comment-body .comment-text .bp-comment-word {"
                    self.assertIn(selector, html)
                    rule = html.partition(selector)[2].partition("}")[0]
                    self.assertIn("max-width: 100%", rule)
                    self.assertIn("white-space: normal !important", rule)
                    self.assertIn("overflow-wrap: anywhere !important", rule)
                    self.assertIn(".bp-modern-comment-item .comment-action-btn:focus-visible", html)
                    mention = html.partition('<style id="bp-mention-link-style">')[2]
                    link_rule = mention.partition(".bp-mention-link {")[2].partition("}")[0]
                    self.assertIn("text-decoration: underline", link_rule)
                    if template in ("dark", "dark_right"):
                        self.assertIn("color: inherit !important", link_rule)
                    else:
                        self.assertIn("color: #6f2cff !important", link_rule)

    def test_photo_comment_surfaces_preserve_custom_palettes(self):
        from blog.templatetags.custom_tags import photo_comment_surface

        defaults = get_default_design_customizations()
        surfaces = {
            "ruzicasti_vrt": "#fff1f4",
            "staza_prema_vrhovima": "#2a2119",
            "misticno_jezero": "#2a123e",
            "stara_aleja": "#251d18",
        }
        for theme, palette in defaults.items():
            with self.subTest(theme=theme):
                self.assertEqual(photo_comment_surface(theme, palette), surfaces.get(theme))
                self.assertIsNone(photo_comment_surface(theme, {}))
                for key in ("body_text_color", "content_background_color"):
                    self.assertIsNone(photo_comment_surface(theme, dict(palette, **{key: "#123abc"})))

    def test_custom_photo_comment_labels_use_readable_saved_colors(self):
        from blog.templatetags.custom_tags import custom_photo_comment_palette

        for theme, factory in get_default_design_customizations().items():
            with self.subTest(theme=theme):
                self.assertIsNone(custom_photo_comment_palette(theme, factory))
                design = {"content_background_color": "#14283b", "body_text_color": "#ecf4ff"}
                if theme not in {"ruzicasti_vrt", "staza_prema_vrhovima", "misticno_jezero", "stara_aleja"}:
                    self.assertIsNone(custom_photo_comment_palette(theme, design))
                    continue
                self.assertEqual(custom_photo_comment_palette(theme, design),
                                 {"background": "#14283b", "ink": "#ecf4ff"})
                for key in design:
                    self.assertIsNone(custom_photo_comment_palette(theme, {**design, key: "invalid"}))
                design.update(content_background_color="#777777", body_text_color="#888888")
                self.assertEqual(custom_photo_comment_palette(theme, design)["ink"], "#000000")

    def test_only_known_translucent_defaults_use_the_solid_card(self):
        from blog.templatetags.custom_tags import custom_photo_comment_palette

        for theme, card in (("staza_prema_vrhovima", "#2a2119"), ("misticno_jezero", "#2a123e")):
            design = dict(get_default_design_customizations()[theme], body_text_color="#ecf4ff")
            self.assertEqual(custom_photo_comment_palette(theme, design), {"background": card, "ink": "#ecf4ff"})
            design["body_text_color"] = "#345678"
            self.assertEqual(custom_photo_comment_palette(theme, design)["ink"], "#ffffff")
            design["content_background_color"] = "rgba(0,0,0,0)"
            self.assertIsNone(custom_photo_comment_palette(theme, design))

    def test_custom_photo_comment_labels_are_scoped_to_the_thread(self):
        for theme in ("ruzicasti_vrt", "staza_prema_vrhovima", "misticno_jezero", "stara_aleja"):
            design = dict(get_default_design_customizations()[theme], content_background_color="#14283b",
                          body_text_color="#ecf4ff")
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            set_blog_preferences(self.author, {"design_customizations": {theme: design}})
            for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                with self.subTest(theme=theme, url=url):
                    html = self.client.get(url, follow=True).content.decode()
                    rule = html.partition('[id^="comments-"] > h6 {')[2].partition("}")[0]
                    self.assertIn("background: #14283b;", rule)
                    self.assertIn("color: #ecf4ff !important;", rule)
                    self.assertEqual('[id^="comments-"] > p.small.text-muted,' in html, theme != "ruzicasti_vrt")

    def test_empty_photo_threads_keep_role_specific_notices_on_both_routes(self):
        from blog.models import UserRestriction

        self.comment.delete()
        factory = {"design_customizations": get_default_design_customizations()}
        reader = User.objects.create_user(username="photo-reader")
        UserRestriction.objects.create(owner=self.author, restricted=reader)
        urls = (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk]))
        for theme in ("ruzicasti_vrt", "staza_prema_vrhovima", "misticno_jezero", "stara_aleja"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            set_blog_preferences(self.author, {"allow_comments": True, **factory})
            for role, notice in (("guest", "potrebna registracija"), ("restricted", "Autor te je ograničio"),
                                 ("disabled", "Komentiranje je isključeno")):
                if role == "restricted":
                    self.client.force_login(reader)
                elif role == "disabled":
                    self.client.logout()
                    set_blog_preferences(self.author, {"allow_comments": False, **factory})
                for url in urls:
                    with self.subTest(theme=theme, role=role, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertContains(response, "Nema komentara.")
                        self.assertContains(response, notice)
                        html = response.content.decode()
                        rule = html.partition('[id^="comments-"] > h6 {')[2].partition("}")[0]
                        self.assertIn("width: fit-content", rule)
                        self.assertIn("box-shadow: 0 0 0 3px", rule)
                        self.assertEqual('[id^="comments-"] > p.small.text-muted,' in html, theme != "ruzicasti_vrt")

    def test_premium_comment_colors_respect_custom_settings(self):
        for theme, setting, factory, stop in (
            ("default", "body_text_color", "#2f241c", "#6420b3"),
            ("dark", "body_text_color", "#f3f4f6", "#f1e6ff"),
            ("simple_pattern", "content_background_color", "#fffefb", "#6420b3"),
            ("soho", "content_background_color", "#fbf8f3", "#6420b3"),
        ):
            self.author.profile.template = theme
            for value in (factory, "#456789"):
                with self.subTest(theme=theme, value=value):
                    html = render_to_string("blog/components/post_comments.html", {
                        "blog": self.author,
                        "post": self.post,
                        "is_detail": True,
                        "is_restricted": True,
                        "blog_preferences": {"active_design_customization": {setting: value}},
                    })
                    self.assertEqual(f"linear-gradient(90deg, {stop}" in html, value == factory)
                    self.assertIn(".comment-author .premium-name-wrap", html)
                    self.assertIn(".comment-header .comment-author", html)

    def test_photo_premium_names_fit_their_comment_backgrounds(self):
        from blog.templatetags.custom_tags import _luminance, premium_comment_ink

        defaults = get_default_design_customizations()
        for theme, background, mode in (
            ("ponocna_elegancija", "#090f1c", "light"),
            ("ruzicasti_vrt", "#fff1f4", "dark"),
            ("staza_prema_vrhovima", "#2a2119", "light"),
            ("misticno_jezero", "#2a123e", "light"),
            ("stara_aleja", "#251d18", "light"),
            ("nebeska_klasika", "#f8f5ee", "dark"),
            ("vecer_uz_jezero", "#381a17", "light"),
            ("vecer_zaljubljenih", "#240a08", "light"),
        ):
            with self.subTest(theme=theme):
                factory = defaults.get(theme, {})
                self.assertEqual(premium_comment_ink(theme, factory), mode)
                bound = "#f1e2ac" if mode == "light" else "#835000"
                lo, hi = sorted(_luminance(c) + 0.05 for c in (bound, background))
                self.assertGreaterEqual(hi / lo, 4.5)
                if theme in defaults:
                    for key in ("body_text_color", "content_background_color"):
                        self.assertEqual(premium_comment_ink(theme, dict(factory, **{key: "#345678"})), mode)

    def test_photo_premium_ink_tracks_the_fixed_card_without_enabling_factory_notices(self):
        from blog.templatetags.custom_tags import photo_comment_surface

        defaults = get_default_design_customizations()
        for theme, card, stop in (
            ("ponocna_elegancija", "#090f1c", "#f1e6ff"),
            ("ruzicasti_vrt", "#fff1f4", "#6420b3"),
            ("staza_prema_vrhovima", "#2a2119", "#f1e6ff"),
            ("misticno_jezero", "#2a123e", "#f1e6ff"),
            ("stara_aleja", "#251d18", "#f1e6ff"),
            ("nebeska_klasika", "#f8f5ee", "#6420b3"),
        ):
            design = dict(defaults[theme], body_text_color="#345678", content_background_color="#777777")
            self.assertIsNone(photo_comment_surface(theme, design))
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            set_blog_preferences(self.author, {"design_customizations": {theme: design}})
            for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                with self.subTest(theme=theme, url=url):
                    response = self.client.get(url, follow=True)
                    html = response.content.decode()
                    self.assertIn(f"linear-gradient(90deg, {stop}", html)
                    self.assertRegex(html, r"\.\w+-theme \.comment-item\.bp-modern-comment-item "
                                     r"\.comment-body\.bp-modern-comment-body\s*\{[^}]*background: "
                                     + card + r" !important")
                    self.assertIn(".comment-header .comment-author > a:focus-visible", html)

    def test_evening_mentions_use_the_card_accent_on_list_and_detail(self):
        for theme, post_class, accent in (
            ("vecer_uz_jezero", "vj-post", "#ffd6bd"),
            ("vecer_zaljubljenih", "vz-post", "#ffbf96"),
        ):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                with self.subTest(theme=theme, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertContains(response, "linear-gradient(90deg, #f1e6ff")
                    html = response.content.decode()
                    rule = html.partition(f".{post_class} .comment-body .bp-mention-link,")[2].partition("}")[0]
                    self.assertIn(f"color: {accent} !important", rule)
                    self.assertIn("scroll-margin-block: 8px", html)

    def test_stage_and_night_comment_colors_follow_the_card(self):
        from blog.templatetags.custom_tags import _luminance, premium_comment_ink

        # Round translucent channels up after compositing over white.
        defaults = get_default_design_customizations()
        for theme, card, inherit in (
            ("dimni_akordi", "#362925", True),
            ("kraljevska_pozornica", "#3a1c23", False),
            ("svemirski_horizont", "#212835", True),
            ("polarna_svjetlost", "#f1fbff", False),
            ("neonski_grad", "#242134", True),
            ("carobna_ljubicasta", "#38254c", True),
            ("sjene_ulice", "#241813", False),
            ("mjesecev_ples", "#241b18", True),
            ("asfaltni_plamen", "#21140e", False),
        ):
            with self.subTest(theme=theme):
                light = theme != "polarna_svjetlost"
                mode = "light" if light else "dark"
                design = dict(defaults[theme], content_background_color="#fffbe5", body_text_color="#20252a")
                for palette in (defaults[theme], design):
                    self.assertEqual(premium_comment_ink(theme, palette), mode)
                bound = "#f1e2ac" if light else "#835000"
                lo, hi = sorted(_luminance(c) + 0.05 for c in (bound, card))
                self.assertGreaterEqual(hi / lo, 4.5)
                self.author.profile.template = theme
                self.author.profile.save(update_fields=["template"])
                set_blog_preferences(self.author, {"design_customizations": {theme: design}})
                for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                    response = self.client.get(url, follow=True)
                    self.assertContains(response, "linear-gradient(90deg, " + ("#f1e6ff" if light else "#6420b3"))
                    html = response.content.decode()
                    rule = html.partition(".bp-mention-link {")[2].partition("}")[0]
                    self.assertEqual("color: inherit !important" in rule, inherit)
                    if theme in {"svemirski_horizont", "neonski_grad"}:
                        rgb = "8, 16, 30" if theme == "svemirski_horizont" else "11, 8, 29"
                        self.assertIn(f"background: rgba({rgb}, 0.90) !important", html)

    def test_scenic_comment_cards_and_names_stay_readable_after_palette_changes(self):
        from blog.templatetags.custom_tags import photo_comment_card, premium_comment_ink

        defaults = get_default_design_customizations()
        for theme, background in (
            ("litica_noci", "#10192a"), ("podvodna_tisina", "#111b2b"),
            ("zlatni_horizont", "#251a13"), ("vodopad_u_magli", "#f4f5ef"),
            ("planine_u_magli", "#f3f6fa"), ("nebeski_mir", "#f9fbff"),
            ("iznad_oblaka", "#fff7fc"), ("sumska_svjetlost", None),
            ("zlatno_polje", None), ("polje_lavande", None),
        ):
            with self.subTest(theme=theme):
                dark_card = theme in {"litica_noci", "podvodna_tisina", "zlatni_horizont"}
                design = dict(defaults[theme], content_background_color="#fffbe5", body_text_color="#20252a")
                for palette in (defaults[theme], design):
                    self.assertEqual(premium_comment_ink(theme, palette), "light" if dark_card else "dark")
                self.author.profile.template = theme
                self.author.profile.save(update_fields=["template"])
                set_blog_preferences(self.author, {"design_customizations": {theme: design}})
                for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                    response = self.client.get(url, follow=True)
                    self.assertContains(response, "linear-gradient(90deg, " + ("#f1e6ff" if dark_card else "#6420b3"))
                    if background:
                        self.assertContains(response, f"background: {background} !important")
                    else:
                        self.assertIsNone(photo_comment_card(theme, design))
                    if theme in {"litica_noci", "podvodna_tisina"}:
                        self.assertContains(response, "color: #a9d2ff !important")
                        self.assertContains(response, "button.btn-link):is(:hover, :focus-visible)")
                        self.assertEqual(photo_comment_card(theme, design)["ink"], "#d5e5ff")
                        for value in (None, "invalid", "#eef4ff"):
                            card = photo_comment_card(theme, {"body_text_color": value})
                            self.assertEqual(card["ink"], "#eef4ff" if value == "#eef4ff" else "#d5e5ff")

    def test_premium_comment_ink_matches_known_factory_surfaces(self):
        from blog.templatetags.custom_tags import premium_comment_ink

        defaults = get_default_design_customizations()
        for theme in ("default_right", "dark_right", "classic", "classic_right",
                      "simple_image", "simple_retro", "magazin"):
            with self.subTest(theme=theme):
                expected = "light" if theme == "dark_right" else "dark"
                self.assertEqual(premium_comment_ink(theme, defaults[theme]), expected)
                self.assertIsNone(premium_comment_ink(theme, {}))
        self.assertIsNone(premium_comment_ink("classic_right", {"body_text_color": "#aaaaaa"}))
        self.assertEqual(premium_comment_ink("magazin", {"content_background_color": "#111111"}), "dark")
        self.assertIsNone(premium_comment_ink("magazin", {"content_background_color": "invalid"}))
        self.assertIsNone(premium_comment_ink("unknown", {}))

    def test_all_comments_target_only_when_thread_exceeds_preview(self):
        from blog.models import UserRestriction

        reader = User.objects.create_user(username="restricted-reader")
        UserRestriction.objects.create(owner=self.author, restricted=reader)
        self.client.force_login(reader)
        url = reverse("user_blog", args=[self.author.username])
        for number in range(2, 6):
            Comment.objects.create(author=self.author, post=self.post, content=f"Reply{number}")
        self.assertNotContains(self.client.get(url), 'class="text-decoration-none bp-all-comments"')
        Comment.objects.create(author=self.author, post=self.post, content="Reply6")
        detail = reverse("post_detail", args=[self.post.pk])
        for theme in ("default", "soho", "magazin", "ponocna_elegancija", "planine_u_magli"):
            with self.subTest(theme=theme):
                self.author.profile.template = theme
                self.author.profile.save(update_fields=["template"])
                preview = self.client.get(url)
                self.assertContains(preview, f'href="{detail}#comments-detail" class="text-decoration-none bp-all-comments"', count=1)
                self.assertContains(preview, "Prikaži sve komentare (6)")
                self.assertNotContains(preview, "Reply6")
                expanded = self.client.get(detail, follow=True)
                self.assertContains(expanded, 'id="comments-detail"')
                self.assertContains(expanded, "Reply6")
                self.assertNotContains(expanded, 'class="text-decoration-none bp-all-comments"')
                for response in (preview, expanded):
                    self.assertContains(response, "Autor te je ograničio")
                    self.assertNotContains(response, 'class="comment-row bp-modern-comment-form-row"')
                    self.assertNotContains(response, f'action="{reverse("like_post", args=[self.post.pk])}"')
                    self.assertContains(response, "a.bp-all-comments:focus-visible")

    def test_magazine_comment_fields_and_post_have_separate_backings(self):
        from blog.templatetags.custom_tags import magazine_post_palette

        defaults = get_default_design_customizations()["magazin"]
        self.assertIsNone(magazine_post_palette(defaults))
        self.assertIsNone(magazine_post_palette({"content_background_color": "invalid"}))
        for bg, ink, post, field in (
            ("#14283b", "#ecf4ff", "#ecf4ff", "#5e5043"),
            ("#777777", "#999999", "#000000", "#5e5043"),
            ("#fffaf5", "#123456", "#123456", "#123456"),
            ("#14283b", "#5e5043", "#ffffff", "#5e5043"),
        ):
            with self.subTest(background=bg, ink=ink):
                design = {"content_background_color": bg, "body_text_color": ink}
                self.assertEqual(magazine_post_palette(design), {"post": post, "field": field})
                self.assertEqual(design["body_text_color"], ink)

    def test_magazine_custom_comment_palette_on_blog_and_detail(self):
        self.author.profile.template = "magazin"
        self.author.profile.save(update_fields=["template"])
        self.client.force_login(self.author)
        set_blog_preferences(self.author, {"design_customizations": {"magazin": {
            "content_background_color": "#14283b", "body_text_color": "#ecf4ff",
        }}})
        for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
            with self.subTest(url=url):
                response = self.client.get(url, follow=True)
                self.assertContains(response, 'color: #ecf4ff !important')
                self.assertContains(response, 'border-color: #5e5043 !important')
                self.assertContains(response, 'linear-gradient(90deg, #6420b3')

    def test_premium_comment_gradient_or_solid_ink_on_custom_reader_cards(self):
        from blog.templatetags.custom_tags import _luminance, premium_comment_ink, reader_palette

        for theme in ("simple_pattern", "simple_image", "simple_retro", "soho"):
            for bg, expected in (("#14283b", "light"), ("#fff6df", "dark"), ("#777777", "solid")):
                with self.subTest(theme=theme, bg=bg):
                    design = {"content_background_color": bg, "body_text_color": "#ecf4ff"}
                    self.assertEqual(premium_comment_ink(theme, design), expected)
                    self.assertEqual(design["body_text_color"], "#ecf4ff")
        # Check both transition points between gradients and solid ink.
        for channel in range(256):
            bg = "#" + f"{channel:02x}" * 3
            design = {"content_background_color": bg, "body_text_color": "#ecf4ff"}
            mode = premium_comment_ink("soho", design)
            bound = {"light": "#f1e2ac", "dark": "#835000", "solid": reader_palette("soho", design)["ink"]}
            text = _luminance(bound[mode]) + 0.05
            surface = _luminance(bg) + 0.05
            self.assertGreaterEqual(max(text, surface) / min(text, surface), 4.5, bg)

    def test_default_comment_times_use_readable_custom_ink_on_both_routes(self):
        for theme in ("default", "default_right"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for color, expected in (
                ("#2f241c", "#604f40"),
                ("#456789", "#456789"),
                ("#dadada", "#1f2937"),
            ):
                set_blog_preferences(self.author, {
                    "design_customizations": {theme: {"body_text_color": color}},
                })
                for url in (
                    reverse("user_blog", args=[self.author.username]),
                    reverse("post_detail", args=[self.post.pk]),
                ):
                    with self.subTest(theme=theme, color=color, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertContains(response, 'class="comment-time"')
                        html = response.content.decode(response.charset)
                        rule = html.partition("@media (min-width: 576.01px) {")[2].partition("}")[0]
                        self.assertIn(".comment-body .comment-time", rule)
                        self.assertIn(f"color: {expected};", rule)
                        self.assertIn("background-color: #fff;", rule)
                        self.assertIn("opacity: 1 !important;", rule)

    def test_default_comment_time_contrast_boundary(self):
        from blog.templatetags.custom_tags import default_comment_time_color

        self.assertEqual(default_comment_time_color("#767676"), "#767676")
        self.assertEqual(default_comment_time_color("#777777"), "#1f2937")
        self.assertEqual(default_comment_time_color(" #2F241C "), "#604f40")
        self.assertEqual(default_comment_time_color("#000;foo"), "#604f40")
        self.assertEqual(default_comment_time_color(None), "#604f40")

    def test_custom_reader_colors_on_list_and_detail(self):
        for theme in ("simple_pattern", "simple_image", "simple_retro", "soho"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for url in (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[self.post.pk]),
            ):
                with self.subTest(theme=theme, url=url):
                    # Empty preferences can inherit a legacy palette for the test user ID.
                    set_blog_preferences(self.author, {
                        "design_customizations": get_default_design_customizations(),
                    })
                    self.assertNotContains(self.client.get(url, follow=True), "--bp-reader-ink:")
                    set_blog_preferences(self.author, {
                        "design_customizations": {theme: {
                            "content_background_color": "#14283b",
                            "body_text_color": "#ecf4ff",
                        }},
                    })
                    response = self.client.get(url, follow=True)
                    self.assertContains(response, "--bp-reader-bg: #14283b;")
                    self.assertContains(response, "--bp-reader-ink: #ecf4ff;")
                    self.assertContains(response, "--bp-reader-accent: #ecf4ff;")

    def test_text_only_customization_protects_comments_without_rewriting_saved_colors(self):
        from blog.services import get_blog_preferences

        for theme in ("simple_pattern", "simple_image", "simple_retro", "soho"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            defaults = get_default_design_customizations()[theme]
            for color in ("#ecf4ff", "#264563"):
                set_blog_preferences(self.author, {
                    # Pin the factory surface even when this test ID has legacy preferences.
                    "design_customizations": {theme: {**defaults, "body_text_color": color}},
                })
                expected = defaults["body_text_color"] if color == "#ecf4ff" else color
                for url in (
                    reverse("user_blog", args=[self.author.username]),
                    reverse("post_detail", args=[self.post.pk]),
                ):
                    with self.subTest(theme=theme, color=color, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertContains(response, f"--bp-reader-ink: {expected};")
                        self.assertContains(response, f"--bp-reader-bg: {defaults['content_background_color']};")
                        active = get_blog_preferences(self.author)["active_design_customization"]
                        self.assertEqual(active["body_text_color"], color)

    def test_reader_palette_preserves_readable_ink_and_rejects_invalid_colors(self):
        from blog.templatetags.custom_tags import reader_palette

        def palette(bg, ink, theme="simple_pattern"):
            return reader_palette(theme, {"content_background_color": bg, "body_text_color": ink})

        self.assertIsNone(palette("#14283b", "#ecf4ff", "default"))
        self.assertIsNone(palette("#FFFEFB", "#57534E"))
        self.assertIsNone(palette("#FFFEFB", "invalid"))
        self.assertEqual(palette("#FFFEFB", "#ecf4ff")["ink"], "#57534e")
        self.assertEqual(palette("#fffefb", "#264563")["ink"], "#264563")
        self.assertIsNone(palette("#fff;bad", "#abc123"))
        self.assertEqual(palette("#14283b", "invalid")["ink"], "#ffffff")
        self.assertEqual(palette("#777777", "#57534e")["ink"], "#000000")
        light = palette("#fff6df", "#264563")
        self.assertEqual(light["ink"], "#264563")
        self.assertEqual(light["accent"], "#3d6d86")

    def test_static_comment_text_uses_readable_mobile_size(self):
        css = (
            Path(settings.BASE_DIR) / "blog/static/blog/css/comment_text_fix.css"
        ).read_text(encoding="utf-8")
        self.assertIn("@media (max-width: 576px)", css)
        self.assertIn("font-size: 16px !important;", css)
        self.assertIn("font-size: 12px !important;", css)

    def test_risky_designs_render_their_own_mobile_comment_surfaces(self):
        url = reverse("user_blog", args=[self.author.username])
        detail_url = reverse("post_detail", args=[self.post.pk])

        for template, surface in self.CONTRAST_SURFACES.items():
            with self.subTest(template=template):
                self.author.profile.template = template
                self.author.profile.save(update_fields=["template"])
                for render_url in (url, detail_url):
                    response = self.client.get(render_url, follow=True)
                    self.assertEqual(response.status_code, 200)
                    content = response.content.decode(response.charset)
                    self.assertIn(surface, content)
                    self.assertIn("@media (max-width: 576px)", content)

        self.author.profile.template = "default"
        self.author.profile.save(update_fields=["template"])
        response = self.client.get(url)
        content = response.content.decode(response.charset)
        self.assertNotIn("--bp-mobile-comment-surface:", content)
