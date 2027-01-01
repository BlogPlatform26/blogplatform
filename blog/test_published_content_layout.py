from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.html_sanitizer import sanitize_post_html
from blog.models import Post, UserBox


class PublishedContentLayoutTests(TestCase):
    def test_article_links_follow_the_reading_surface_and_keep_editor_colors(self):
        from blog.services import set_blog_preferences
        from blog.templatetags.custom_tags import _luminance, article_palette

        owner = User.objects.create_user(username="article-ink")
        content = sanitize_post_html(
            '<p><a href="#comments-detail">Article link</a></p>'
            '<p><a href="#comments-detail"><span style="color:#ffdc00;background-color:#202020">'
            'Editor color</span></a></p>'
        )
        post = Post.objects.create(author=owner, title="Links", content=content, status="published")
        cases = [
            ("iznad_oblaka", "#fff7fc", None),
            ("polarna_svjetlost", "#f1fbff", None),
        ]
        for theme in ("simple_pattern", "simple_image", "simple_retro"):
            cases.append((theme, "#fbfaf6" if theme == "simple_retro" else "#fffefb", None))
            for bg in ("#14283b", "#777777", "#fafafa"):
                cases.append((theme, bg, {"content_background_color": bg, "body_text_color": "#ecf4ff"}))
        for theme, bg, design in cases:
            with self.subTest(theme=theme, background=bg):
                owner.profile.template = theme
                owner.profile.save(update_fields=["template"])
                if design:
                    set_blog_preferences(owner, {"design_customizations": {theme: design}})
                palette = article_palette(theme, design)
                for ink in (palette["accent"], palette.get("ink", palette["accent"])):
                    values = [_luminance(value) + 0.05 for value in (bg, ink)]
                    self.assertGreaterEqual(max(values) / min(values), 4.5)
                response = self.client.get(reverse("post_detail", args=[post.pk]), follow=True)
                self.assertContains(response, ".blog-post-entry .blog-rich-content a[href] {\n"
                                    f"    color: {palette['accent']};")
                self.assertContains(response, "color:#ffdc00")
                self.assertContains(response, "background-color:#202020")
        self.assertIsNone(article_palette("sumska_svjetlost", {}))

    def test_text_only_articles_wrap_and_keep_custom_title_and_paper(self):
        from blog.services import get_default_design_customizations, set_blog_preferences
        from blog.templatetags.custom_tags import _luminance, article_palette

        owner = User.objects.create_user(username="photo-article")
        word = "Chapter" * 10
        content = sanitize_post_html(
            f'<h3><a href="/profile/"><strong>Title</strong></a></h3>'
            f'<h4>{word}</h4><ul><li><a href="/profile/">{word}</a></li></ul>'
        )
        post = Post.objects.create(author=owner, title="Main", content=content, status="published")
        for theme in ("iznad_oblaka", "nebeski_mir", "planine_u_magli", "vodopad_u_magli"):
            owner.profile.template = theme
            owner.profile.save(update_fields=["template"])
            designs = get_default_design_customizations()
            design = designs[theme]
            palette = article_palette(theme, design)
            paper = palette.get("paper", "#fff7fc")
            for ink in (palette["heading"], palette["accent"]):
                levels = [_luminance(value) + 0.05 for value in (paper, ink)]
                self.assertGreaterEqual(max(levels) / min(levels), 4.5, theme)
            for custom in (False, True):
                if custom:
                    design["post_title_color"] = "#123abc"
                    self.assertNotIn("heading", article_palette(theme, design))
                set_blog_preferences(owner, {"design_customizations": designs})
                for name, arg in (("user_blog", owner.username), ("post_detail", post.pk)):
                    with self.subTest(theme=theme, route=name, custom=custom):
                        response = self.client.get(reverse(name, args=[arg]), follow=True)
                        self.assertContains(response, word, count=2)
                        css = " ".join(response.content.decode().split())
                        self.assertIn(".blog-rich-content { overflow-wrap: anywhere; }", css)
                        self.assertIn(".blog-rich-content a[href]:focus-visible", css)
                        if "paper" in palette:
                            self.assertIn(".blog-post-entry .blog-rich-content { background-color: "
                                          + paper + ";", css)
                        heading = "--post-title-color: " + palette["heading"] + ";"
                        self.assertEqual(heading in css, not custom)
                        if custom:
                            self.assertIn("--post-title-color: #123abc;", css)

    def test_waterfall_and_sky_back_saved_articles_and_signatures(self):
        from blog.services import get_default_design_customizations, set_blog_preferences
        from blog.templatetags.custom_tags import _luminance, article_palette, byline_palette

        owner = User.objects.create_user(username="saved-waterfall")
        post = Post.objects.create(author=owner, title="Paper", content="<p>Text</p>", status="published")
        for theme, paper in (("vodopad_u_magli", "#f6f8f3"), ("nebeski_mir", "#f1f5fb")):
            owner.profile.template = theme
            owner.profile.save(update_fields=["template"])
            for bg, ink, premium in (("transparent", None, "dark"), ("transparent", "#14283b", "dark"),
                                     ("#14283b", None, "light"), ("#112233", "#bbbbbb", "light"),
                                     ("#777777", "#fffbe5", "solid"), ("#fffbe5", "#334455", "dark")):
                with self.subTest(theme=theme, bg=bg, ink=ink):
                    designs = get_default_design_customizations()
                    design = designs[theme]
                    design["content_background_color"] = bg
                    if ink:
                        design["body_text_color"] = ink
                    article = article_palette(theme, design)
                    signature = byline_palette(theme, design)
                    self.assertEqual(article["paper"], paper if bg == "transparent" else bg)
                    self.assertEqual(signature["background"], article["paper"])
                    self.assertEqual(signature["premium"], premium)
                    saved = ink is not None or bg != "transparent"
                    self.assertEqual(bool(article.get("back_title")), saved)
                    if saved:
                        self.assertEqual(article["ink"], signature["ink"])
                    if ink and bg != "#777777":
                        self.assertEqual(article["ink"], ink)
                    for color in (article["heading"], article["accent"], signature["ink"], signature["accent"]):
                        levels = [_luminance(value) + 0.05 for value in (article["paper"], color)]
                        self.assertGreaterEqual(max(levels) / min(levels), 4.5)
                    set_blog_preferences(owner, {"design_customizations": designs})
                    for name, arg in (("user_blog", owner.username), ("post_detail", post.pk)):
                        response = self.client.get(reverse(name, args=[arg]), follow=True)
                        css = " ".join(response.content.decode().split())
                        self.assertIn("html body .post-author-line { background-color: "
                                      + signature["background"] + ";", css)
                        self.assertEqual("Factory body ink stays readable" in css, theme == "nebeski_mir" and not saved)
                        if saved:
                            self.assertIn(".blog-post-entry .blog-rich-content { color: " + article["ink"] + ";", css)

    def test_mountain_article_and_signature_share_saved_paper(self):
        from blog.services import get_default_design_customizations, set_blog_preferences
        from blog.templatetags.custom_tags import _luminance, article_palette, byline_palette

        theme = "planine_u_magli"
        owner = User.objects.create_user(username="mountain-paper")
        owner.profile.template = theme
        owner.profile.save(update_fields=["template"])
        content = sanitize_post_html(
            '<h4><a href="#comments-detail">Heading</a></h4>'
            '<p><span style="color:#ffdc00;background-color:#202020">Editor ink</span></p>'
        )
        post = Post.objects.create(author=owner, title="Paper", content=content, status="published")
        for paper, ink, heading in (
            ("#112233", "#fffbe5", "#fafabc"),
            ("#112233", "#5f6975", "#617181"),
            ("#777777", "#ffffff", "#888888"),
            ("#fffbe5", "#112233", "#123abc"),
            ("transparent", "#334455", "#617181"),
            ("transparent", "#fffbe5", "#617181"),
        ):
            with self.subTest(paper=paper, ink=ink, heading=heading):
                designs = get_default_design_customizations()
                design = designs[theme]
                design.update(content_background_color=paper, body_text_color=ink, post_title_color=heading)
                article = article_palette(theme, design)
                signature = byline_palette(theme, design)
                self.assertEqual(article["paper"], "#faf9f7" if paper == "transparent" else paper)
                self.assertEqual(article["paper"], signature["background"])
                self.assertEqual(article["ink"], signature["ink"])
                for key in ("ink", "accent", "heading"):
                    levels = [_luminance(color) + 0.05 for color in (article["paper"], article[key])]
                    self.assertGreaterEqual(max(levels) / min(levels), 4.5)
                if ink in ("#fffbe5", "#112233", "#334455") and paper != "transparent":
                    self.assertEqual(article["ink"], ink)
                    self.assertEqual(article["heading"], heading)
                set_blog_preferences(owner, {"design_customizations": designs})
                for name, arg in (("user_blog", owner.username), ("post_detail", post.pk)):
                    response = self.client.get(reverse(name, args=[arg]), follow=True)
                    css = " ".join(response.content.decode().split())
                    self.assertIn(".blog-post-entry .blog-post-title, .blog-post-entry .blog-rich-content:not(:empty) "
                                  f"{{ --post-title-color: {article['heading']}; background-color: {article['paper']};", css)
                    self.assertIn("color:#ffdc00", css)
                    self.assertIn("background-color:#202020", css)

    def test_dark_photo_articles_keep_heading_and_editor_overrides(self):
        from blog.services import get_default_design_customizations, set_blog_preferences
        from blog.templatetags.custom_tags import _luminance, photo_article_surface

        owner = User.objects.create_user(username="photo-article-reader")
        content = sanitize_post_html(
            '<h3><a href="/profile/"><strong>Chapter</strong></a></h3>'
            '<p><a href="/profile/"><span style="color:#ffdc00;background-color:#202020">'
            'Editor choice</span></a></p>'
        )
        post = Post.objects.create(author=owner, title="Main", content=content, status="published")
        for theme in ("misticno_jezero", "staza_prema_vrhovima", "ponocna_elegancija", "neonski_grad"):
            owner.profile.template = theme
            owner.profile.save(update_fields=["template"])
            designs = get_default_design_customizations()
            design = designs[theme]
            palette = photo_article_surface(theme, design)
            for ink in (design["body_text_color"], design["post_title_color"], palette["accent"]):
                levels = [_luminance(value) + 0.05 for value in (palette["paper"], ink)]
                self.assertGreaterEqual(max(levels) / min(levels), 4.5, theme)
            for key in ("body_text_color", "content_background_color"):
                self.assertIsNone(photo_article_surface(theme, {**design, key: "#14283b"}))
            design["post_title_color"] = "#ffe991"
            set_blog_preferences(owner, {"design_customizations": designs})
            for name, arg in (("user_blog", owner.username), ("post_detail", post.pk)):
                with self.subTest(theme=theme, route=name):
                    response = self.client.get(reverse(name, args=[arg]), follow=True)
                    css = " ".join(response.content.decode().split())
                    self.assertIn(".blog-rich-content:not(:empty) { background-color: "
                                  + palette["paper"] + ";", css)
                    self.assertIn("a[href]:not(blockquote a) { color: " + palette["accent"], css)
                    self.assertIn("--post-title-color: #ffe991;", css)
                    self.assertIn("color:#ffdc00;background-color:#202020", css)
        self.assertIsNone(photo_article_surface("asfaltni_plamen", {}))

    def test_photo_links_keep_solid_backings_and_respect_custom_palettes(self):
        from blog.services import get_default_design_customizations, set_blog_preferences
        from blog.templatetags.custom_tags import _luminance, photo_article_surface

        owner = User.objects.create_user(username="photo-link-reader")
        post = Post.objects.create(author=owner, title="Links", status="published",
                                   content='<p><a href="/profile/">Profile</a></p>')
        defaults = get_default_design_customizations()
        for theme, existing, body_ink in (
            ("litica_noci", "#000000", "#d7e4ff"),
            ("podvodna_tisina", "#010611", "#d5e5ff"),
            ("nebeska_klasika", None, "#554a44"),
            ("ruzicasti_vrt", None, "#66575a"),
            ("stara_aleja", None, "#f7ede0"),
        ):
            with self.subTest(theme=theme):
                owner.profile.template = theme
                owner.profile.save(update_fields=["template"])
                design = defaults[theme]
                palette = photo_article_surface(theme, design)
                self.assertEqual(palette["paper"] is None, existing is not None)
                paper = existing or palette["paper"]
                for ink in (body_ink, palette["accent"]):
                    levels = [_luminance(value) + 0.05 for value in (paper, ink)]
                    self.assertGreaterEqual(max(levels) / min(levels), 4.5)
                for key in ("body_text_color", "content_background_color"):
                    self.assertIsNone(photo_article_surface(theme, {**design, key: "#14283b"}))
                rule = ".blog-rich-content a[href]:not(blockquote a) { color: " + palette["accent"]
                for name, arg in (("user_blog", owner.username), ("post_detail", post.pk)):
                    response = self.client.get(reverse(name, args=[arg]), follow=True)
                    css = " ".join(response.content.decode().split())
                    self.assertIn(rule, css)
                    self.assertEqual(".blog-rich-content:not(:empty)" in css, existing is None)
                custom = {**design, "body_text_color": "#14283b"}
                set_blog_preferences(owner, {"design_customizations": {theme: custom}})
                response = self.client.get(reverse("post_detail", args=[post.pk]), follow=True)
                self.assertNotIn(rule, " ".join(response.content.decode().split()))

    def test_quote_link_and_emphasis_use_the_light_quote_surface(self):
        owner = User.objects.create_user(username="quote-reader")
        content = sanitize_post_html(
            '<blockquote><p>Quote <a href="/profile/"><em>Source</em></a>'
            '<span style="color:#ffdc00;background-color:#202020">Label</span></p></blockquote>'
        )
        post = Post.objects.create(author=owner, title="Quote", content=content, status="published")
        for theme in ("misticno_jezero", "asfaltni_plamen", "neonski_grad", "litica_noci"):
            owner.profile.template = theme
            owner.profile.save(update_fields=["template"])
            for name, arg in (("user_blog", owner.username), ("post_detail", post.pk)):
                with self.subTest(theme=theme, route=name):
                    response = self.client.get(reverse(name, args=[arg]), follow=True)
                    self.assertContains(response, "<em>Source</em>")
                    self.assertContains(response, "color:#ffdc00;background-color:#202020")
                    css = " ".join(response.content.decode().split())
                    self.assertIn("blockquote :is(p, li, div, span, strong, em) { color: inherit;", css)
                    self.assertIn(".blog-rich-content blockquote a[href] { color: #503786", css)

    def test_wide_editor_content_keeps_markup_in_posts_and_boxes(self):
        owner = User.objects.create_user(username="wide-editor-owner")
        content = sanitize_post_html(
            '<p><img src="/static/photo.png" alt="Example" width="1200" height="800"></p>'
            '<pre><code>sample_code</code></pre>'
            '<table style="width: 1080px"><tr><th colspan="2">Heading</th></tr>'
            '<tr><td>First</td><td>Last</td></tr></table>'
        )
        post = Post.objects.create(author=owner, title="Example", content=content, status="published")
        UserBox.objects.create(user=owner, position="left", title="Example", content=content)
        for theme in ("default", "simple_pattern", "soho", "magazin", "ponocna_elegancija", "stara_aleja"):
            owner.profile.template = theme
            owner.profile.save(update_fields=["template"])
            for name, arg in (("user_blog", owner.username), ("post_detail", post.pk)):
                with self.subTest(theme=theme, route=name):
                    response = self.client.get(reverse(name, args=[arg]), follow=True)
                    self.assertContains(response, '<th colspan="2">Heading</th>', count=2)
                    self.assertContains(response, '<pre><code>sample_code</code></pre>', count=2)
                    self.assertContains(response, 'width="1200" height="800"', count=2)
                    self.assertContains(response, "Tablica s vodoravnim pomicanjem", count=1)
                    self.assertContains(response, ".bp-table-scroll:focus-visible {")
                    self.assertContains(response, "html:has(.bp-table-scroll:focus-visible) {\n"
                                                  "    scroll-behavior: auto;")
