"""Version checks for post edits from multiple browser tabs."""
import hashlib
import json
import re

from django.db import IntegrityError, connection, transaction
from django.db.models import F

from .models import Post, PostCreation


def post_creation_key(data):
    # A local dashboard revision follows its draft across tabs. Standalone
    # forms and browsers without local storage carry a per-form key.
    for field in ("local_draft_revision", "creation_key", "editor_revision"):
        value = data.get(field) or ""
        if re.fullmatch(r"[a-f0-9]{32}", value):
            return value
    return None


def reserve_post_creation(author, key):
    """Inside the post transaction, make the first statement a write on SQLite."""
    try:
        # Keep the outer transaction usable after a competing insert.
        with transaction.atomic():
            return PostCreation.objects.create(author=author, key=key)
    except IntegrityError:
        existing = PostCreation.objects.filter(author=author, key=key).first()
        if existing is None or existing.post_id is None:
            raise
        return existing


def post_edit_version(post):
    """Fingerprint author-controlled state, independently of page views and likes."""
    values = [
        post.pk, post.author_id, post.post_type, post.status, post.title, post.content,
        post.category_id, post.video_url, post.allow_comments, post.image.name or "",
        post.publish_at.isoformat() if post.publish_at else None,
        sorted(tag.name for tag in post.tags.all()),
        sorted((item.pk, item.image.name) for item in post.images.all()),
    ]
    return hashlib.sha256(json.dumps(values).encode()).hexdigest()


def lock_post_version(post, expected):
    """Call inside the save transaction, before changing any rows or files."""
    rows = Post.objects.filter(pk=post.pk, author_id=post.author_id)
    if connection.vendor == "sqlite":
        # SQLite ignores SELECT FOR UPDATE. Take the write lock before reading.
        rows.update(views=F("views"))
    current = rows.select_for_update().first()
    if current is None or post_edit_version(current) != expected:
        return False

    # A reader may have incremented the counter while the form was validated.
    post.views = current.views
    if current.home_image:
        post.home_image = current.home_image
    return True
