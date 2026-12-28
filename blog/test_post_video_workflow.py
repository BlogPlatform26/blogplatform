from html.parser import HTMLParser

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from blog.models import Post


class VideoMarkup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.labels = []
        self.field = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.append(attrs['id'])
        if tag == 'label' and attrs.get('for') == 'id_video_url':
            self.labels.append(attrs)
        if tag == 'input' and attrs.get('name') == 'video_url':
            self.field = attrs


class PostVideoWorkflowTests(TestCase):
    def test_video_error_association_retry_and_removal_in_four_authoring_routes(self):
        owner = get_user_model().objects.create_user(username='video-author')
        self.client.force_login(owner)
        video = 'https://www.youtube.com/watch?v=abcdefghijk'
        for dashboard, editing in [(True, False), (True, True), (False, False), (False, True)]:
            with self.subTest(dashboard=dashboard, editing=editing):
                post = Post.objects.create(author=owner, title='Saved', content='<p>Saved</p>', status='draft', video_url=video) if editing else None
                if dashboard:
                    url = reverse('blog_settings') + '?tab=postovi&post_filter=' + (f'edit&post_id={post.pk}' if post else 'new')
                else:
                    url = reverse('edit_post', args=[post.pk]) if post else reverse('create_post')
                normal = self.client.get(url)
                markup = VideoMarkup(); markup.feed(normal.content.decode())
                self.assertEqual(len(markup.labels), 1)
                self.assertNotIn('id_video_url_error', markup.ids)
                data = {'title':'Video draft', 'content':'<p>Keep this body</p>', 'video_url':video}
                if dashboard and editing:
                    data.update(update_post_id=post.pk, save_as_draft='1')
                else:
                    data['save_draft'] = '1'
                before = list(Post.objects.values('id', 'title', 'content', 'video_url'))
                invalid = self.client.post(url, dict(data, title=' ', video_url='https://example.invalid/video'))
                self.assertEqual(invalid.status_code, 200)
                form = invalid.context['post_form' if dashboard else 'form']
                self.assertIn('title', form.errors)
                self.assertIn('video_url', form.errors)
                self.assertEqual(form['video_url'].value(), 'https://example.invalid/video')
                self.assertContains(invalid, str(form.errors['video_url'][0]))
                markup = VideoMarkup(); markup.feed(invalid.content.decode())
                self.assertEqual(len(markup.labels), 1)
                self.assertEqual(markup.ids.count('id_video_url_error'), 1)
                self.assertIn('id_video_url_error', markup.field.get('aria-describedby', '').split())
                self.assertEqual(before, list(Post.objects.values('id', 'title', 'content', 'video_url')))
                self.assertEqual(self.client.post(url, data).status_code, 302)
                saved = Post.objects.get(pk=post.pk) if post else Post.objects.latest('pk')
                self.assertEqual(saved.video_url, video)
                self.assertEqual(saved.youtube_embed_url, 'https://www.youtube.com/embed/abcdefghijk')
                edit_url = reverse('edit_post', args=[saved.pk])
                self.assertEqual(self.client.get(edit_url).context['form']['video_url'].value(), video)
                self.assertEqual(self.client.post(edit_url, dict(data, video_url='', save_draft='1')).status_code, 302)
                saved.refresh_from_db()
                self.assertEqual(saved.video_url, '')
                self.assertEqual(saved.youtube_embed_url, '')

    def test_published_video_on_blog_and_detail(self):
        owner = get_user_model().objects.create_user(username='video-reader-fixture')
        post = Post.objects.create(
            author=owner, title='Video', content='<p>Body</p>', status='published',
            video_url='https://youtu.be/abcdefghijk',
        )
        routes = [reverse('user_blog', args=[owner.username]), reverse('post_detail', args=[post.pk])]
        for url in routes:
            with self.subTest(url=url):
                response = self.client.get(url, follow=True)
                self.assertTemplateUsed(response, 'blog/components/post_video.html')
                self.assertContains(response, 'src="https://www.youtube.com/embed/abcdefghijk"', count=1)
                self.assertContains(response, 'href="https://www.youtube.com/watch?v=abcdefghijk"', count=1)
                self.assertContains(response, 'title="YouTube video"', count=1)
                self.assertContains(response, 'class="post-video"', count=1)
                self.assertContains(response, 'class="ratio ratio-16x9 post-video-player"', count=1)
                self.assertContains(response, 'class="post-video-link"', count=1)
                self.assertContains(response, 'referrerpolicy="strict-origin-when-cross-origin"')

        post.video_url = 'https://example.invalid/watch?v=abcdefghijk'
        post.save(update_fields=['video_url'])
        for url in routes:
            with self.subTest(url=url):
                response = self.client.get(url, follow=True)
                self.assertTemplateNotUsed(response, 'blog/components/post_video.html')
                self.assertNotContains(response, 'class="post-video-link"')
