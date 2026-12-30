from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from blog.models import UserBox


class BoxRecoveryWorkflowTests(TestCase):
    def setUp(self):
        self.owner = get_user_model().objects.create_user(username='box-recovery-owner')
        self.client.force_login(self.owner)
        self.box = UserBox.objects.create(user=self.owner, title='Saved title',
                                          content='<p>Saved content</p>', position='left')

    def test_editor_heading_alignment_and_spacing_survive_save(self):
        html = ('<h3 style="text-align:center;line-height:2;position:fixed" '
                'onclick="alert(1)"><strong>Heading</strong></h3>'
                '<p style="line-height:1.5">Body</p><script>alert(2)</script>')
        response = self.client.post(reverse('edit_box', args=[self.box.pk]), {
            'title': 'Formatted', 'content': html, 'position': 'left'})
        self.assertEqual(response.status_code, 302)
        self.box.refresh_from_db()
        self.assertIn('text-align:center', self.box.content)
        self.assertIn('line-height:2', self.box.content)
        self.assertIn('line-height:1.5', self.box.content)
        self.assertIn('<strong>Heading</strong>', self.box.content)
        for unsafe in ('position', 'onclick', '<script', 'alert('):
            self.assertNotIn(unsafe, self.box.content)

    def test_formatted_box_on_list_and_detail_keeps_user_title_overrides(self):
        from blog.models import Post
        from blog.services import get_default_design_customizations, set_blog_preferences

        post = Post.objects.create(author=self.owner, title="Test", status="published")
        html = ('<blockquote><p>Quoted text</p></blockquote>'
                '<ol><li><a href="/profile/">' + 'Profile' * 10 + '</a></li></ol>')
        result = self.client.post(reverse("edit_box", args=[self.box.pk]), {
            "title": "Notes", "content": html, "position": "right",
        })
        self.assertEqual(result.status_code, 302)
        for theme, surface in (("planine_u_magli", "#f1f5fb"), ("polarna_svjetlost", "#123047")):
            self.owner.profile.template = theme
            self.owner.profile.save(update_fields=["template"])
            designs = get_default_design_customizations()
            for custom in (False, True):
                if custom:
                    designs[theme]["box_title_color"] = "#abc123"
                    designs[theme]["post_title_color"] = "#135789"
                set_blog_preferences(self.owner, {"design_customizations": designs})
                for url in (reverse("user_blog", args=[self.owner.username]),
                            reverse("post_detail", args=[post.pk])):
                    with self.subTest(theme=theme, custom=custom, url=url):
                        response = self.client.get(url, follow=True)
                        self.assertContains(response, "<blockquote><p>Quoted text</p></blockquote>")
                        self.assertContains(response, "Profile" * 10)
                        css = response.content.decode().split('id="publishedBoxStyles">', 1)[1].split("</style>", 1)[0]
                        self.assertIn(f"background: {surface};", css)
                        self.assertEqual("> .sidebar-box-title" in css, not custom)
                        if theme == "polarna_svjetlost":
                            self.assertEqual("background: #123047 !important;" in css, not custom)
                            self.assertEqual(
                                ".blog-post-entry .blog-rich-content { --post-title-color: #123047; }"
                                in " ".join(response.content.decode().split()), not custom,
                            )
                        if custom:
                            self.assertContains(response, "#abc123")
                            self.assertContains(response, "#135789")

    def test_invalid_edit_retains_draft_without_changing_saved_box(self):
        response = self.client.post(reverse('edit_box', args=[self.box.pk]), {
            'title': '   ', 'content': '<p>Unsaved draft must survive</p>', 'position': 'right'})
        self.box.refresh_from_db()
        self.assertEqual(self.box.title, 'Saved title')
        self.assertEqual(self.box.content, '<p>Saved content</p>')
        self.assertEqual(self.box.position, 'left')
        self.assertEqual(response.status_code, 400)
        self.assertTrue(response.context['form'].is_bound)
        self.assertEqual(response.context['form']['content'].value(), '<p>Unsaved draft must survive</p>')
        self.assertEqual(response.context['form']['position'].value(), 'right')
        self.assertContains(response, 'id="id_title_error"', status_code=400)

    def test_invalid_add_exposes_field_error_and_preserves_position(self):
        response = self.client.post(reverse('add_box'), {
            'title': '   ', 'content': '<p>New draft</p>', 'position': 'right'})
        self.assertEqual(UserBox.objects.filter(user=self.owner).count(), 1)
        self.assertContains(response, 'id="id_title_error"')
        self.assertContains(response, 'value="right" selected')

    def test_full_destination_retains_edit_draft(self):
        for index in range(3):
            UserBox.objects.create(user=self.owner, title=f'Right {index}',
                                   content='', position='right', order=index)
        response = self.client.post(reverse('edit_box', args=[self.box.pk]), {
            'title': 'Draft title', 'content': '<p>Draft content</p>', 'position': 'right'})
        self.box.refresh_from_db()
        self.assertEqual(self.box.title, 'Saved title')
        self.assertEqual(self.box.position, 'left')
        self.assertEqual(response.status_code, 400)
        self.assertIn('position', response.context['form'].errors)
        self.assertEqual(response.context['form']['title'].value(), 'Draft title')

    def test_correction_saves_and_move_appends_to_destination(self):
        for index in range(2):
            UserBox.objects.create(user=self.owner, title=f'Right {index}',
                                   content='', position='right', order=index)
        response = self.client.post(reverse('edit_box', args=[self.box.pk]), {
            'title': 'Corrected', 'content': '<p>Corrected content</p>', 'position': 'right'})
        self.assertEqual(response.status_code, 302)
        self.box.refresh_from_db()
        self.assertEqual(self.box.title, 'Corrected')
        self.assertEqual(self.box.content, '<p>Corrected content</p>')
        self.assertEqual(self.box.position, 'right')
        self.assertEqual(self.box.order, 2)

    def test_other_user_cannot_read_or_update_box(self):
        stranger = get_user_model().objects.create_user(username='box-recovery-stranger')
        self.client.force_login(stranger)
        url = reverse('edit_box', args=[self.box.pk])
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.post(url, {'title': 'Overwrite', 'content': '',
                                              'position': 'right'}).status_code, 404)
        self.box.refresh_from_db()
        self.assertEqual(self.box.title, 'Saved title')

    def test_full_side_add_preserves_draft_without_creating_box(self):
        for index in range(3):
            UserBox.objects.create(user=self.owner, title=f'Right {index}',
                                   content='', position='right', order=index)
        response = self.client.post(reverse('add_box'), {
            'title': 'New draft', 'content': '<p>Keep new draft</p>', 'position': 'right'})
        self.assertEqual(UserBox.objects.filter(user=self.owner).count(), 4)
        self.assertEqual(response.status_code, 200)
        self.assertIn('position', response.context['form'].errors)
        self.assertEqual(response.context['form']['content'].value(), '<p>Keep new draft</p>')
        self.assertContains(response, 'id="id_position_error"')


class BoxRenderedLengthTests(SimpleTestCase):
    def test_rendered_entities_at_limit_are_accepted(self):
        from blog.forms import UserBoxForm
        for content in ('<p>' + 'LongContentWord ' * 74 + 'LongContentWord&nbsp;</p>',
                        '<p>' + '&amp;' * 1200 + '</p>',
                        '<p>' + '&lt;b&gt;' * 400 + '</p>'):
            with self.subTest(content=content[:40]):
                form = UserBoxForm(data={'title': 'Boundary', 'position': 'left', 'content': content})
                self.assertTrue(form.is_valid(), form.errors)

    def test_rendered_entities_over_limit_are_rejected(self):
        from blog.forms import UserBoxForm
        for content in ('<p>' + '&amp;' * 1201 + '</p>',
                        '<p>' + '&lt;b&gt;' * 401 + '</p>'):
            with self.subTest(content=content[:40]):
                form = UserBoxForm(data={'title': 'Too long', 'position': 'left', 'content': content})
                self.assertFalse(form.is_valid())
                self.assertIn('content', form.errors)
