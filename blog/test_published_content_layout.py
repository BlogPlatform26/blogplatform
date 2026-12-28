from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.html_sanitizer import sanitize_post_html
from blog.models import Post, UserBox


class PublishedContentLayoutTests(TestCase):
    def test_wide_editor_content_keeps_markup_in_posts_and_boxes(self):
        owner = User.objects.create_user(username="wide-editor-owner")
        content = sanitize_post_html(
            '<p><img src="/static/photo.png" alt="Example" width="1200" height="800"></p>'
            '<pre><code>sample_code</code></pre>'
            '<table style="width: 1080px"><tr><th colspan="2">Heading</th></tr>'
            '<tr><td>First</td><td>Last</td></tr></table>'
        )
        post = Post.objects.create(author=owner, title="Example", content=content, status="published")
        UserBox.objects.create(user=owner, position="left", title="Example", content=content)
        for theme in ("default", "simple_pattern", "soho", "magazin", "ponocna_elegancija", "stara_aleja"):
            owner.profile.template = theme
            owner.profile.save(update_fields=["template"])
            for name, arg in (("user_blog", owner.username), ("post_detail", post.pk)):
                with self.subTest(theme=theme, route=name):
                    response = self.client.get(reverse(name, args=[arg]), follow=True)
                    self.assertContains(response, '<th colspan="2">Heading</th>', count=2)
                    self.assertContains(response, '<pre><code>sample_code</code></pre>', count=2)
                    self.assertContains(response, 'width="1200" height="800"', count=2)
                    self.assertContains(response, "Tablica s vodoravnim pomicanjem", count=1)
                    self.assertContains(response, ".bp-table-scroll:focus-visible")
