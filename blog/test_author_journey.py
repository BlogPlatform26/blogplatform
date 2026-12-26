from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import AuthorQuestion


class AuthorJourneyTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(username='author-journey')
        cls.reader = User.objects.create_user(username='author-reader')
        profile = cls.author.profile
        profile.author_bio = 'Existing synthetic biography'
        profile.allow_author_questions = True
        profile.save()

    def test_reader_question_validation_and_persistence(self):
        self.client.force_login(self.reader)
        url = reverse('submit_author_question', args=[self.author.username])
        self.assertEqual(self.client.get(url).status_code, 405)
        for value in ('', '  ', 'ab', 'x' * 1201):
            with self.subTest(value_length=len(value)):
                response = self.client.post(url, {'question': value})
                self.assertEqual(response.status_code, 400)
                self.assertEqual(response.context['question_form']['question'].value(), value)
                self.assertContains(response, 'aria-describedby="id_question_error"', status_code=400)
                self.assertContains(response, 'aria-invalid="true"', status_code=400)
                self.assertContains(response, 'id="id_question_error"', count=1, status_code=400)
                self.assertFalse(AuthorQuestion.objects.exists())
        self.client.post(url, {'question': '  Synthetic question?  '})
        item = AuthorQuestion.objects.get()
        self.assertEqual(item.question, 'Synthetic question?')
        self.assertEqual(item.author, self.author)
        self.assertEqual(item.sender, self.reader)
        self.assertFalse(item.is_public)

    def test_long_question_retry_is_escaped_and_scoped_to_the_invalid_response(self):
        self.client.force_login(self.reader)
        url = reverse('submit_author_question', args=[self.author.username])
        detail = reverse('author_detail', args=[self.author.username])
        draft = 'QA private draft </textarea><script>bad()</script>' + 'x' * 1200
        response = self.client.post(url, {'question': draft})
        self.assertEqual(response.context['author_page_url'], detail)
        self.assertContains(response, 'autofocus', status_code=400)
        self.assertContains(response, 'QA private draft &lt;/textarea&gt;&lt;script&gt;', status_code=400)
        self.assertNotContains(response, draft, status_code=400)
        self.assertContains(response, '1200 znakova', status_code=400)
        self.assertFalse(AuthorQuestion.objects.exists())
        fresh = self.client.get(detail)
        self.assertNotContains(fresh, 'QA private draft')
        self.assertNotContains(fresh, 'id_question_error')
        self.assertNotIn('autofocus', fresh.context['question_form'].fields['question'].widget.attrs)
        corrected = self.client.post(url, {'question': 'x' * 1200})
        self.assertRedirects(corrected, detail)
        self.assertEqual(AuthorQuestion.objects.get().question, 'x' * 1200)

    def test_owner_and_disabled_questions_do_not_save(self):
        url = reverse('submit_author_question', args=[self.author.username])
        self.client.force_login(self.author)
        self.client.post(url, {'question': 'Self question?'})
        self.client.force_login(self.reader)
        profile = self.author.profile
        profile.allow_author_questions = False
        profile.save()
        self.client.post(url, {'question': 'Disabled question?'})
        self.assertFalse(AuthorQuestion.objects.exists())

    def test_onboarding_save_skip_and_invalid_date(self):
        self.client.force_login(self.author)
        url = reverse('author_onboarding')
        self.client.post(url, {'skip_author_onboarding': '1', 'author_bio': 'Discard me'})
        self.author.profile.refresh_from_db()
        self.assertEqual(self.author.profile.author_bio, 'Existing synthetic biography')
        response = self.client.post(url, {'author_bio': 'Invalid save', 'author_birth_date': 'not-a-date'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['author_form'].errors)
        self.assertContains(response, 'id_author_birth_date_error')
        self.assertContains(response, 'Invalid save')
        self.author.profile.refresh_from_db()
        self.assertEqual(self.author.profile.author_bio, 'Existing synthetic biography')
        self.client.post(url, {'author_bio': 'Saved synthetic biography'})
        self.author.profile.refresh_from_db()
        self.assertEqual(self.author.profile.author_bio, 'Saved synthetic biography')

    def test_author_card_uses_readable_titles_without_changing_the_blog_palette(self):
        from blog.services import get_blog_preferences, set_blog_preferences

        self.author.profile.template = 'simple_image'
        self.author.profile.save(update_fields=['template'])
        url = reverse('author_detail', args=[self.author.username])
        for title, section, expected_title, expected_section in (
            ('#ffffff', '#f7f7f7', '#3f3128', '#3f3128'),
            ('#264563', '#703438', '#264563', '#703438'),
            ('#6e6e6e', '#6f6f6f', '#6e6e6e', '#3f3128'),
        ):
            with self.subTest(title=title, section=section):
                set_blog_preferences(self.author, {'design_customizations': {
                    'simple_image': {'blog_title_color': title, 'box_title_color': section},
                }})
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                css = response.content.decode(response.charset)
                for selector, color in (('.author-page-title', expected_title),
                                        ('.author-page-section-title', expected_section)):
                    rule = css.partition(selector + ' {')[2].partition('}')[0]
                    self.assertIn(f'color: {color};', rule)
                saved = get_blog_preferences(self.author)['active_design_customization']
                self.assertEqual((saved['blog_title_color'], saved['box_title_color']), (title, section))

    def test_reader_question_uses_its_own_surface_and_four_rows(self):
        self.client.force_login(self.reader)
        for theme, bg, ink in (
            ('simple_image', '#fff', '#1f2937'),
            ('litica_noci', '#fff', '#1f2937'),
            ('dark_right', '#1a1a1a', '#fff'),
        ):
            with self.subTest(theme=theme):
                self.author.profile.template = theme
                self.author.profile.save(update_fields=['template'])
                response = self.client.get(reverse('author_detail', args=[self.author.username]))
                self.assertContains(response, 'aria-label="Pitanje autoru"')
                self.assertContains(response, 'rows="4"')
                html = response.content.decode(response.charset)
                rule = html.partition('.author-page-card textarea.form-control[name="question"] {')[2].partition('}')[0]
                self.assertIn('height: auto;', rule)
                self.assertIn(f'background: {bg} !important;', rule)
                self.assertIn(f'color: {ink} !important;', rule)

    def test_guest_cannot_submit(self):
        for name, args in [('author_onboarding', []), ('submit_author_question', [self.author.username])]:
            response = self.client.post(reverse(name, args=args), {'question': 'Guest question?'})
            self.assertEqual(response.status_code, 302)
            self.assertIn('/login/', response.url)
        self.assertFalse(AuthorQuestion.objects.exists())

class AuthorAnswerJourneyTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username='answer-author')
        self.sender = User.objects.create_user(username='answer-sender')
        self.other = User.objects.create_user(username='answer-other')
        profile = self.author.profile
        profile.author_bio = 'Synthetic biography'
        profile.save()
        self.question = AuthorQuestion.objects.create(author=self.author, sender=self.sender, question='Unique private question')
        self.settings_url = reverse('blog_settings') + '?tab=autor'
        self.public_url = reverse('author_detail', args=[self.author.username])

    def save_answer(self, answer, public=False):
        data = {'save_author_question': '1', 'author_question_id': self.question.pk, 'answer': answer}
        if public:
            data['is_public'] = '1'
        return self.client.post(self.settings_url, data)

    def test_private_public_and_cleared_answer_visibility(self):
        self.client.force_login(self.author)
        self.assertEqual(self.save_answer('  Private answer  ').status_code, 302)
        self.question.refresh_from_db()
        self.assertEqual(self.question.answer, 'Private answer')
        self.assertFalse(self.question.is_public)
        self.assertIsNotNone(self.question.answered_at)
        for viewer, visible in ((self.sender, True), (self.other, False)):
            self.client.force_login(viewer)
            response = self.client.get(self.public_url)
            self.assertEqual(b'Unique private question' in response.content, visible)
        self.client.logout()
        self.assertNotContains(self.client.get(self.public_url), 'Private answer')
        self.client.force_login(self.author)
        self.save_answer('Public answer', public=True)
        self.client.logout()
        self.assertContains(self.client.get(self.public_url), 'Public answer')
        self.client.force_login(self.author)
        self.save_answer('  ', public=True)
        self.question.refresh_from_db()
        self.assertEqual(self.question.answer, '')
        self.assertFalse(self.question.is_public)
        self.assertIsNone(self.question.answered_at)
        self.client.logout()
        self.assertNotContains(self.client.get(self.public_url), 'Unique private question')

    def test_other_user_cannot_modify_or_delete_question(self):
        self.client.force_login(self.other)
        self.save_answer('Unauthorized answer', public=True)
        self.client.post(self.settings_url, {'delete_author_question': '1', 'author_question_id': self.question.pk})
        self.question.refresh_from_db()
        self.assertEqual(self.question.answer, '')
        self.assertFalse(self.question.is_public)
