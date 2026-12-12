from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import Post


class DirectPostSpacingRenderTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user(username="spacing-owner", password="test-password")
        cls.post = Post.objects.create(
            author=cls.owner, title="Spacing draft", content="<p>Text</p>", status="draft"
        )

    def test_direct_post_forms_include_spacing_assets_once(self):
        self.client.force_login(self.owner)
        for url in (reverse("create_post"), reverse("edit_post", args=[self.post.pk])):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                html = response.content.decode(response.charset)
                self.assertEqual(html.count('id="blogplatformDirectSpacingStyle"'), 1)
                self.assertEqual(html.count('id="blogplatformDirectSpacingScript"'), 1)
                self.assertEqual(html.count('id="blogplatformDisableEditorSpellcheckScript"'), 1)
                self.assertIn('aria-label="Razmak redova"', html)

    def test_spacing_and_toolbar_are_shared_by_all_post_editors(self):
        self.client.force_login(self.owner)
        dashboard = reverse("blog_settings") + "?tab=postovi&post_filter="
        for url, tight_choices in (
            (dashboard + "new", True),
            (dashboard + f"edit&post_id={self.post.pk}", True),
            (reverse("create_post"), False),
            (reverse("edit_post", args=[self.post.pk]), False),
        ):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertTemplateUsed(response, "blog/components/post_line_spacing.html", count=1)
                self.assertTemplateUsed(response, "blog/components/post_form_controls.html", count=1)
                self.assertTemplateUsed(response, "blog/components/editor_popup_controls.html")
                html = response.content.decode(response.charset)
                script = html.split('<script id="blogplatformDirectSpacingScript">')[1].split('</script>')[0]
                self.assertEqual('<option value="0.8">' in script, tight_choices)
                self.assertIn('editor.model.document.on("change:data", refresh)', script)
                self.assertIn('.ck-toolbar__items .ck-button:not(.ck-dropdown__panel *)', html)
                self.assertIn('.post-authoring-form .ck-sticky-panel__content_sticky', html)
                # Dashboard pages also load popup rules scoped to the box editors.
                selector = ".post-authoring-form .ck-dropdown__panel {"
                self.assertEqual(html.count(selector), 1)
                popup = html.split(selector, 1)[1].split("}", 1)[0]
                self.assertIn("bottom: auto !important", popup)
                self.assertIn("overflow-y: auto", popup)
