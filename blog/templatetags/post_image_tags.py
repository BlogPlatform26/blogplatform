import re

from django import template
from django.utils.html import escape, format_html
from django.utils.safestring import mark_safe


register = template.Library()

INLINE_IMAGE_PATTERN = re.compile(r"\[slika\s*:\s*(\d+)\]", re.IGNORECASE)
INLINE_VIDEO_PATTERN = re.compile(r"\[video\s*:\s*([1-3])\]", re.IGNORECASE)
HTML_TAG_PATTERN = re.compile(r"""(<(?:[^<>"']|"[^"]*"|'[^']*')*>)""")


def _get_post_images(post):
    try:
        return list(post.images.all())
    except Exception:
        return []


@register.filter
def has_inline_image_markers(content):
    return bool(INLINE_IMAGE_PATTERN.search(str(content or "")))


@register.filter
def remove_inline_image_markers(content):
    return mark_safe(INLINE_IMAGE_PATTERN.sub("", str(content or "")))


@register.filter
def remove_inline_media_markers(content):
    return mark_safe(INLINE_VIDEO_PATTERN.sub("", remove_inline_image_markers(content)))


@register.filter
def render_inline_post_images(post):
    content = str(getattr(post, "content", "") or "")
    images = _get_post_images(post)
    title = str(getattr(post, "title", "") or "Slika")

    def replace_marker(match):
        try:
            image_number = int(match.group(1))
        except (TypeError, ValueError):
            return match.group(0)

        image_index = image_number - 1

        if image_index < 0 or image_index >= len(images):
            return match.group(0)

        post_image = images[image_index]

        try:
            image_url = post_image.image.url
        except Exception:
            return ""

        escaped_url = escape(image_url)
        escaped_alt = escape(f"{title} - slika {image_number}")

        return (
            f'<figure class="blog-inline-image">'
            f'<img src="{escaped_url}" alt="{escaped_alt}" loading="lazy">'
            f'<figcaption>Slika {image_number}</figcaption>'
            f'</figure>'
        )

    return mark_safe(INLINE_IMAGE_PATTERN.sub(replace_marker, content))


def render_post_video(video):
    url = video.file.url
    player = format_html(
        '<video class="d-block rounded my-3" style="width:100%;max-height:500px" '
        'src="{}" controls playsinline preload="metadata" aria-label="Video {}"></video>',
        url,
        video.position,
    )
    if video.file.name.endswith(".mov"):
        return format_html('{}<a class="d-block small mb-3" href="{}">Otvori video {}</a>', player, url, video.position)
    return player


@register.filter
def render_inline_post_media(post):
    content = render_inline_post_images(post)
    videos = {video.position: video for video in post.videos.all()}
    if not videos:
        return content

    placed = set()

    def replace_marker(match):
        position = int(match.group(1))
        if position not in videos:
            return match.group(0)
        placed.add(position)
        return render_post_video(videos[position])

    chunks = HTML_TAG_PATTERN.split(content)
    for index in range(0, len(chunks), 2):
        chunks[index] = INLINE_VIDEO_PATTERN.sub(replace_marker, chunks[index])

    chunks.extend(render_post_video(video) for position, video in videos.items() if position not in placed)
    return mark_safe("".join(chunks))
