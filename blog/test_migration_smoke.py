import io
import re
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

from django.contrib.auth.models import User
from django.core import mail
from django.core.files.base import ContentFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Comment, Follow, Like, Notification, PollOption, PollVote, Post, QuizAnswer, QuizOption


class MigrationSmokeTests(TestCase):
    @override_settings(TURNSTILE_ENABLED=False, EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
    def test_registration_activation_and_login(self):
        password = 'Example-Testing-only-29!'
        response = self.client.post(reverse('register'), {
            'username': 'fresh-blogger', 'email': 'fresh-blogger@example.test', 'blog_name': 'Novi blog',
            'password1': password, 'password2': password,
        })
        self.assertRedirects(response, reverse('activation_sent'), fetch_redirect_response=False)
        user = User.objects.get(username='fresh-blogger')
        self.assertFalse(user.is_active)
        self.assertEqual(len(mail.outbox), 1)
        activation = re.search(r'https?://\S+/activate/\S+', mail.outbox[0].body).group()
        self.client.get(urlsplit(activation).path)
        user.refresh_from_db()
        self.assertTrue(user.is_active)
        response = self.client.post(reverse('login'), {'username': user.email, 'password': password})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(int(self.client.session['_auth_user_id']), user.pk)

    def test_reader_interactions_and_notification_ownership(self):
        author = User.objects.create_user(username='publisher')
        reader = User.objects.create_user(username='audience')
        post = Post.objects.create(author=author, status='published', title='Članak', content='Sadržaj')
        quiz = Post.objects.create(author=author, status='published', post_type='quiz', title='Kviz')
        poll = Post.objects.create(author=author, status='published', post_type='poll', title='Anketa')
        answer = QuizOption.objects.create(post=quiz, text='Točno', is_correct=True)
        option = PollOption.objects.create(post=poll, text='Da')

        self.client.force_login(reader)
        interactions = (
            ('follow_toggle', [author.username], {}),
            ('create_comment', [post.pk], {'content': 'Probni komentar'}),
            ('like_post', [post.pk], {}),
            ('quiz_answer', [quiz.pk], {'option': answer.pk}),
            ('poll_vote', [poll.pk], {'option': option.pk}),
        )
        for route, args, data in interactions:
            self.assertEqual(self.client.post(reverse(route, args=args), data).status_code, 302)

        self.assertTrue(Follow.objects.filter(follower=reader, following=author).exists())
        self.assertTrue(Comment.objects.filter(post=post, author=reader, content='Probni komentar').exists())
        self.assertTrue(Like.objects.filter(post=post, user=reader).exists())
        self.assertTrue(QuizAnswer.objects.filter(post=quiz, user=reader, selected_option=answer).exists())
        self.assertTrue(PollVote.objects.filter(post=poll, user=reader, option=option).exists())
        self.assertEqual(Notification.objects.filter(recipient=author, sender=reader).count(), 3)
        self.assertEqual(self.client.get(reverse('notifications')).context['unread_notifications_count'], 0)
        self.client.force_login(author)
        self.assertEqual(self.client.get(reverse('notifications')).context['unread_notifications_count'], 3)

    def test_premium_media_and_admin(self):
        admin = User.objects.create_superuser(username='site-admin', email='admin@example.test')
        self.client.force_login(admin)
        self.assertEqual(self.client.get(reverse('admin:index')).status_code, 200)
        buffer = io.BytesIO()
        Image.new('RGB', (12, 12), 'white').save(buffer, format='PNG')
        png = buffer.getvalue()
        with TemporaryDirectory() as media, override_settings(MEDIA_ROOT=media):
            profile = admin.profile
            profile.is_premium = True
            profile.avatar.save('test-avatar.png', ContentFile(png))
            post = Post(author=admin, status='published', title='Slikovni post', content='Slika objave')
            post.image.save('test-post.png', ContentFile(png), save=False)
            post.save()
            detail = self.client.get(reverse('post_detail', args=[post.pk]), follow=True)
            self.assertContains(detail, 'Slika objave')
            self.assertTrue(profile.has_active_premium)
            self.assertTrue(profile.avatar.storage.exists(profile.avatar.name))
            self.assertTrue(post.image.storage.exists(post.image.name))
