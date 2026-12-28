from datetime import date, timedelta

from django.contrib.auth.models import User
from django.db import connection
from django.test import TestCase
from django.test.utils import CaptureQueriesContext
from django.utils import timezone

from .analytics import build_live_analytics_context
from .context_processors import compute_user_score, get_top_bloggers
from .models import BlogVisitor, Comment, Like, Post, SpecialDayEvent, SpecialDayMessage
from .services import get_special_day_cards
from .view_handlers.settings_views import _build_statistics_context


class QueryEfficiencyTests(TestCase):
    def test_visit_summary_uses_one_query_and_preserves_counts(self):
        owner = User.objects.create_user(username='owner')
        visit = BlogVisitor.objects.create(
            blog_owner=owner, visitor_token='mobile', device_type='Mobitel',
            page_label='post', hit_count=2, city='Split', country='Hrvatska',
            latitude='43.5', longitude='16.4',
        )
        recent = BlogVisitor.objects.create(blog_owner=owner, visitor_token='desktop', device_type='Računalo')
        BlogVisitor.objects.filter(pk=recent.pk).update(last_seen=timezone.now() - timedelta(minutes=8))
        BlogVisitor.objects.create(blog_owner=owner, visitor_token='bot', device_type='Bot')
        another_owner = User.objects.create_user(username='another')
        BlogVisitor.objects.create(blog_owner=another_owner, visitor_token='unrelated', device_type='Tablet')

        with self.assertNumQueries(1):
            summary = build_live_analytics_context(owner)

        self.assertEqual(summary['active_now'], 1)
        self.assertEqual(summary['active_recent'], 2)
        self.assertEqual(summary['month_unique'], 2)
        self.assertEqual(summary['repeat_visitors'], 1)
        self.assertEqual(summary['device_breakdown'], [{'label': 'Mobitel', 'count': 1}])
        self.assertEqual(summary['map_points'][0]['label'], 'Split, Hrvatska')
        self.assertEqual(summary['latest_seen'], visit.last_seen)

    def test_special_days_skip_sql_for_unrelated_messages(self):
        other_event = SpecialDayEvent.objects.create(name='Other day', month=7, day=5)
        SpecialDayMessage.objects.create(event=other_event, body='Other message')
        with CaptureQueriesContext(connection) as queries:
            cards = get_special_day_cards(date(2026, 12, 24))
        self.assertIsNone(cards['top'])
        self.assertFalse(any('blog_specialdaymessage' in query['sql'] for query in queries))

        event = SpecialDayEvent.objects.create(name='Today', month=12, day=24)
        message = SpecialDayMessage.objects.create(event=event, body='Today’s message')
        self.assertEqual(get_special_day_cards(date(2026, 12, 24))['top']['message'], message)
        self.assertEqual(get_special_day_cards(date(2026, 12, 24))['top']['message'], message)

    def test_ranking_does_not_multiply_views_by_likes_and_comments(self):
        owner = User.objects.create_user(username='blogger')
        post = Post.objects.create(author=owner, status='published', title='One', views=120)
        Post.objects.create(author=owner, status='published', title='Two', views=120)
        for username in ('reader-one', 'reader-two'):
            reader = User.objects.create_user(username=username)
            Like.objects.create(post=post, user=reader)
            Comment.objects.create(post=post, author=reader, content='Comment')
        Post.objects.create(author=owner, status='draft', title='Hidden', views=500)

        row, = get_top_bloggers()
        self.assertEqual(row['user'].pk, owner.pk)
        self.assertEqual(row['posts_count'], 2)
        self.assertEqual(row['score'], compute_user_score(240, 2, 2))

        with self.assertNumQueries(5):
            stats = _build_statistics_context(owner)
        self.assertEqual(stats['total_views'], 740)
        self.assertEqual(stats['total_likes'], 2)
        self.assertEqual(stats['total_comments'], 2)
        self.assertEqual(stats['posts_30'], 3)
