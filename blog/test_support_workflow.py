from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from blog.models import BugReport


@override_settings(
    EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
    BUG_REPORT_EMAIL='support@example.test',
    DEFAULT_FROM_EMAIL='noreply@example.test',
)
class SupportWorkflowTests(TestCase):
    def post_report(self, **changes):
        data = {'title': 'Synthetic support', 'description': 'Synthetic message',
                'request_type': 'kvar', 'email': 'reader@example.test'}
        data.update(changes)
        return self.client.post(reverse('submit_bug_report'), data,
                                HTTP_REFERER='http://testserver/')

    def test_guest_types_save_and_prepare_email(self):
        for value, stored, label in [('kvar', 'bug', 'KVAR'),
                                     ('pitanje', 'question', 'PITANJE'),
                                     ('prijedlog', 'idea', 'PRIJEDLOG')]:
            with self.subTest(value=value):
                response = self.post_report(request_type=value)
                self.assertRedirects(response, 'http://testserver/', fetch_redirect_response=False)
                report = BugReport.objects.latest('pk')
                self.assertEqual(report.request_type, stored)
                self.assertEqual(report.title, f'[{label}] Synthetic support')
                self.assertIsNone(report.user_id)
                self.assertEqual(report.email, 'reader@example.test')
                self.assertEqual(report.page_url, 'http://testserver/')
                self.assertIn('Synthetic message', report.description)
                message = mail.outbox[-1]
                self.assertEqual(message.to, ['support@example.test'])
                self.assertEqual(message.reply_to, ['reader@example.test'])
                self.assertEqual(message.subject, report.title)
                self.assertEqual(message.body, report.description)
                self.assertTrue(list(get_messages(response.wsgi_request)))
        self.assertEqual(BugReport.objects.count(), 3)
        self.assertEqual(len(mail.outbox), 3)

    def test_invalid_fields_do_not_save_or_send(self):
        for changes in [{'title': ''}, {'description': ''}, {'email': 'invalid'},
                        {'request_type': 'unknown'}]:
            with self.subTest(changes=changes):
                response = self.post_report(**changes)
                self.assertEqual(response.status_code, 400)
                self.assertTemplateUsed(response, 'blog/support_retry.html')
                self.assertTrue(response.context['form'].errors)
                self.assertEqual(response.context['form']['description'].value(), changes.get('description', 'Synthetic message'))
        self.assertEqual(BugReport.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    def test_invalid_type_requires_explicit_choice_and_keeps_other_errors(self):
        bad_type = 'unknown-' + 'x' * 100
        response = self.post_report(request_type=bad_type, email='invalid')
        self.assertContains(response, 'required aria-invalid="true" aria-describedby="id_request_type_error"', status_code=400)
        self.assertContains(response, '<option value="" selected disabled>Odaberi vrstu</option>', html=True, status_code=400)
        self.assertContains(response, 'id="id_request_type_error"', count=1, status_code=400)
        self.assertContains(response, 'Odaberi jednu od ponuđenih vrsta poruke.', status_code=400)
        self.assertNotContains(response, bad_type, status_code=400)
        self.assertContains(response, 'aria-describedby="id_email_error"', status_code=400)
        self.assertContains(response, 'Synthetic message', status_code=400)

        corrected = self.post_report(request_type='prijedlog', email='invalid')
        self.assertContains(corrected, '<option value="prijedlog" selected>Prijedlog</option>', html=True, status_code=400)
        self.assertNotContains(corrected, 'id_request_type_error', status_code=400)
        self.assertNotContains(corrected, 'Odaberi vrstu', status_code=400)
        self.assertContains(corrected, 'aria-describedby="id_email_error"', status_code=400)
        self.assertEqual(BugReport.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    def test_missing_optional_type_keeps_default_on_email_retry(self):
        response = self.client.post(reverse('submit_bug_report'), {
            'title': 'Synthetic title', 'description': 'Synthetic message', 'email': 'invalid',
        })
        self.assertContains(response, 'aria-describedby="id_email_error"', status_code=400)
        self.assertNotContains(response, 'id_request_type_error', status_code=400)
        self.assertNotContains(response, 'Odaberi vrstu', status_code=400)
        self.assertEqual(response.context['form'].cleaned_data['request_type'], 'kvar')

    def test_authenticated_report_records_owner_and_optional_email(self):
        user = get_user_model().objects.create_user(username='support-test')
        self.client.force_login(user)
        self.post_report(email='')
        report = BugReport.objects.get()
        self.assertEqual(report.user, user)
        self.assertEqual(report.email, '')
        self.assertIn('Korisnik: support-test', report.description)
        self.assertEqual(mail.outbox[0].reply_to, [])

    def test_mail_failure_retains_report_and_warns(self):
        with patch('blog.view_handlers.interaction_views.EmailMessage.send',
                   side_effect=RuntimeError('synthetic failure')):
            response = self.post_report()
        self.assertEqual(BugReport.objects.count(), 1)
        self.assertIn('Poruka je spremljena, ali mail nije poslan',
                      str(list(get_messages(response.wsgi_request))[0]))
        self.assertEqual(len(mail.outbox), 0)

    def test_get_cannot_create_report(self):
        self.assertEqual(self.client.get(reverse('submit_bug_report')).status_code, 405)
        self.assertEqual(BugReport.objects.count(), 0)

    def test_whitespace_error_preserves_message_and_can_be_corrected(self):
        response = self.post_report(title='   ', request_type='pitanje')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.context['form']['description'].value(), 'Synthetic message')
        self.assertEqual(response.context['form']['request_type'].value(), 'pitanje')
        self.assertEqual(BugReport.objects.count(), 0)
        response = self.post_report(title='Corrected', request_type='pitanje', return_to='http://testserver/')
        self.assertRedirects(response, 'http://testserver/', fetch_redirect_response=False)
        self.assertEqual(BugReport.objects.get().title, '[PITANJE] Corrected')
