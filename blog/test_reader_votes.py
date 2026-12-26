from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import Comment, Follow, Like, PollOption, PollVote, Post, QuizAnswer, QuizOption


class ReaderInteractionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user(username="vote-owner")
        cls.reader = User.objects.create_user(username="vote-reader")
        cls.post = Post.objects.create(author=cls.owner, title="Example", status="published")
        cls.detail = reverse("post_detail_slug", args=[cls.post.pk, "example"])
        cls.blog = reverse("user_blog", args=[cls.owner.username])

    def test_restrict_then_block_and_restore(self):
        Follow.objects.create(follower=self.reader, following=self.owner)
        Like.objects.create(user=self.reader, post=self.post)
        self.client.force_login(self.owner)
        self.client.post(reverse("restrict_user", args=[self.reader.username]))
        self.assertFalse(Follow.objects.exists())
        self.assertFalse(Like.objects.exists())
        self.client.force_login(self.reader)
        for url in (self.blog, self.detail):
            self.assertContains(self.client.get(url), "Example")
        self.client.post(self.detail, {"content": "Restricted"})
        self.assertFalse(Comment.objects.exists())
        self.client.force_login(self.owner)
        self.client.post(reverse("block_user", args=[self.reader.username]))
        self.assertRedirects(self.client.get(reverse("user_blog", args=[self.reader.username])),
                             reverse("home"), fetch_redirect_response=False)
        self.client.force_login(self.reader)
        for url in (self.blog, self.detail, reverse("post_detail", args=[self.post.pk])):
            self.assertRedirects(self.client.get(url), reverse("home"), fetch_redirect_response=False)
        self.client.post(self.detail, {"content": "Blocked"})
        self.assertFalse(Comment.objects.exists())
        self.client.force_login(self.owner)
        self.client.post(reverse("blog_settings"), {"unblock_user_id": self.reader.pk})
        self.client.force_login(self.reader)
        self.assertContains(self.client.get(self.detail), "Example")

    def test_vote_surfaces_for_guest_owner_and_reader(self):
        for kind, option in (("quiz", QuizOption), ("poll", PollOption)):
            post = Post.objects.create(author=self.owner, title=kind, post_type=kind, status="published")
            choice = option.objects.create(post=post, text="Selected")
            if kind == "quiz":
                choice.is_correct = True
                choice.save(update_fields=["is_correct"])
                QuizAnswer.objects.create(post=post, selected_option=choice, user=self.reader)
                result = 'class="quiz-correct fw-bold"'
            else:
                PollVote.objects.create(post=post, option=choice, user=self.reader)
                result = 'class="small mb-2">Ukupno glasova: 1'
            for path in (self.blog, reverse("post_detail_slug", args=[post.pk, kind])):
                with self.subTest(kind=kind, path=path):
                    self.client.logout()
                    self.assertContains(self.client.get(path), 'class="mt-3 small vote-login"')
                    self.client.force_login(self.owner)
                    self.assertContains(self.client.get(path), 'class="mt-3 vote-form"')
                    self.client.force_login(self.reader)
                    response = self.client.get(path)
                    self.assertContains(response, 'class="mt-3 vote-results"')
                    self.assertContains(response, result)
                    self.assertNotContains(response, 'class="mt-3 vote-form"')

    def test_vote_readback_and_repeat_submission(self):
        for kind, option, answer, field, route in [
            ("poll", PollOption, PollVote, "option", "poll_vote"),
            ("quiz", QuizOption, QuizAnswer, "selected_option", "quiz_answer"),
        ]:
            post = Post.objects.create(author=self.owner, title=kind, post_type=kind, status="published")
            first = option.objects.create(post=post, text="W" * 80)
            second = option.objects.create(post=post, text="Second")
            url = reverse(route, args=[post.pk])
            detail = reverse("post_detail_slug", args=[post.pk, kind])
            self.client.logout()
            self.assertNotContains(self.client.get(detail), 'name="option"')
            self.client.force_login(self.reader)
            self.assertContains(self.client.get(detail), 'required name="option"', count=2)
            self.client.post(url, {"option": first.pk})
            self.client.post(url, {"option": second.pk})
            self.assertEqual(getattr(answer.objects.get(post=post, user=self.reader), field), first)
            for path in (detail, self.blog):
                self.assertContains(self.client.get(path), 'aria-valuenow="100"' if kind == "poll" else "(tvoj izbor)")
            self.client.force_login(self.owner)
            self.assertContains(self.client.get(detail), 'name="option"', count=2)
