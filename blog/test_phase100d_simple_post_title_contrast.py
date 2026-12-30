from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import Post
from blog.services import set_blog_preferences


class FactorySimplePostTitleContrastTests(TestCase):
    def test_factory_tone_only_applies_to_unchanged_simple_paper_palettes(self):
        cases = (
            ("simple_pattern", "#2f6479"),
            ("simple_image", "#2f6479"),
            ("simple_retro", "#2f6870"),
        )
        for index, (design, tone) in enumerate(cases, start=1201):
            with self.subTest(design=design):
                author = User.objects.create_user(id=index, username=f"phase100d_{design}")
                author.profile.template = design
                author.profile.save(update_fields=["template"])
                post = Post.objects.create(
                    author=author,
                    title="A factory Simple story",
                    content="<p>Readable story</p>",
                    status="published",
                )
                for url in (
                    reverse("user_blog", args=[author.username]),
                    reverse("post_detail", args=[post.pk]),
                ):
                    html = self.client.get(url, follow=True).content.decode()
                    self.assertIn("Phase 100d:", html)
                    self.assertIn(f"--post-title-color: {tone}", html)

                set_blog_preferences(author, {
                    "design_customizations": {
                        design: {"post_title_color": "#123456"},
                    },
                })
                html = self.client.get(reverse("user_blog", args=[author.username]), follow=True).content.decode()
                self.assertNotIn("Phase 100d:", html)

                set_blog_preferences(author, {
                    "design_customizations": {
                        design: {
                            "post_title_color": "#3f7f93" if design != "simple_retro" else "#4a9aa6",
                            "content_background_color": "#f0f0f0",
                        },
                    },
                })
                html = self.client.get(reverse("user_blog", args=[author.username]), follow=True).content.decode()
                self.assertNotIn("Phase 100d:", html)

    def test_dark_article_uses_readable_factory_title_and_preserves_explicit_ink(self):
        for theme in ("simple_pattern", "simple_image", "simple_retro"):
            with self.subTest(theme=theme):
                owner = User.objects.create_user(username="ink_" + theme)
                owner.profile.template = theme
                owner.profile.save(update_fields=["template"])
                post = Post.objects.create(author=owner, title="Dark paper", content="<p>Story</p>", status="published")
                design = {"content_background_color": "#14283b"}
                for custom in (False, True):
                    if custom:
                        design["post_title_color"] = "#345678"
                    set_blog_preferences(owner, {"design_customizations": {theme: design}})
                    for url in (reverse("user_blog", args=[owner.username]), reverse("post_detail", args=[post.pk])):
                        html = self.client.get(url, follow=True).content.decode()
                        rule = "html body .blog-post-entry .blog-post-title a {"
                        if custom:
                            self.assertNotIn(rule, html)
                            self.assertIn("--post-title-color: #345678", html)
                        else:
                            expected = "#4a9aa6" if theme == "simple_retro" else "#ffffff"
                            self.assertIn(".blog-post-entry .blog-rich-content { --post-title-color: " + expected, html)
                            if theme == "simple_retro":
                                self.assertIn("--retro-profile-ink: #ffffff;", html)
                                self.assertIn("--retro-profile-link: #ffffff;", html)
                            self.assertIn(rule + "\n    color: " + expected + " !important", html)

    def test_retro_sidebar_follows_paper_unless_owner_chose_a_title(self):
        owner = User.objects.create_user(username="retro_sidebar")
        owner.profile.template = "simple_retro"
        owner.profile.save(update_fields=["template"])
        post = Post.objects.create(author=owner, title="Paper", content="<p>Story</p>", status="published")
        for paper, title, expected in (
            ("#fbfaf6", "#5a5146", None),
            ("#14283b", "#5a5146", "#ffffff"),
            ("#777777", "#5a5146", "#000000"),
            ("#14283b", "#bf7040", None),
        ):
            with self.subTest(paper=paper, title=title):
                set_blog_preferences(owner, {"design_customizations": {"simple_retro": {
                    "content_background_color": paper,
                    "box_title_color": title,
                }}})
                for url in (reverse("user_blog", args=[owner.username]), reverse("post_detail", args=[post.pk])):
                    html = self.client.get(url, follow=True).content.decode()
                    self.assertEqual("blog-main-right-column--simple-retro has-custom-paper" in html,
                                     paper != "#fbfaf6")
                    rule = ".blog-main-right-column--simple-retro { --box-title-color: "
                    if expected:
                        self.assertIn(rule + expected + "; }", html)
                    else:
                        self.assertNotIn(rule, html)
                        self.assertIn("--box-title-color: " + title, html)

    def test_simple_panel_colors_follow_box_background_independently_of_article(self):
        for theme in ("simple_pattern", "simple_image"):
            owner = User.objects.create_user(username="panel_" + theme)
            owner.profile.template = theme
            owner.profile.save(update_fields=["template"])
            post = Post.objects.create(author=owner, title="Paper", content="<p>Story</p>", status="published")
            for surface, expected, premium in (
                ("#14283b", "#ffffff", "light"),
                ("#777777", "#000000", None),
                ("#fffefb", "#57534e", "dark"),
            ):
                with self.subTest(theme=theme, surface=surface):
                    design = {"box_background_color": surface, "content_background_color": "#14283b"}
                    set_blog_preferences(owner, {"design_customizations": {theme: design}})
                    for url in (reverse("user_blog", args=[owner.username]), reverse("post_detail", args=[post.pk])):
                        html = self.client.get(url, follow=True).content.decode()
                        self.assertIn(".blog-main-right-column .blog-profile-panel--simple {", html)
                        self.assertIn(f"--panel-surface: {surface};", html)
                        self.assertIn(f"--panel-text: {expected};", html)
                        gradient = f"var(--simple-name-{premium})" if premium else "none"
                        self.assertIn(f"--panel-name: {gradient};", html)
                        month = "#4c5961" if surface == "#fffefb" else expected
                        self.assertIn(f"--panel-month: {month};", html)

            design.update(box_background_color="#14283b", box_title_color="#bf7040")
            set_blog_preferences(owner, {"design_customizations": {theme: design}})
            html = self.client.get(reverse("user_blog", args=[owner.username]), follow=True).content.decode()
            self.assertIn("--panel-month: var(--box-title-color);", html)
            self.assertIn("--box-title-color: #bf7040;", html)
