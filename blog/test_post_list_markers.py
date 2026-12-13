from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from blog.html_sanitizer import sanitize_post_html
from blog.models import Post


LISTS = (
    '<ol style="list-style-type:lower-roman;" reversed="reversed" start="4"><li>Four</li><li>Three</li></ol>'
    '<ul style="list-style-type:square;"><li>Square</li></ul>'
)


class ListMarkerTests(SimpleTestCase):
    def test_editor_markers_are_stable_across_repeated_saves(self):
        for tag, values in (
            ("ol", "decimal decimal-leading-zero lower-alpha upper-alpha lower-roman upper-roman"),
            ("ul", "disc circle square"),
        ):
            for marker in values.split():
                with self.subTest(tag=tag, marker=marker):
                    source = f'<{tag} style="list-style-type: {marker}"><li>Item</li></{tag}>'
                    cleaned = sanitize_post_html(source)
                    self.assertIn(f'list-style-type:{marker};', cleaned)
                    self.assertEqual(sanitize_post_html(cleaned), cleaned)

    def test_only_supported_list_properties_survive(self):
        for tag, attributes in (
            ("ol", 'style="list-style-type:square"'),
            ("ul", 'style="list-style-type:lower-roman" start="4" reversed'),
            ("ol", 'style="list-style-type:custom" start="four" reversed="false"'),
            ("ol", 'style="list-style-type:lower-roman;width:600px"'),
            ("ul", 'style="list-style-image:none"'),
            ("ul", 'style="color:red"'),
        ):
            with self.subTest(tag=tag, attributes=attributes):
                self.assertEqual(sanitize_post_html(f"<{tag} {attributes}><li>A</li></{tag}>"),
                                 f"<{tag}><li>A</li></{tag}>")
        self.assertNotIn("list-style-type", sanitize_post_html('<p style="list-style-type:disc;">Text</p>'))

    @patch("blog.html_sanitizer.CSSSanitizer", None)
    def test_no_css_fallback_retains_only_html_numbering(self):
        cleaned = sanitize_post_html(LISTS)
        self.assertNotIn("style", cleaned)
        self.assertIn('start="4"', cleaned)
        self.assertIn("reversed", cleaned)


class ListDraftTests(TestCase):
    def setUp(self):
        self.author = get_user_model().objects.create_user(username="list-author")
        self.client.force_login(self.author)
        self.url = reverse("autosave_post_draft")

    def test_autosave_and_dashboard_save_keep_the_same_formatted_draft(self):
        data = {"title": "List", "content": LISTS}
        response = self.client.post(self.url, data)
        pk = response.json()["draft_id"]
        draft = Post.objects.get(pk=pk, author=self.author, status="draft")
        for value in ("lower-roman", "square", 'start="4"', "reversed"):
            self.assertIn(value, draft.content)
        saved = self.client.post(reverse("blog_settings") + "?tab=postovi&post_filter=new",
                                 dict(data, save_draft="1", autosave_draft_id=pk))
        self.assertEqual(saved.status_code, 302)
        self.assertEqual(Post.objects.get(author=self.author).content, draft.content)
        edit = self.client.get(reverse("edit_post", args=[pk]))
        self.assertEqual(edit.context["form"]["content"].value(), draft.content)

    @patch("blog.html_sanitizer.sanitize_post_html", side_effect=ValueError("test"))
    def test_failed_cleaning_does_not_replace_the_draft(self, _clean):
        draft = Post.objects.create(author=self.author, status="draft", title="Original", content="<p>Saved</p>")
        response = self.client.post(self.url, {"autosave_draft_id": draft.pk, "content": LISTS})
        self.assertEqual(response.status_code, 500)
        self.assertFalse(response.json()["saved"])
        draft.refresh_from_db()
        self.assertEqual((draft.title, draft.content), ("Original", "<p>Saved</p>"))
