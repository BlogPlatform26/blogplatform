from datetime import timedelta
from html.parser import HTMLParser
from unittest.mock import patch
from urllib.parse import parse_qs, urljoin, urlsplit

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from blog.models import Category, Follow, HomeFeaturedPost, Post, Tag


class DiscoveryLinks(HTMLParser):
    def __init__(self, response):
        super().__init__()
        self.links = []
        self.feed(response.content.decode())

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.append(dict(attrs))

    def href(self, css_class, current=False):
        return next(a['href'] for a in self.links if css_class in a.get('class', '').split()
                    and (not current or a.get('aria-current') == 'page'))


@patch('blog.view_handlers.blog_views.publish_due_home_featured_posts')
class DiscoveryNavigationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user(username='navigation-owner')
        cls.reader = User.objects.create_user(username='navigation-reader')
        Follow.objects.create(follower=cls.reader, following=cls.owner)
        cls.category = Category.objects.create(name='Navigation', slug='navigation')
        cls.tag = Tag.objects.create(name='travel+art')
        cls.extra = Tag.objects.create(name='unfeatured')
        now = timezone.now()
        for i in range(7):
            post = Post.objects.create(
                author=cls.owner, category=cls.category, title=f'Navigation {i}',
                content='Test', status='published', publish_at=now - timedelta(days=i+1),
            )
            post.tags.add(cls.tag)
            HomeFeaturedPost.objects.create(
                post=post, source='admin', featured_at=now - timedelta(minutes=i+1),
            )
        cls.other = Post.objects.create(
            author=cls.reader, title='Only in all', content='Test',
            status='published', publish_at=now - timedelta(days=8),
        )
        cls.other.tags.add(cls.extra)

    def follow_link(self, response, css_class, **params):
        href = DiscoveryLinks(response).href(css_class)
        self.assertEqual(parse_qs(urlsplit(href).query), {k: [v] for k, v in params.items()})
        result = self.client.get(urljoin(response.wsgi_request.path, href))
        self.assertEqual(result.status_code, 200)
        return result

    def test_guest_featured_category_keeps_tag_and_resets_page(self, _publish):
        page = self.client.get(reverse('home'), {'tag': self.tag.name, 'page': 2})
        self.assertEqual(page.context['posts'].number, 2)
        filtered = self.follow_link(page, 'home-post-meta-category', filter='featured',
                                    category=self.category.slug, tag=self.tag.name)
        self.assertEqual(filtered.context['posts'].number, 1)
        self.assertEqual(filtered.context['posts'].paginator.count, 7)
        self.assertEqual(filtered.context['active_category'], self.category.slug)
        self.assertNotContains(filtered, 'Samo oni koje pratim')

    def test_reader_keeps_both_filters_through_paging_and_clear(self, _publish):
        self.client.force_login(self.reader)
        for feed in ('following', 'all'):
            with self.subTest(feed=feed):
                params = dict(filter=feed, category=self.category.slug, tag=self.tag.name)
                start = self.client.get(reverse('home'), {'filter': feed, 'category': self.category.slug})
                tagged = self.follow_link(start, 'home-post-meta-tag', **params)
                self.assertEqual(tagged.context['posts'].paginator.count, 7)
                second = self.follow_link(tagged, 'btn-outline-secondary', **params, page='2')
                self.assertEqual(len(second.context['posts']), 2)
                current = DiscoveryLinks(second).href('filter-link', current=True)
                self.assertEqual(parse_qs(urlsplit(current).query), {k: [v] for k, v in params.items()})
                self.follow_link(second, 'home-post-meta-category', **params)
                self.assertContains(second, 'aria-label="Makni sve filtre"')
                cleared = self.follow_link(second, 'filter-x', filter=feed)
                self.assertEqual(cleared.context['filter_type'], feed)
                self.assertEqual(cleared.context['posts'].paginator.count, 7 if feed == 'following' else 8)

    def test_owner_can_clear_empty_following_without_switching_feed(self, _publish):
        self.client.force_login(self.owner)
        page = self.client.get(reverse('home'), {'filter': 'following', 'tag': self.tag.name})
        cleared = self.follow_link(page, 'filter-x', filter='following')
        self.assertFalse(cleared.context['posts'])
        self.assertEqual(cleared.context['filter_type'], 'following')

    def test_tag_result_reaches_nonfeatured_post(self, _publish):
        results = self.client.get(reverse('search'), {'scope': 'tags', 'q': self.extra.name})
        page = self.follow_link(results, 'search-tag', filter='all', tag=self.extra.name)
        self.assertEqual(list(page.context['posts']), [self.other])
