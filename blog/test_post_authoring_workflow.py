from html.parser import HTMLParser

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from blog.models import Category, Post


class PostAuthoringWorkflowTests(TestCase):
    def setUp(self):
        self.owner = get_user_model().objects.create_user(username="u07-author")
        self.other = get_user_model().objects.create_user(username="u07-other")
        self.category = Category.objects.create(name="QA category", slug="u07-category", group="znanje")
        self.client.force_login(self.owner)
        self.dashboard = reverse("blog_settings") + "?tab=postovi&post_filter=new"

    def data(self, **updates):
        payload = {"title": "QA draft", "content": "<p>Draft content</p>",
                   "category": str(self.category.pk), "allow_comments": "on"}
        payload.update(updates)
        return payload

    def test_category_required_for_dashboard_publication_but_optional_for_drafts(self):
        missing = self.data(category="", publish_post="1")
        response = self.client.post(self.dashboard, missing)
        self.assertIn("category", response.context["post_form"].errors)
        self.assertContains(response, 'aria-describedby="id_category_error"')
        self.assertContains(response, 'id="id_category_error"', count=1)
        self.assertFalse(Post.objects.exists())

        draft = self.client.post(self.dashboard, self.data(category="", save_draft="1"))
        self.assertEqual(draft.status_code, 302)
        post = Post.objects.get(author=self.owner)
        self.assertIsNone(post.category_id)
        edit = reverse("blog_settings") + f"?tab=postovi&post_filter=edit&post_id={post.pk}"
        for category in (None, "", "999999"):
            with self.subTest(category=category):
                data = self.data(update_post_id=post.pk, title="Revision", save_as_draft="0")
                if category is None:
                    del data["category"]
                else:
                    data["category"] = category
                invalid = self.client.post(edit, data)
                self.assertIn("category", invalid.context["post_form"].errors)
                self.assertContains(invalid, 'aria-describedby="id_category_error"')
                self.assertContains(invalid, 'id="id_category_error"', count=1)
                post.refresh_from_db()
                self.assertEqual((post.status, post.title, post.category_id), ("draft", "QA draft", None))

        long_category = Category.objects.create(name="B" * 100, slug="long-choice", group="znanje")
        corrected = self.data(update_post_id=post.pk, category=str(long_category.pk), save_as_draft="1")
        self.assertEqual(self.client.post(edit, corrected).status_code, 302)
        post.refresh_from_db()
        self.assertEqual((post.status, post.category_id), ("draft", long_category.pk))
        self.assertContains(self.client.get(edit), long_category.name)
        self.assertEqual(Post.objects.count(), 1)

    def test_local_revision_acknowledged_only_on_success(self):
        revision = "ab" * 16
        data = self.data(category="", publish_post="1", local_draft_revision=revision)
        invalid = self.client.post(self.dashboard, data)
        self.assertNotIn("saved_post_revision", self.client.session)
        self.assertContains(invalid, f'id="newPostRevision" value="{revision}"')
        self.assertFalse(Post.objects.exists())

        actions = ({"save_draft": "1"}, {"save_draft": "1", "next_url": "/"}, {"publish_post": "1"})
        for index, action in enumerate(actions):
            with self.subTest(action=action):
                revision = str(index) * 32
                response = self.client.post(self.dashboard, self.data(local_draft_revision=revision, **action))
                self.assertEqual(response.status_code, 302)
                self.assertEqual(self.client.session["saved_post_revision"], revision)
                # Reopen directly, as if the browser never received the redirect.
                reopened = self.client.get(self.dashboard)
                self.assertContains(reopened, f'const saved = "{revision}"')
                self.assertContains(reopened, f'const key = "blogplatform_new_post_draft_{self.owner.pk}"')
                if "next_url" in action:
                    self.assertEqual(response.url, "/")

    def test_invalid_revision_does_not_prevent_save_or_create_receipt(self):
        data = self.data(save_draft="1", local_draft_revision="unexpected value")
        response = self.client.post(self.dashboard, data)
        self.assertEqual(response.status_code, 302)
        self.assertNotIn("saved_post_revision", self.client.session)
        self.assertEqual(Post.objects.filter(author=self.owner, status="draft").count(), 1)

    def test_empty_autosave_does_not_create_post(self):
        response = self.client.post(reverse("autosave_post_draft"), {"content": "<p>&nbsp;</p>"})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["saved"])
        self.assertFalse(Post.objects.exists())

    def test_autosave_update_and_explicit_save_keep_one_draft(self):
        first = self.client.post(reverse("autosave_post_draft"), self.data())
        self.assertEqual(first.status_code, 200)
        draft_id = first.json()["draft_id"]
        updated = self.client.post(reverse("autosave_post_draft"), self.data(
            autosave_draft_id=draft_id, content="<p>Second revision</p>", tags_input="qa_tag"))
        self.assertEqual(updated.json()["draft_id"], draft_id)
        saved = self.client.post(self.dashboard, self.data(
            autosave_draft_id=draft_id, save_draft="1", title="Final draft",
            content="<h3 style=\"text-align:center\">Saved heading</h3>", tags_input="qa_tag"))
        self.assertRedirects(saved, "/blog/settings/?tab=postovi&post_filter=draft", fetch_redirect_response=False)
        post = Post.objects.get(pk=draft_id)
        self.assertEqual(Post.objects.filter(author=self.owner).count(), 1)
        self.assertEqual(post.status, "draft")
        self.assertEqual(post.title, "Final draft")
        self.assertIn("text-align:center", post.content)
        self.assertEqual(list(post.tags.values_list("name", flat=True)), ["qa_tag"])
        readback = self.client.get(reverse("edit_post", args=[draft_id]))
        self.assertEqual(readback.context["form"]["title"].value(), "Final draft")
        self.assertEqual(readback.context["form"]["content"].value(), post.content)

    def test_publish_existing_autosave_keeps_id_and_saved_content(self):
        first = self.client.post(reverse("autosave_post_draft"), self.data())
        draft_id = first.json()["draft_id"]
        response = self.client.post(self.dashboard, self.data(
            autosave_draft_id=draft_id, publish_post="1", title="Published QA"))
        self.assertRedirects(response, "/blog/settings/?tab=postovi&post_filter=published", fetch_redirect_response=False)
        post = Post.objects.get(pk=draft_id)
        self.assertEqual(post.status, "published")
        self.assertEqual(post.title, "Published QA")
        self.assertEqual(Post.objects.filter(author=self.owner).count(), 1)

    def test_dashboard_new_error_preserves_bound_fields_without_saving(self):
        response = self.client.post(self.dashboard, self.data(title=" ", content="<p>Keep this draft</p>", save_draft="1"))
        self.assertEqual(response.status_code, 200)
        form = response.context["post_form"]
        self.assertTrue(form.is_bound)
        self.assertIn("title", form.errors)
        self.assertEqual(form["content"].value(), "<p>Keep this draft</p>")
        self.assertEqual(str(form["category"].value()), str(self.category.pk))
        self.assertFalse(Post.objects.filter(author=self.owner).exists())

    def test_direct_create_edit_validation_and_correction_readback(self):
        created = self.client.post(reverse("create_post"), self.data(save_draft="1"))
        self.assertEqual(created.status_code, 302)
        post = Post.objects.get(author=self.owner)
        url = reverse("edit_post", args=[post.pk])
        invalid = self.client.post(url, self.data(title=" ", content="<p>Unsaved revision</p>", save_draft="1"))
        self.assertEqual(invalid.status_code, 200)
        self.assertIn("title", invalid.context["form"].errors)
        self.assertEqual(invalid.context["form"]["content"].value(), "<p>Unsaved revision</p>")
        post.refresh_from_db()
        self.assertEqual(post.content, "<p>Draft content</p>")
        corrected = self.client.post(url, self.data(title="Corrected QA", content="<p>Saved revision</p>", save_draft="1"))
        self.assertEqual(corrected.status_code, 302)
        readback = self.client.get(url)
        self.assertEqual(readback.context["form"]["title"].value(), "Corrected QA")
        self.assertEqual(readback.context["form"]["content"].value(), "<p>Saved revision</p>")
        self.assertEqual(Post.objects.filter(author=self.owner).count(), 1)

    def test_status_filters_only_contain_current_owner_and_requested_status(self):
        for status in ("published", "draft", "scheduled", "deleted"):
            own = Post.objects.create(author=self.owner, title="Own " + status, content="Body", status=status)
            Post.objects.create(author=self.other, title="Other " + status, content="Body", status=status)
            response = self.client.get(reverse("blog_settings"), {"tab": "postovi", "post_filter": status})
            self.assertEqual(response.status_code, 200)
            self.assertEqual([post.pk for post in response.context["user_posts"]], [own.pk])

    def test_direct_edit_cannot_modify_another_authors_post(self):
        post = Post.objects.create(author=self.other, title="Other original", content="Other content", status="draft")
        response = self.client.post(reverse("edit_post", args=[post.pk]), self.data(save_draft="1"))
        self.assertEqual(response.status_code, 404)
        post.refresh_from_db()
        self.assertEqual(post.title, "Other original")
        self.assertEqual(post.content, "Other content")

    def test_dashboard_invalid_edit_preserves_revision_until_corrected(self):
        post = Post.objects.create(author=self.owner, title="Original", content="<p>Saved original</p>", status="draft", category=self.category)
        url = reverse("blog_settings") + f"?tab=postovi&post_filter=edit&post_id={post.pk}"
        invalid = self.client.post(url, self.data(update_post_id=post.pk, title=" ", content="<p>Unsaved revision</p>", category="", save_as_draft="1"))
        self.assertEqual(invalid.status_code, 200)
        form = invalid.context["post_form"]
        self.assertTrue(form.is_bound)
        self.assertIn("title", form.errors)
        self.assertContains(invalid, 'value=" "')
        self.assertEqual(form["content"].value(), "<p>Unsaved revision</p>")
        self.assertEqual(form["category"].value(), "")
        self.assertEqual(invalid.context["edit_post"].pk, post.pk)
        post.refresh_from_db()
        self.assertEqual(post.content, "<p>Saved original</p>")
        corrected = self.client.post(url, self.data(update_post_id=post.pk, title="Corrected", content="<p>Unsaved revision</p>", save_as_draft="1"))
        self.assertEqual(corrected.status_code, 302)
        readback = self.client.get(url)
        self.assertEqual(readback.context["post_form"]["content"].value(), "<p>Unsaved revision</p>")
        self.assertEqual(Post.objects.filter(author=self.owner).count(), 1)

    def test_invalid_new_form_retry_reuses_autosaved_draft(self):
        class HiddenFields(HTMLParser):
            def __init__(self):
                super().__init__()
                self.fields = {}
            def handle_starttag(self, tag, attrs):
                attrs = dict(attrs)
                if tag == "input" and attrs.get("type") == "hidden":
                    self.fields[attrs.get("name")] = attrs.get("value", "")

        draft_id = self.client.post(reverse("autosave_post_draft"), self.data()).json()["draft_id"]
        invalid = self.client.post(self.dashboard, self.data(autosave_draft_id=draft_id, title=" ", save_draft="1"))
        self.assertEqual(invalid.status_code, 200)
        fields = HiddenFields()
        fields.feed(invalid.content.decode())
        self.assertEqual(fields.fields["autosave_draft_id"], str(draft_id))
        corrected = self.client.post(self.dashboard, self.data(autosave_draft_id=fields.fields["autosave_draft_id"], title="Corrected draft", save_draft="1"))
        self.assertEqual(corrected.status_code, 302)
        self.assertEqual(Post.objects.filter(author=self.owner).count(), 1)
        self.assertEqual(Post.objects.get(pk=draft_id).title, "Corrected draft")

    def test_trash_forms_keep_row_actions_separate_from_bulk_selection(self):
        class TrashForms(HTMLParser):
            def __init__(self):
                super().__init__()
                self.stack = []
                self.rows = []
                self.bulk_fields = []

            def handle_starttag(self, tag, attrs):
                attrs = dict(attrs)
                if tag == "form":
                    self.stack.append(attrs.get("id"))
                if attrs.get("name") == "selected_posts":
                    self.rows.append((attrs["value"], attrs.get("form")))
                if "trashBulkForm" in self.stack and attrs.get("name"):
                    self.bulk_fields.append(attrs["name"])

            def handle_endtag(self, tag):
                if tag == "form":
                    self.stack.pop()

        posts = [Post.objects.create(author=self.owner, title=t, content="Body", status="deleted")
                 for t in ("Short", "X" * 160)]
        page = self.client.get(reverse("blog_settings"), {"tab": "postovi", "post_filter": "deleted"})
        forms = TrashForms()
        forms.feed(page.content.decode())
        self.assertCountEqual(forms.rows, [(str(post.pk), "trashBulkForm") for post in posts])
        self.assertCountEqual(forms.bulk_fields, ["csrfmiddlewaretoken", "bulk_restore", "bulk_permanent_delete"])
        self.assertContains(page, 'name="restore_post_id"', count=2)
        self.assertContains(page, 'name="permanent_delete_id"', count=2)

    def test_trash_restore_only_moves_selected_deleted_posts_of_current_author(self):
        def make(author, status):
            return Post.objects.create(author=author, status=status, title="Selected", content="Body")

        first, second = make(self.owner, "deleted"), make(self.owner, "deleted")
        other, live = make(self.other, "deleted"), make(self.owner, "published")
        url = reverse("blog_settings") + "?tab=postovi&post_filter=deleted"
        self.client.post(url, {"bulk_restore": "", "selected_posts": [first.pk, other.pk, live.pk]})
        for post, expected in ((first, "draft"), (second, "deleted"), (other, "deleted"), (live, "published")):
            post.refresh_from_db()
            self.assertEqual(post.status, expected)
        self.client.post(url, {"restore_post_id": second.pk})
        second.refresh_from_db()
        self.assertEqual(second.status, "draft")
