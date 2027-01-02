import re

from django.contrib.auth.models import User
from django.template.loader import get_template
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from blog.models import Comment, Post, Profile, UserBox
from blog.services import (
    POST_DATE_EFFECT_OPTIONS,
    POST_DATE_STYLE_OPTIONS,
    resolve_design_template_name,
    set_blog_preferences,
)


class ActiveDesignRenderMatrixTests(TestCase):
    POST_TITLE = "Registry matrix post"
    POST_BODY = "Registry matrix body"
    COMMENT_BODY = "Registry matrix comment"
    CUSTOM_POST_TITLE_COLOR = "#123abc"

    SPECIAL_DESIGNS = frozenset({
        "soho",
        "magazin",
        "nebeska_klasika",
        "ponocna_elegancija",
        "ruzicasti_vrt",
        "stara_aleja",
        "staza_prema_vrhovima",
        "jedro_u_suton",
        "misticno_jezero",
    })
    BESPOKE_DATE_DESIGNS = {
        "ponocna_elegancija": "pe-post-date",
        "ruzicasti_vrt": "rv-post-date",
        "stara_aleja": "sa-post-date",
        "staza_prema_vrhovima": "spv-post-date",
        "jedro_u_suton": "jus-post-date",
        "misticno_jezero": "mj-post-date",
    }
    BESPOKE_TITLE_BOX_PREFIXES = {
        "ponocna_elegancija": "pe",
        "ruzicasti_vrt": "rv",
        "stara_aleja": "sa",
        "staza_prema_vrhovima": "spv",
        "jedro_u_suton": "jus",
        "misticno_jezero": "mj",
    }

    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(
            username="design-matrix-author",
            password="test-password",
        )
        cls.author.profile.blog_name = "Registry matrix blog"
        cls.author.profile.save(update_fields=["blog_name"])

        cls.post = Post.objects.create(
            author=cls.author,
            title=cls.POST_TITLE,
            content=f"<p>{cls.POST_BODY}</p>",
            status="published",
        )
        cls.commenter = User.objects.create_user(
            username="design-matrix-commenter",
            password="test-password",
        )
        Comment.objects.create(
            post=cls.post,
            author=cls.commenter,
            content=cls.COMMENT_BODY,
        )

        registry_keys = cls.registry_keys()
        set_blog_preferences(cls.author, {
            "blog_archive_mode": "both",
            "design_customizations": {
                key: {"post_title_color": cls.CUSTOM_POST_TITLE_COLOR}
                for key in registry_keys
            },
        })

    @classmethod
    def registry_keys(cls):
        return tuple(key for key, _label in Profile.TEMPLATE_CHOICES)

    def test_every_registered_design_renders_public_blog(self):
        registry = set(self.registry_keys())
        families = {
            "special": self.SPECIAL_DESIGNS,
            "standard_shared": registry - self.SPECIAL_DESIGNS,
        }

        self.assertFalse(families["special"] - registry)
        self.assertFalse(families["special"] & families["standard_shared"])
        self.assertEqual(set().union(*families.values()), registry)
        self.assertEqual(len(registry), len(self.registry_keys()))

        url = reverse("user_blog", args=[self.author.username])
        for family, template_keys in families.items():
            for template_key in sorted(template_keys):
                with self.subTest(family=family, template=template_key):
                    self.author.profile.template = template_key
                    self.author.profile.save(update_fields=["template"])

                    expected_template = resolve_design_template_name(template_key)
                    self.assertIsNotNone(get_template(expected_template))

                    response = self.client.get(url)

                    self.assertEqual(response.status_code, 200)
                    self.assertTemplateUsed(response, expected_template)
                    self.assertContains(response, self.POST_TITLE, html=False)
                    self.assertContains(response, self.POST_BODY, html=False)
                    self.assertContains(
                        response,
                        f'id="comments-{self.post.pk}"',
                        html=False,
                    )
                    self.assertContains(
                        response,
                        f"--post-title-color: {self.CUSTOM_POST_TITLE_COLOR};",
                        html=False,
                    )
                    self.assertContains(
                        response,
                        "data-post-primary-date",
                        count=1,
                        html=False,
                    )
                    self.assertContains(
                        response,
                        'id="blogplatform-date-style-contract"',
                        count=1,
                        html=False,
                    )
                    publication_datetime = timezone.localtime(
                        self.post.publication_datetime
                    )
                    duplicate_author_line_date = publication_datetime.strftime(
                        "%d.%m.%Y %H:%M"
                    )
                    content = response.content.decode(response.charset)
                    author_line = re.search(
                        r'<span class="post-author-line">(.*?)</div>',
                        content,
                        flags=re.DOTALL,
                    )
                    self.assertIsNotNone(author_line)
                    self.assertIn(
                        duplicate_author_line_date,
                        author_line.group(1),
                    )

                    self.assertEqual(list(response.context["page_obj"]), [self.post])
                    self.assertTrue(
                        self.post.comments.filter(content=self.COMMENT_BODY).exists()
                    )
                    self.assertTrue(response.context["month_calendar"])
                    self.assertTrue(response.context["archives"])
                    self.assertEqual(
                        response.context["blog_preferences"]
                        ["active_design_customization"]["post_title_color"],
                        self.CUSTOM_POST_TITLE_COLOR,
                    )

    def test_terminal_body_theme_css_is_scoped_to_its_intended_family(self):
        url = reverse("user_blog", args=[self.author.username])
        css_expectations = {
            "default": "body { background:#ffffff; color:#1f2937;",
            "dark": "body { background-color:#111; color:#fff;",
            "classic": "body { background:#f6f6f4; color:#1f1f1f;",
            "litica_noci": "background: #000000;",
        }
        default_fallback = css_expectations["default"]

        for template_key, expected_css in css_expectations.items():
            with self.subTest(template=template_key):
                self.author.profile.template = template_key
                self.author.profile.save(update_fields=["template"])

                response = self.client.get(url)
                content = response.content.decode(response.charset)

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, expected_css, html=False)
                if template_key != "default":
                    self.assertNotIn(default_fallback, content)

    def test_shared_date_style_contract_preserves_all_style_families(self):
        self.author.profile.template = "nebeska_klasika"
        self.author.profile.save(update_fields=["template"])

        response = self.client.get(
            reverse("user_blog", args=[self.author.username])
        )
        content = response.content.decode(response.charset)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(content.count('id="blogplatform-date-style-contract"'), 1)
        self.assertIn(
            "--date-scale-factor: calc(var(--post-date-scale, 100) / 100);",
            content,
        )
        self.assertIn(".blog-date-shell.blog-date-effect-solid", content)
        self.assertIn(".blog-date-shell.blog-date-effect-duo", content)
        self.assertIn(".blog-date-shell.blog-date-effect-gradient", content)
        for style in (
            "classic_vertical",
            "slim_vertical",
            "card",
            "minimal_inline",
            "split",
            "ribbon",
            "boxed_number",
            "corner_tag",
            "soft",
            "newspaper",
        ):
            with self.subTest(style=style):
                self.assertIn(f".blog-date-style-{style}", content)
        self.assertIn(
            ".blog-date-shell.blog-date-style-minimal_inline .blog-date-main,",
            content,
        )
        self.assertIn(
            ".blog-date-shell.blog-date-style-minimal_inline .blog-date-inline,",
            content,
        )
        self.assertIn(
            ".blog-date-shell.blog-date-style-split .blog-date-main,",
            content,
        )

    def test_simple_reader_surfaces_respect_custom_colors(self):
        from blog.services import get_default_design_customizations

        marker = ".blog-posts-shell--simple .blog-pagination a:is(:hover, :active, :focus-visible)"
        for theme in ("simple_pattern", "simple_image", "simple_retro"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for field in (None, "body_text_color", "box_background_color"):
                designs = get_default_design_customizations()
                if field:
                    designs[theme][field] = "#123456"
                set_blog_preferences(self.author, {"design_customizations": designs})
                for url in (
                    reverse("user_blog", args=[self.author.username]),
                    reverse("post_detail", args=[self.post.pk]),
                ):
                    with self.subTest(theme=theme, field=field, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertEqual(response.status_code, 200)
                        profile_link = "--retro-profile-link" if theme == "simple_retro" else "--panel-link"
                        self.assertContains(response, f"{profile_link}: ")
                        self.assertContains(response, "--profile-action-color: var(--panel-link, var(--retro-profile-link))")
                        self.assertContains(response, "--bs-btn-color: var(--profile-action-color)")
                        self.assertContains(response, "color: var(--profile-action-color) !important")
                        self.assertContains(response, ".blog-profile-panel--simple .dropdown-item.text-danger:is(:hover, :focus-visible)")
                        self.assertEqual(
                            marker in response.content.decode(response.charset),
                            theme != "simple_retro" and field is None,
                        )

    def test_core_post_date_ink_only_applies_to_factory_settings(self):
        from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS
        from blog.templatetags.custom_tags import factory_post_date_ink

        themes = (
            "classic", "classic_right", "dark", "dark_right", "simple_pattern",
            "simple_image", "simple_retro", "soho", "magazin", "stara_aleja",
            "ponocna_elegancija", "ruzicasti_vrt", "staza_prema_vrhovima", "misticno_jezero",
        )
        for theme in themes:
            factory = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
            with self.subTest(theme=theme):
                self.assertIsNotNone(factory_post_date_ink(theme, factory))
            for field, value in (
                ("post_date_style", "ribbon"),
                ("post_date_effect", "gradient"),
                ("post_date_color_1", "#123456"),
                ("post_date_color_2", "#234567"),
                ("content_background_color", "#345678"),
                ("body_text_color", "#456789"),
            ):
                with self.subTest(theme=theme, field=field):
                    palette = {**factory, field: value}
                    self.assertIsNone(factory_post_date_ink(theme, palette))
        self.assertIsNone(factory_post_date_ink("default", DEFAULT_DESIGN_CUSTOMIZATIONS["default"]))

    def test_photo_headings_and_dates_have_independent_guards(self):
        from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS
        from blog.templatetags.custom_tags import _luminance, photo_post_surface, post_date_ink

        for theme, prefix in self.BESPOKE_TITLE_BOX_PREFIXES.items():
            factory = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
            with self.subTest(theme=theme):
                surface = photo_post_surface(theme, factory)
                if theme == "jedro_u_suton":
                    self.assertIsNone(surface)
                    continue
                self.assertEqual(surface["prefix"], prefix)
                self.assertEqual(surface["title"], prefix in {"rv", "spv", "mj"})
                inks = post_date_ink(theme, factory)
                self.assertTrue(inks)
                if surface["title"]:
                    inks += (factory["post_title_color"],)
                for ink in inks:
                    a, b = sorted(_luminance(c) + 0.05 for c in (ink, surface["background"]))
                    self.assertGreaterEqual(b / a, 4.5)
                custom = dict(factory, post_title_color="#123abc")
                self.assertFalse(photo_post_surface(theme, custom)["title"])
                for key in ("body_text_color", "content_background_color"):
                    article = dict(factory, **{key: "#14283b"})
                    self.assertEqual(photo_post_surface(theme, article), surface)
                    self.assertEqual(post_date_ink(theme, article), post_date_ink(theme, factory))
                    for field, value in (("post_date_effect", "gradient"), ("post_date_style", "ribbon"),
                                         ("post_date_color_1", "#123456"), ("post_date_color_2", "#234567")):
                        self.assertIsNone(post_date_ink(theme, {**article, field: value}), (theme, field))
                self.assertIsNone(post_date_ink(theme, None))
                self.assertIsNone(post_date_ink(theme, {}))
                self.assertEqual(post_date_ink(theme, dict(factory, post_title_color="#123abc")),
                                 post_date_ink(theme, factory))
                self.assertEqual(photo_post_surface(theme, dict(factory, post_date_effect="duo")), surface)

    def test_photo_post_title_choices_are_independent_on_list_and_detail(self):
        from blog.services import get_default_design_customizations

        for theme, prefix in self.BESPOKE_TITLE_BOX_PREFIXES.items():
            if prefix == "jus":
                continue
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for changes in ({}, {"post_title_size": "37"}, {"post_title_font": "verdana"},
                            {"post_title_size": "37", "post_title_font": "verdana", "post_title_color": "#abc123"}):
                designs = get_default_design_customizations()
                designs[theme].update(changes)
                set_blog_preferences(self.author, {"design_customizations": designs})
                for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                    with self.subTest(theme=theme, changes=changes, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertEqual(response.status_code, 200)
                        html = response.content.decode()
                        match = re.search(r'<h4 class="([^"]*photo-post-heading[^"]*)">' + self.POST_TITLE, html)
                        self.assertIsNotNone(match)
                        classes = match.group(1).split()
                        self.assertEqual("has-custom-size" in classes, "post_title_size" in changes)
                        self.assertEqual("has-custom-font" in classes, "post_title_font" in changes)
                        self.assertEqual("has-title-panel" in classes,
                                         prefix in {"rv", "spv", "mj"} and "post_title_color" not in changes)
                        self.assertEqual(html.count('class="mb-0 photo-post-heading'), 1)

    def test_long_photo_titles_wrap_on_list_and_detail(self):
        self.post.title = "DugiNaslov" * 8
        self.post.save(update_fields=["title"])
        for theme, prefix in self.BESPOKE_TITLE_BOX_PREFIXES.items():
            if theme == "stara_aleja":
                continue
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                with self.subTest(theme=theme, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertContains(response, self.post.title)
                    html = response.content.decode()
                    self.assertRegex(
                        html,
                        rf":is\([^)]*\.{prefix}-post[^)]*\) > \.d-flex > h4 \{{\s*overflow-wrap: anywhere;",
                    )
                    self.assertNotIn(f".{prefix}-post > .d-flex > h4 {{", html)

    def test_alley_date_backing_follows_factory_ink_and_yields_to_preview(self):
        from blog.services import get_default_design_customizations

        self.author.profile.template = "stara_aleja"
        self.author.profile.save(update_fields=["template"])
        selector = "html:not(:has(#blogplatform-live-date-override-style)) .sa-post-date .blog-date-main"
        for changes in ({}, {"post_date_effect": "duo"}, {"post_date_color_1": "#123456"},
                        {"post_date_style": "ribbon"}, {"content_background_color": "#ffffff"},
                        {"content_background_color": "#14283b", "body_text_color": "#ecf4ff"},
                        {"content_background_color": "#14283b", "post_date_color_2": "#234567"}):
            designs = get_default_design_customizations()
            designs["stara_aleja"].update(changes)
            set_blog_preferences(self.author, {"design_customizations": designs})
            for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                with self.subTest(changes=changes, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertEqual(response.status_code, 200)
                    html = response.content.decode()
                    default_date = not any(key.startswith("post_date_") for key in changes)
                    self.assertEqual(selector in html, default_date)
                    if default_date:
                        self.assertIn("background: #fbf3e7;", html.partition(selector)[2].partition("}")[0])

    def test_studio_sidebar_uses_outer_background_and_keeps_readable_choices(self):
        from blog.templatetags.custom_tags import studio_outer_palette

        choices = {"outer_background_color_1": "#f6ffff", "body_text_color": "#001842",
                   "box_title_color": "#012245", "blog_title_color": "#234567"}
        colors = studio_outer_palette(choices)
        self.assertEqual(colors["heading"], "#012245")
        self.assertEqual(colors["title"], "#234567")
        self.assertEqual(colors["ink"], "#001842")
        self.assertEqual(colors, studio_outer_palette(dict(choices, content_background_color="#000000")))
        self.assertEqual(studio_outer_palette(None), studio_outer_palette({"body_text_color": "invalid"}))

    def test_studio_calendar_and_profile_contrast_on_tinted_surfaces(self):
        from blog.templatetags.custom_tags import _luminance, studio_outer_palette

        for gray in range(256):
            page = "#" + f"{gray:02x}" * 3
            colors = studio_outer_palette({
                "outer_background_color_1": page, "body_text_color": page, "box_title_color": page,
            })
            for part, ink in colors.items():
                alpha = {"day": 0.14, "post": 0.82, "arrow": 0.26}.get(part, 0)
                c = gray / 255 * (1 - alpha) + alpha
                backing = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) + 0.05
                foreground = _luminance(ink) + 0.05
                ratio = max(backing, foreground) / min(backing, foreground)
                self.assertGreaterEqual(ratio, 4.5, (page, part))

    def test_photo_sidebar_keeps_custom_ink_and_wraps_titles_and_content(self):
        title = "LongTitle" * 9
        UserBox.objects.create(user=self.author, title=title, content="LongContent" * 10, position="left")
        themes = dict(self.BESPOKE_TITLE_BOX_PREFIXES, nebeska_klasika="nk")
        for theme, prefix in themes.items():
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            set_blog_preferences(self.author, {
                "blog_archive_mode": "both",
                "design_customizations": {theme: {"box_title_color": "#777777"}},
            })
            for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                with self.subTest(theme=theme, url=url):
                    html = self.client.get(url, follow=True).content.decode()
                    self.assertIn(f'class="{prefix}-box-title box-title">{title}</div>', html)
                    self.assertIn("--box-title-color: #777777;", html)
                    heading = html.split(f".{prefix}-theme :is(.{prefix}-side-title,", 1)[1].split("}", 1)[0]
                    self.assertIn(f".{prefix}-archive-title", heading)
                    self.assertIn(f".{prefix}-box-title", heading)
                    self.assertIn("background-color: #000000;", heading)
                    self.assertIn("overflow-wrap: anywhere;", heading)
                    self.assertRegex(html, rf"\.{prefix}-box-content \{{\s+overflow-wrap: anywhere;")
                    self.assertIn(f".{prefix}-archive-link:focus-visible", html)

    def test_sidebar_heading_surface_keeps_readable_panels(self):
        from blog.templatetags.custom_tags import _luminance, sidebar_heading_surface

        for panel in ("#faf7f0", "#0c1424", "#fff7f8", "#402e22", "#34261d", "#2d1f18", "#2a123e"):
            self.assertEqual(sidebar_heading_surface(None, panel), panel)
            self.assertEqual(sidebar_heading_surface({"box_title_color": "bad"}, panel), panel)
            for gray in range(256):
                ink = "#" + f"{gray:02x}" * 3
                surface = sidebar_heading_surface({"box_title_color": ink}, panel)
                foreground = _luminance(ink) + 0.05
                original = _luminance(panel) + 0.05
                backing = _luminance(surface) + 0.05
                if max(foreground, original) / min(foreground, original) >= 4.57:
                    self.assertEqual(surface, panel)
                self.assertGreaterEqual(max(foreground, backing) / min(foreground, backing), 4.5, (ink, panel))

    def test_magazine_calendar_text_contrast_on_custom_surfaces(self):
        from blog.templatetags.custom_tags import _luminance, magazine_calendar_palette

        self.assertEqual(magazine_calendar_palette(None), magazine_calendar_palette({"post_date_color": "invalid"}))
        for gray in range(256):
            panel = "#" + f"{gray:02x}" * 3
            colors = magazine_calendar_palette({
                "header_background_color_1": panel, "body_text_color": panel, "post_date_color": panel,
            })
            for part, ink in colors.items():
                c = gray / 255 if part != "plain" else 0.65 + gray / 255 * 0.35
                backing = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) + 0.05
                foreground = _luminance(ink) + 0.05
                self.assertGreaterEqual(max(backing, foreground) / min(backing, foreground), 4.5, (panel, part))

    def test_special_weekdays_and_links_share_a_scroll_region_on_list_and_detail(self):
        for theme in sorted(self.SPECIAL_DESIGNS):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for url in (reverse("user_blog", args=[self.author.username]), reverse("post_detail", args=[self.post.pk])):
                with self.subTest(theme=theme, url=url):
                    html = self.client.get(url, follow=True).content.decode()
                    region = html.split('calendar-scroll-region" role="region"', 1)[1].split("</section>", 1)[0]
                    self.assertIn('tabindex="0"', region)
                    self.assertRegex(region, r'(?s)-calendar-weekdays".*?-calendar-grid".*?<a data-calendar-day .*?-calendar-day--has-post')
                    self.assertIn('querySelectorAll("a.calendar-day, a[data-calendar-day]")', html)
                    self.assertIn('closest("a.calendar-day, a[data-calendar-day]")', html)
                    self.assertIn('a[data-calendar-day]:focus-visible', html)

    def test_reader_dates_keep_authored_settings_and_factory_ink(self):
        from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS
        from blog.templatetags.custom_tags import factory_post_date_ink, post_date_ink

        for theme in ("simple_pattern", "simple_image", "simple_retro", "soho"):
            factory = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
            palette = dict(factory, body_text_color="#ecf4ff")
            with self.subTest(theme=theme):
                self.assertEqual(post_date_ink(theme, palette), factory_post_date_ink(theme, factory))
                palette["content_background_color"] = "#14283b"
                self.assertEqual(post_date_ink(theme, palette), ("#ecf4ff", "#ecf4ff"))
                palette["content_background_color"] = "#777777"
                self.assertEqual(post_date_ink(theme, palette), ("#000000", "#000000"))
                for key, value in (
                    ("post_date_style", "ribbon"), ("post_date_effect", "gradient"),
                    ("post_date_color_1", "#123456"), ("post_date_color_2", "#234567"),
                ):
                    self.assertIsNone(post_date_ink(theme, {**palette, key: value}), key)
        self.assertIsNone(post_date_ink("soho", None))
        self.assertIsNone(post_date_ink("soho", {"content_background_color": "invalid"}))

    def test_reader_date_ink_accounts_for_card_and_day_tints(self):
        from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS
        from blog.templatetags.custom_tags import post_date_ink

        # White works on the plain background but has little or no margin on the tints.
        for theme, expected in (
            ("simple_pattern", ("#000000", "#000000")),
            ("simple_image", ("#000000", "#000000")),
            ("simple_retro", ("#ffffff", "#ffffff")),
            ("soho", ("#000000", "#ffffff")),
        ):
            design = dict(DEFAULT_DESIGN_CUSTOMIZATIONS[theme], content_background_color="#757575")
            self.assertEqual(post_date_ink(theme, design), expected, theme)

    def test_post_date_and_title_styles_on_list_and_detail(self):
        from blog.services import get_default_design_customizations

        for theme, background, use_ink in (
            ("simple_pattern", "#fffefb", True),
            ("simple_pattern", "#fbe9b1", True),
            ("simple_image", "#777777", True),
            ("simple_retro", "#14283b", True),
            ("soho", "#777777", True),
            ("soho", "#fbf8f3", True),
            ("dark_right", None, True),
            ("default", None, False),
        ):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            designs = get_default_design_customizations()
            if background:
                designs[theme]["content_background_color"] = background
            set_blog_preferences(self.author, {"design_customizations": designs})
            for url in (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[self.post.pk]),
            ):
                with self.subTest(theme=theme, background=background, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertEqual(response.status_code, 200)
                    html = response.content.decode(response.charset)
                    self.assertEqual("html:not(:has(#blogplatform-live-date-override-style))" in html, use_ink)
                    self.assertEqual(
                        "flex-basis: min(9rem, 100%)" in html,
                        theme in ("simple_pattern", "simple_image", "simple_retro", "dark_right"),
                    )

    def test_default_date_contrast_guard_preserves_custom_colors_and_effects(self):
        url = reverse("user_blog", args=[self.author.username])
        marker = "--date-secondary: #755600;"
        cases = [
            ("#7a2cff", "#ffd200", "gradient", True),
            ("#123456", "#ffd200", "gradient", False),
            ("#7a2cff", "#123456", "gradient", False),
            ("#7a2cff", "#ffd200", "solid", False),
            ("#7a2cff", "#ffd200", "duo", False),
        ]
        for template in ("default", "default_right"):
            self.author.profile.template = template
            self.author.profile.save(update_fields=["template"])
            for primary, secondary, effect, guarded in cases:
                with self.subTest(template=template, primary=primary, secondary=secondary, effect=effect):
                    set_blog_preferences(self.author, {"design_customizations": {template: {
                        "post_date_color_1": primary,
                        "post_date_color_2": secondary,
                        "post_date_effect": effect,
                    }}})
                    response = self.client.get(url)
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(marker in response.content.decode(), guarded)

    def test_scenic_profile_uses_legible_local_colors(self):
        from blog.templatetags.custom_tags import _luminance, scenic_profile_palette

        for theme, paper in (("planine_u_magli", "#f9fafc"), ("vodopad_u_magli", "#f6f8f3"),
                             ("nebeski_mir", "#f1f5fb")):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            for bg, ink, expected, mode in (
                ("transparent", "#334455", "#334455", "dark"),
                ("#112233", "#bbbbbb", "#bbbbbb", "light"),
                ("#777777", "#fffbe5", "#000000", "solid"),
            ):
                design = {"body_text_color": ink, "content_background_color": bg}
                colors = scenic_profile_palette(theme, design)
                self.assertEqual(colors["paper"], paper if bg == "transparent" else bg)
                self.assertEqual(colors["ink"], expected)
                self.assertEqual(colors["premium"], mode)
                levels = [_luminance(colors[key]) + 0.05 for key in ("paper", "ink")]
                self.assertGreaterEqual(max(levels) / min(levels), 4.5)
                set_blog_preferences(self.author, {"design_customizations": {theme: design}})
                for url in (reverse("user_blog", args=[self.author.username]),
                            reverse("post_detail", args=[self.post.pk])):
                    with self.subTest(theme=theme, url=url, bg=bg):
                        response = self.client.get(url, follow=True)
                        self.assertContains(response, f"--profile-paper: {colors['paper']};")
                        self.assertContains(response, f"--profile-ink: {expected};")
                        self.assertContains(response, ".blog-profile-panel__identity a:focus-visible")
        self.assertIsNone(scenic_profile_palette("polarna_svjetlost", {}))
        self.assertIsNone(scenic_profile_palette("default", {}))

    def test_sunset_cloud_and_forest_profiles_handle_both_paper_colors(self):
        from blog.services import get_default_design_customizations
        from blog.templatetags.custom_tags import scenic_profile_palette

        defaults = get_default_design_customizations()
        for theme, paper, ink, premium in (
            ("zlatni_horizont", "#1b110d", "#f5dfc6", "light"),
            ("iznad_oblaka", "#fff7fc", "#5f6670", "dark"),
            ("sumska_svjetlost", "#f5fbef", "#5d6957", "dark"),
        ):
            self.author.profile.template = theme
            self.author.profile.is_premium = True
            self.author.profile.save(update_fields=["template", "is_premium"])
            for overrides, expected in (
                ({}, (paper, ink, premium)),
                ({"content_background_color": "#182033", "body_text_color": "#eef4ff"},
                 ("#182033", "#eef4ff", "light")),
                ({"content_background_color": "#f8f2f1", "body_text_color": "#392047"},
                 ("#f8f2f1", "#392047", "dark")),
                ({"content_background_color": "#777777", "body_text_color": "#eeeedd"},
                 ("#777777", "#000000", "solid")),
            ):
                with self.subTest(theme=theme, overrides=overrides):
                    design = {**defaults[theme], **overrides}
                    colors = scenic_profile_palette(theme, design)
                    self.assertEqual((colors["paper"], colors["ink"], colors["premium"]), expected)
                    set_blog_preferences(self.author, {"design_customizations": {theme: design}})
                    for url in (reverse("user_blog", args=[self.author.username]),
                                reverse("post_detail", args=[self.post.pk])):
                        response = self.client.get(url, follow=True)
                        self.assertContains(response, f"--profile-paper: {expected[0]};")
                        self.assertContains(response, f"--profile-ink: {expected[1]};")
                        self.assertContains(response, ".blog-profile-panel__identity a:focus-visible")

    def test_polar_and_space_author_labels_have_local_surfaces(self):
        for theme in ("polarna_svjetlost", "svemirski_horizont", "default"):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            set_blog_preferences(self.author, {"design_customizations": {
                theme: {"body_text_color": "#20252a", "content_background_color": "#fffbe5"},
            }})
            for url in (reverse("user_blog", args=[self.author.username]),
                        reverse("post_detail", args=[self.post.pk])):
                with self.subTest(theme=theme, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertEqual(response.status_code, 200)
                    html = response.content.decode()
                    self.assertEqual("--author-surface: #0b2037" in html, theme != "default")
                    self.assertEqual("--author-surface: #f1fbff" in html, theme == "polarna_svjetlost")
                    if theme != "default":
                        self.assertIn("background-image: var(--author-gradient)", html)
                        self.assertIn("color: var(--author-crown)", html)

    def test_scenic_date_wrapping_preserves_selected_scale(self):
        for theme, scale, wrap in (
            ("vodopad_u_magli", "170", True),
            ("planine_u_magli", "120", True),
            ("nebeski_mir", "101", True),
            ("sumska_svjetlost", "170", True),
            ("sumska_svjetlost", "100", False),
            ("zlatni_horizont", "170", True),
            ("zlatni_horizont", "100", False),
            ("iznad_oblaka", "120", True),
            ("iznad_oblaka", "70", False),
            ("nebeski_mir", "100", False),
            ("planine_u_magli", "70", False),
            ("default", "170", False),
        ):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            set_blog_preferences(self.author, {"design_customizations": {
                theme: {"post_date_size": scale, "post_date_style": "corner_tag"},
            }})
            for url in (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[self.post.pk]),
            ):
                with self.subTest(theme=theme, scale=scale, url=url):
                    response = self.client.get(url, follow=True)
                    self.assertEqual(response.status_code, 200)
                    html = response.content.decode()
                    self.assertIn(f"--post-date-scale: {scale};", html)
                    self.assertIn('data-date-style="corner_tag"', html)
                    self.assertEqual(".blog-post-header .blog-date-inline-sep {" in html, wrap)
                    self.assertEqual("flex-basis: min(7rem, 100%)" in html,
                                     theme != "default")
                    # Default already protects long titles independently of the scenic flex rule.
                    self.assertRegex(
                        html, r"\.blog-post-header\s+\.blog-post-title\s*\{[^}]*overflow-wrap:\s*anywhere"
                    )
                    self.assertEqual(".blog-post-header .blog-date-style-corner_tag {" in html,
                                     theme == "vodopad_u_magli")

    def test_scenic_factory_post_dates(self):
        for theme, primary, ink, paper in (
            ("vodopad_u_magli", "#789180", "#345541", "#f6f8f3"),
            ("nebeski_mir", "#97a381", "#36567c", "#f1f5fb"),
            ("sumska_svjetlost", "#7ea06c", "#354b32", "#f5fbef"),
            ("planine_u_magli", "#8ea3bb", "#43566c", "#f9fafc"),
        ):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            urls = (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[self.post.pk]),
            )
            for color, effect, expected in (
                (primary, "solid", True),
                ("#123456", "solid", False),
                (primary, "duo", False),
                (primary, "gradient", False),
            ):
                set_blog_preferences(self.author, {"design_customizations": {
                    theme: {"post_date_color_1": color, "post_date_effect": effect},
                }})
                for url in urls:
                    with self.subTest(theme=theme, color=color, effect=effect, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertEqual(response.status_code, 200)
                        html = response.content.decode()
                        rule = f"--date-primary: {ink};\n    background: {paper} !important;"
                        self.assertEqual(rule in html, expected)
                        if expected:
                            self.assertIn(".blog-date-inline-sep) {\n    opacity: 1 !important;", html)

    def test_polar_and_space_dates_only_back_the_factory_solid_ink(self):
        for theme, primary, other in (
            ("svemirski_horizont", "#9cc8ff", "#bdefff"),
            ("polarna_svjetlost", "#bdefff", "#9cc8ff"),
        ):
            self.author.profile.template = theme
            self.author.profile.save(update_fields=["template"])
            urls = (
                reverse("user_blog", args=[self.author.username]),
                reverse("post_detail", args=[self.post.pk]),
            )
            for ink, effect, expected in (
                (primary, "solid", True),
                (other, "solid", False),
                ("#123456", "solid", False),
                (primary, "duo", False),
                (primary, "gradient", False),
            ):
                set_blog_preferences(self.author, {"design_customizations": {
                    theme: {"post_date_color_1": ink, "post_date_effect": effect},
                }})
                for url in urls:
                    with self.subTest(theme=theme, ink=ink, effect=effect, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertEqual(response.status_code, 200)
                        content = response.content.decode()
                        self.assertEqual("background: #0b2037 !important;" in content, expected)
                        if expected:
                            self.assertIn(".blog-date-inline-sep) {\n    opacity: 1;", content)

    def test_cloud_factory_reading_surfaces_preserve_custom_palette(self):
        self.author.profile.template = "iznad_oblaka"
        self.author.profile.save(update_fields=["template"])
        url = reverse("user_blog", args=[self.author.username])
        cases = [
            ("#f4c9d9", "solid", "#fff4fb", True, True),
            ("#123456", "solid", "#fff4fb", False, True),
            ("#f4c9d9", "gradient", "#fff4fb", False, True),
            ("#f4c9d9", "duo", "#123456", False, False),
            ("#f4c9d9", "solid", "#123456", True, False),
        ]
        for primary, effect, title, date_guard, title_guard in cases:
            with self.subTest(primary=primary, effect=effect, title=title):
                set_blog_preferences(self.author, {"design_customizations": {"iznad_oblaka": {
                    "post_date_color_1": primary, "post_date_effect": effect,
                    "post_title_color": title,
                }}})
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                content = response.content.decode()
                self.assertEqual("--date-primary: #514956;" in content, date_guard)
                self.assertEqual("Keep the comment section label independent" in content, title_guard)

    def test_bespoke_dates_reach_every_shared_style_effect_and_scale(self):
        url = reverse("user_blog", args=[self.author.username])
        styles = tuple(POST_DATE_STYLE_OPTIONS)
        effects = tuple(POST_DATE_EFFECT_OPTIONS)
        self.assertEqual(len(styles), 10)
        self.assertEqual(len(effects), 3)

        for template_index, (template_key, wrapper_class) in enumerate(
            self.BESPOKE_DATE_DESIGNS.items()
        ):
            self.author.profile.template = template_key
            self.author.profile.save(update_fields=["template"])
            observed_effects = set()

            for style_index, style in enumerate(styles):
                effect = effects[style_index % len(effects)]
                scale = str(70 + (template_index * 10) + (style_index * 5))
                observed_effects.add(effect)
                set_blog_preferences(self.author, {
                    "design_customizations": {
                        template_key: {
                            "post_date_style": style,
                            "post_date_effect": effect,
                            "post_date_size": scale,
                        },
                    },
                })

                with self.subTest(template=template_key, style=style, effect=effect):
                    response = self.client.get(url)
                    content = response.content.decode(response.charset)
                    self.assertEqual(response.status_code, 200)
                    self.assertContains(response, "data-post-primary-date", count=1)
                    self.assertIn(
                        f'class="{wrapper_class} blog-date-shell '
                        f'blog-date-style-{style} blog-date-effect-{effect}"',
                        content,
                    )
                    self.assertIn('class="blog-date-main"', content)
                    self.assertIn('class="blog-date-inline"', content)
                    self.assertIn(f"--post-date-scale: {scale};", content)

            self.assertEqual(observed_effects, set(effects))

    def test_bespoke_visible_title_and_box_targets_use_editor_variables(self):
        UserBox.objects.create(
            user=self.author,
            title="Bespoke hook box",
            content="Hook box body",
            position="left",
        )
        url = reverse("user_blog", args=[self.author.username])

        for template_key, prefix in self.BESPOKE_TITLE_BOX_PREFIXES.items():
            with self.subTest(template=template_key):
                self.author.profile.template = template_key
                self.author.profile.save(update_fields=["template"])
                set_blog_preferences(self.author, {
                    "analytics_live_counter_enabled": True,
                    "design_customizations": {
                        template_key: {
                            "blog_title_font": "tahoma",
                            "blog_title_color": "#123456",
                            "blog_title_size": "67",
                            "box_title_font": "verdana",
                            "box_title_color": "#654321",
                            "box_title_size": "23",
                        },
                    },
                })

                response = self.client.get(url)
                content = response.content.decode(response.charset)
                self.assertEqual(response.status_code, 200)
                self.assertIn(
                    f'class="{prefix}-title blog-page-title"',
                    content,
                )
                self.assertIn(
                    f'class="{prefix}-side-title box-title">O autoru',
                    content,
                )
                self.assertIn(
                    f'class="{prefix}-calendar-title box-title">Kalendar',
                    content,
                )
                self.assertIn(
                    f'class="{prefix}-archive-title box-title">Arhiva bloga',
                    content,
                )
                self.assertIn(
                    f'class="{prefix}-box-title box-title">Bespoke hook box',
                    content,
                )
                self.assertIn(
                    'class="sidebar-box-title">Posjetitelji',
                    content,
                )
                self.assertIn("--blog-title-color: #123456;", content)
                self.assertIn("--blog-title-size: 67px;", content)
                self.assertIn("--box-title-color: #654321;", content)
                self.assertIn("--box-title-size: 23px;", content)
                self.assertIn(
                    "font-family: var(--box-title-font, Georgia",
                    content,
                )
                self.assertNotIn("Hook box body blog-page-title", content)

    def test_soho_mobile_columns_override_fixed_desktop_widths(self):
        self.author.profile.template = "soho"
        self.author.profile.save(update_fields=["template"])

        response = self.client.get(
            reverse("user_blog", args=[self.author.username])
        )
        content = response.content.decode(response.charset)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/designs/studio.html")
        self.assertIn(
            """@media (max-width: 991.98px) {
    .blog-main-left-column,
    .blog-main-content-column {
        flex: 0 0 100% !important;
        max-width: 100% !important;
        width: 100% !important;
    }""",
            content,
        )

    def test_simple_retro_archive_modes_are_exclusive_and_keep_blog_routes(self):
        self.author.profile.template = "simple_retro"
        self.author.profile.save(update_fields=["template"])
        url = reverse("user_blog", args=[self.author.username])

        for mode, expect_calendar, expect_archive in (
            ("both", True, True),
            ("calendar", True, False),
            ("list", False, True),
        ):
            with self.subTest(mode=mode):
                set_blog_preferences(self.author, {"blog_archive_mode": mode})
                response = self.client.get(url)
                content = response.content.decode(response.charset)
                self.assertEqual(response.status_code, 200)
                self.assertEqual('class="calendar-box calendar-box--simple"' in content, expect_calendar)
                self.assertEqual('class="archive-box archive-box--simple"' in content, expect_archive)
                if expect_calendar:
                    self.assertIn('aria-label="Prethodni mjesec"', content)
                    self.assertIn('aria-label="Sljedeći mjesec"', content)
                if expect_archive:
                    self.assertIn(f'href="{url}?year=', content)

    def test_magazin_full_width_css_does_not_use_viewport_width(self):
        self.author.profile.template = "magazin"
        self.author.profile.save(update_fields=["template"])

        response = self.client.get(
            reverse("user_blog", args=[self.author.username])
        )
        content = response.content.decode(response.charset)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/designs/magazin.html")
        self.assertNotIn("width: 100vw !important;", content)
        self.assertNotIn("calc(50% - 50vw)", content)
        self.assertNotIn("calc(100vw - 290px)", content)
        self.assertIn("max-width: calc(100% - 290px) !important;", content)
        self.assertIn("width: calc(100% - 290px) !important;", content)
        self.assertIn(
            """.container-fluid.mt-3 {
    margin-top: 0 !important;
    padding: 0 !important;
    max-width: none !important;
    width: 100% !important;
    margin-left: 0 !important;
    margin-right: 0 !important;
}""",
            content,
        )

    def test_magazin_editor_targets_use_shared_semantic_classes(self):
        self.author.profile.template = "magazin"
        self.author.profile.save(update_fields=["template"])

        response = self.client.get(
            reverse("user_blog", args=[self.author.username])
        )
        content = response.content.decode(response.charset)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/designs/magazin.html")
        self.assertIn('class="magazin-blog-title blog-page-title"', content)
        self.assertIn('class="magazin-section-title box-title">Kalendar', content)
        self.assertIn('class="magazin-calendar-title box-title calendar-month-nav"', content)
        self.assertIn('class="magazin-section-title box-title">Arhiva', content)

    def test_nebeska_klasika_editor_targets_use_shared_contract(self):
        self.author.profile.template = "nebeska_klasika"
        self.author.profile.save(update_fields=["template"])
        UserBox.objects.create(
            user=self.author,
            title="Nebeska test box",
            content="Box content",
            position="left",
        )

        response = self.client.get(
            reverse("user_blog", args=[self.author.username])
        )
        content = response.content.decode(response.charset)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/designs/nebeska_klasika.html")
        self.assertIn('class="nk-title blog-page-title"', content)
        self.assertIn('class="mb-0 blog-post-title"', content)
        self.assertIn('class="nk-side-title box-title">O autoru', content)
        self.assertIn('class="nk-calendar-title box-title">Kalendar', content)
        self.assertIn('class="nk-archive-title box-title">Arhiva bloga', content)
        self.assertIn(
            'class="nk-box-title box-title">Nebeska test box',
            content,
        )
        self.assertIn('class="nk-post-date blog-date-shell ', content)
        self.assertIn('class="blog-date-main"', content)
        self.assertIn('class="blog-date-inline"', content)
        self.assertIn("font-family: var(--blog-title-font, Georgia", content)
        self.assertIn("font-size: var(--blog-title-size, clamp(1.7rem", content)
        self.assertIn("color: var(--blog-title-color, #514d57)", content)
        self.assertIn("font-family: var(--post-title-font, Georgia", content)
        self.assertIn("font-size: var(--post-title-size, clamp(1.8rem", content)
        self.assertIn("font-family: var(--box-title-font, Georgia", content)
        self.assertIn("color: var(--box-title-color, #584d46)", content)
