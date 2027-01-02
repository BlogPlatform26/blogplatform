from django import template
from django.utils.safestring import mark_safe
from django.urls import reverse

register = template.Library()

MONTHS_HR = {
    1: "siječanj",
    2: "veljača",
    3: "ožujak",
    4: "travanj",
    5: "svibanj",
    6: "lipanj",
    7: "srpanj",
    8: "kolovoz",
    9: "rujan",
    10: "listopad",
    11: "studeni",
    12: "prosinac",
}


# These photo themes use translucent counters over a changing image.
_VISITOR_SURFACES = {
    "iznad_oblaka": "#fff7fc",
    "planine_u_magli": "#f1f5fb",
    "sumska_svjetlost": "#e1efd5",
    "vodopad_u_magli": "#edf3e9",
    "nebeski_mir": "#f1f5fb",
}


@register.simple_tag
def visitor_surface(theme, design):
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    if theme not in _VISITOR_SURFACES or not isinstance(design, dict):
        return None
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    if all(design.get(key) == defaults[key] for key in ("box_title_color", "box_background_color")):
        return _VISITOR_SURFACES[theme]
    return None


# Fixed calendar colors are independent of the author's post date settings.
_PHOTO_TODAY = {
    "planine_u_magli": ("#455364", "#e2eaf4"),
    "vodopad_u_magli": ("#2f382d", "#dde6d6"),
    "nebeski_mir": ("#1e293b", "#ffefc4"),
    "iznad_oblaka": ("#6b5261", "#f8e9f1"),
    "zlatno_polje": ("#3d2404", "#ffecbc"),
    "neonski_grad": ("#ffffff", "#17082f"),
    "sumska_svjetlost": ("#4f6144", "#e1efd5"),
    "polarna_svjetlost": ("#123047", "#f1fbff"),
}


@register.simple_tag
def photo_calendar_today(theme):
    return _PHOTO_TODAY.get(theme)


# Day and small date text on the original post surfaces. Keep the accent
# variables used to paint borders and backgrounds independent of text ink.
_POST_DATE_INK = {
    "classic": ("#7a2cff", "#755600"),
    "classic_right": ("#7a2cff", "#755600"),
    "dark": ("#ff3b3b", "#ff3b3b"),
    "dark_right": ("#ff3b3b", "#ff3b3b"),
    "simple_pattern": ("#914c0b", "#465d69"),
    "simple_image": ("#914c0b", "#465d69"),
    "simple_retro": ("#495f63", "#435965"),
    "soho": ("#825319", "#825319"),
    "magazin": ("#724e30", "#724e30"),
    "stara_aleja": ("#5a4335", "#5a4335"),
    "ponocna_elegancija": ("#b8c2d8", "#b8c2d8"),
    "ruzicasti_vrt": ("#6b5056", "#6b5056"),
    "staza_prema_vrhovima": ("#e5bc7d", "#e5bc7d"),
    "misticno_jezero": ("#f7c88f", "#f7c88f"),
}


# Compact date panels and optional matching heading surfaces over photographs.
_PHOTO_POST_SURFACES = {
    "stara_aleja": ("sa", "#fbf3e7"),
    "ponocna_elegancija": ("pe", "#090f1c"),
    "ruzicasti_vrt": ("rv", "#fff1f4"),
    "staza_prema_vrhovima": ("spv", "#2a2119"),
    "misticno_jezero": ("mj", "#2a123e"),
}


@register.simple_tag
def photo_post_surface(theme, design):
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    if theme not in _PHOTO_POST_SURFACES or not isinstance(design, dict):
        return None
    prefix, background = _PHOTO_POST_SURFACES[theme]
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    # The Alley title already has a panel and Midnight has a dark article tint.
    panel = theme in ("ruzicasti_vrt", "staza_prema_vrhovima", "misticno_jezero")
    return {
        "prefix": prefix,
        "background": background,
        "supports_title_panel": panel,
        "title": panel and design.get("post_title_color") == defaults["post_title_color"],
        "custom_font": design.get("post_title_font", defaults["post_title_font"]) != defaults["post_title_font"],
        "custom_size": str(design.get("post_title_size") or "24") != str(defaults.get("post_title_size") or "24"),
    }


_PHOTO_COMMENT_THEMES = {"ruzicasti_vrt", "staza_prema_vrhovima", "misticno_jezero", "stara_aleja"}


@register.simple_tag
def photo_comment_surface(theme, design):
    """Protect the factory heading and notices where the photo shows through."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    if not isinstance(design, dict) or theme not in _PHOTO_COMMENT_THEMES:
        return None
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    if any(design.get(key) != defaults[key] for key in ("body_text_color", "content_background_color")):
        return None
    # Alley uses light text for comments and dark text for the date.
    return "#251d18" if theme == "stara_aleja" else _PHOTO_POST_SURFACES[theme][1]


@register.simple_tag
def custom_photo_comment_palette(theme, design):
    """Use the saved article pair locally when a photo shows through the thread."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    if theme not in _PHOTO_COMMENT_THEMES or not isinstance(design, dict) or photo_comment_surface(theme, design):
        return None
    bg, ink = design.get("content_background_color"), design.get("body_text_color")
    # Trail and Lake ship translucent article backgrounds. Use their solid comment cards.
    if bg == DEFAULT_DESIGN_CUSTOMIZATIONS[theme]["content_background_color"] and not _is_valid_hex_color(bg):
        bg = _PHOTO_POST_SURFACES[theme][1]
    if not _is_valid_hex_color(bg) or not _is_valid_hex_color(ink):
        return None
    bg, ink = bg.strip(), ink.strip()
    return {"background": bg, "ink": _surface_ink(bg, ink)}


_DATE_FIELDS = ("post_date_style", "post_date_effect", "post_date_color_1", "post_date_color_2")


@register.simple_tag
def factory_post_date_ink(theme, palette):
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    if theme not in _POST_DATE_INK or not isinstance(palette, dict):
        return None
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    fields = _DATE_FIELDS + ("content_background_color", "body_text_color")
    if any(palette.get(key) != defaults.get(key) for key in fields):
        return None
    return _POST_DATE_INK[theme]


@register.filter
def default_comment_time_color(value):
    """Choose ink for the opaque white timestamp in both Default layouts."""
    from blog.services import _is_valid_hex_color

    if not _is_valid_hex_color(value):
        return "#604f40"
    color = value.strip().lower()
    if color == "#2f241c":
        return "#604f40"

    return color if 1.05 / (_luminance(color) + 0.05) >= 4.5 else "#1f2937"


def _luminance(color):
    """Relative luminance of a validated six-digit sRGB color."""
    def linear(channel):
        c = int(channel, 16) / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return (
        0.2126 * linear(color[1:3])
        + 0.7152 * linear(color[3:5])
        + 0.0722 * linear(color[5:7])
    )


@register.filter
def author_heading_color(value):
    """Keep title ink readable even over black behind the 95% white author card."""
    from blog.services import _is_valid_hex_color

    if _is_valid_hex_color(value):
        ink = value.strip()
        if (_luminance("#f2f2f2") + 0.05) / (_luminance(ink) + 0.05) >= 4.5:
            return ink
    return "#3f3128"


@register.simple_tag
def reader_palette(theme, design):
    """Keep readable body and link colors on custom Simple and Studio surfaces."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    accents = {
        "simple_pattern": "#3d6d86",
        "simple_image": "#3d6d86",
        "simple_retro": "#2f6870",
        "soho": "#8b5a23",
    }
    if theme not in accents or not isinstance(design, dict):
        return None
    bg = design.get("content_background_color")
    if not _is_valid_hex_color(bg):
        return None
    bg = bg.strip().lower()
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    ink = design.get("body_text_color")
    factory_surface = bg == defaults["content_background_color"].lower()
    # A custom body color also tints comment cards and fades on timestamps.
    # Only skip the opaque reader surfaces for an unchanged factory pair.
    if factory_surface and (not _is_valid_hex_color(ink) or ink.strip().lower() == defaults["body_text_color"].lower()):
        return None

    backing = _luminance(bg) + 0.05

    def readable(color):
        if not _is_valid_hex_color(color):
            return False
        ink = _luminance(color.strip()) + 0.05
        return max(ink, backing) / min(ink, backing) >= 4.5

    if factory_surface and not readable(ink):
        ink = defaults["body_text_color"]
    if not readable(ink):
        ink = "#000000" if backing / 0.05 >= 1.05 / backing else "#ffffff"
    ink = ink.strip()
    accent = accents[theme]
    return {"background": bg, "ink": ink, "accent": accent if readable(accent) else ink}


@register.simple_tag
def photo_article_surface(theme, design):
    """Use a theme accent and supply paper only over translucent photos."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    surfaces = {
        # These two already have opaque article backgrounds.
        "litica_noci": (None, "#a9d2ff"),
        "podvodna_tisina": (None, "#9edfff"),
        "nebeska_klasika": ("#f8f5ee", "#66452d"),
        "ruzicasti_vrt": ("#fff1f4", "#7a2847"),
        "stara_aleja": ("#251d18", "#ffcd92"),
        "misticno_jezero": ("#2a123e", "#ffe7be"),
        "staza_prema_vrhovima": ("#2a2119", "#ffd89c"),
        "ponocna_elegancija": ("#090f1c", "#f0dfb1"),
        "neonski_grad": ("#0b081d", "#8de4ff"),
    }
    if theme not in surfaces or not isinstance(design, dict):
        return None
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    for key in ("body_text_color", "content_background_color"):
        if str(design.get(key, defaults[key])).strip().lower() != defaults[key].lower():
            return None
    paper, accent = surfaces[theme]
    return {"paper": paper, "accent": accent}


_SCENIC_SURFACES = {
    "planine_u_magli": ("#f9fafc", "#43566c"),
    "vodopad_u_magli": ("#f6f8f3", "#345541"),
    "nebeski_mir": ("#f1f5fb", "#36567c"),
}


_DATE_SURFACES = {
    **_SCENIC_SURFACES,
    "sumska_svjetlost": ("#f5fbef", "#354b32"),
}


@register.simple_tag
def scenic_date_palette(theme, design):
    """Only add a photo-independent surface for the theme's factory solid date."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    if theme not in _DATE_SURFACES or not isinstance(design, dict):
        return None
    primary = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]["post_date_color_1"]
    if design.get("post_date_effect") != "solid" or design.get("post_date_color_1") != primary:
        return None
    paper, ink = _DATE_SURFACES[theme]
    return {"paper": paper, "ink": ink}


def _saved_reading_surface(theme, design):
    """Share saved paper and readable ink between the article and its signature."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    paper, accent = _SCENIC_SURFACES[theme]
    default_ink = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]["body_text_color"]
    background = design.get("content_background_color")
    ink = design.get("body_text_color")
    ink = ink.strip() if _is_valid_hex_color(ink) else default_ink
    if _is_valid_hex_color(background):
        paper = background.strip()
    elif ink.lower() == default_ink:
        return None
    elif theme == "planine_u_magli":
        paper = "#faf9f7"

    return {
        "paper": paper,
        "ink": _surface_ink(paper, ink, default_ink, accent),
        "accent": _surface_ink(paper, accent, ink),
    }


_VOTE_SURFACES = {
    **_SCENIC_SURFACES,
    "zlatni_horizont": ("#1b110d", "#ffcf9f"),
    "iznad_oblaka": ("#fff7fc", "#46527d"),
    "sumska_svjetlost": ("#f5fbef", "#354b32"),
}


@register.simple_tag
def vote_palette(theme, design):
    """Keep polls and quizzes readable where the post card reveals a photo."""
    from blog.services import _is_valid_hex_color

    if theme not in _VOTE_SURFACES or not isinstance(design, dict):
        return None
    if theme in _SCENIC_SURFACES:
        saved = _saved_reading_surface(theme, design)
        if saved:
            return saved
    paper, accent = _VOTE_SURFACES[theme]
    background = design.get("content_background_color")
    if _is_valid_hex_color(background):
        paper = background.strip()
    ink = design.get("body_text_color")
    ink = _surface_ink(paper, ink.strip() if _is_valid_hex_color(ink) else accent, accent)
    return {"paper": paper, "ink": ink, "accent": _surface_ink(paper, accent, ink)}


@register.simple_tag
def article_palette(theme, design):
    """Match inline links to the article surface, independently of navigation."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    # Inner headings inherit the post title variable, but can sit on different paper.
    if theme == "iznad_oblaka" or theme in _SCENIC_SURFACES:
        defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
        settings = design if isinstance(design, dict) else {}
        title = settings.get("post_title_color", defaults["post_title_color"])
        factory_title = str(title).lower() == defaults["post_title_color"].lower()
        if theme == "iznad_oblaka":
            palette = {"accent": "#46527d"}
            if factory_title:
                palette["heading"] = "#514956"
            return palette

        surface = _saved_reading_surface(theme, settings)
        if surface:
            title = title.strip() if _is_valid_hex_color(title) else defaults["post_title_color"]
            surface["heading"] = _surface_ink(surface["paper"], title, surface["accent"])
            surface["back_title"] = True
            return surface

        paper, accent = _SCENIC_SURFACES[theme]
        palette = {"paper": paper, "accent": accent}
        if factory_title:
            palette["heading"] = _surface_ink(paper, defaults["post_title_color"], accent)
        return palette
    if theme == "polarna_svjetlost":
        return {"accent": "#0e5579"}
    if theme in {"simple_pattern", "simple_image", "simple_retro"}:
        return reader_palette(theme, design) or {"accent": "#2f6870" if theme == "simple_retro" else "#3d6d86"}
    return None


def _srgb_tint(background, accent, alpha):
    """Composite a CSS color-mix tint over an opaque sRGB background."""
    base = bytes.fromhex(background[1:])
    tint = bytes.fromhex(accent[1:])
    return "#" + bytes(round(b + (t - b) * alpha) for b, t in zip(base, tint)).hex()


def _surface_ink(background, *choices):
    backing = _luminance(background) + 0.05
    for color in choices:
        ink = _luminance(color) + 0.05
        # Leave headroom for rounding translucent layers.
        if max(ink, backing) / min(ink, backing) >= 4.57:
            return color
    return "#000000" if backing / 0.05 >= 1.05 / backing else "#ffffff"


@register.simple_tag
def simple_title_palette(theme, design):
    """Provide the same factory overrides to published pages and editor resets."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    if theme not in {"simple_pattern", "simple_image", "simple_retro"} or not isinstance(design, dict):
        return None
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    solid = {"simple_pattern": "#ffd561", "simple_image": "#c8b16b"}.get(theme)
    mode = design.get("header_background_mode")
    first = design.get("header_background_color_1")
    tone = "#244d55" if theme == "simple_retro" else "#3f3128"
    header = None
    if mode == "color" and solid and first == solid:
        header = tone
    elif (mode == "gradient" and defaults["header_background_mode"] == mode
          and first == defaults["header_background_color_1"]
          and design.get("header_background_color_2") == defaults["header_background_color_2"]):
        header = tone if theme == "simple_retro" else "#000000"

    # On a custom texture or gradient, protect only the text with the first
    # stop. The rest of the header retains the selected layers and direction.
    custom_header = header is None
    header_surface = None
    if custom_header and _is_valid_hex_color(first):
        first = first.strip().lower()
        header = _surface_ink(first, defaults["blog_title_color"], tone)
        if theme == "simple_retro" or mode == "gradient":
            header_surface = first

    paper = "#2f6870" if theme == "simple_retro" else "#2f6479"
    original = defaults["post_title_color"]
    post = None
    if design.get("post_title_color") == original:
        if design.get("content_background_color") == defaults["content_background_color"]:
            post = paper
        elif reader := reader_palette(theme, design):
            post = _surface_ink(reader["background"], original, reader["ink"])
    # Retro's transparent sidebar sits on the same paper as the post.
    box = None
    if theme == "simple_retro" and design.get("box_title_color") == defaults["box_title_color"]:
        if sidebar := reader_palette(theme, design):
            box = _surface_ink(sidebar["background"], defaults["box_title_color"], sidebar["ink"])
    return {
        "box": box,
        "header": header,
        "default_header": design.get("blog_title_color") == defaults["blog_title_color"],
        "custom_header": custom_header,
        "header_surface": header_surface,
        "header_tone": tone,
        "keep_gradient": theme == "simple_image" and mode == "gradient",
        "paper": paper,
        "factory_surface": design.get("content_background_color") == defaults["content_background_color"],
        "post": post,
    }


@register.simple_tag
def sidebar_heading_surface(design, panel):
    """Preserve the selected heading color, changing its surface only if needed."""
    from blog.services import _is_valid_hex_color

    ink = design.get("box_title_color") if isinstance(design, dict) else None
    if not _is_valid_hex_color(ink):
        return panel
    return _surface_ink(ink.strip(), panel, "#fff7eb", "#17100b")


@register.simple_tag
def calendar_heading_ink(design, panel, fallback):
    from blog.services import _is_valid_hex_color

    ink = design.get("box_title_color") if isinstance(design, dict) else None
    return _surface_ink(panel, ink.strip(), fallback) if _is_valid_hex_color(ink) else fallback


@register.simple_tag
def magazine_post_palette(design):
    """Magazin uses the post color around comments but white input surfaces."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS["magazin"]
    if not isinstance(design, dict):
        return None
    bg = design.get("content_background_color")
    if not _is_valid_hex_color(bg):
        return None
    bg = bg.strip().lower()
    ink = design.get("body_text_color")
    fallback = defaults["body_text_color"]
    ink = ink.strip().lower() if _is_valid_hex_color(ink) else fallback
    if bg == defaults["content_background_color"] and ink == fallback:
        return None
    return {
        "post": _surface_ink(bg, ink, fallback),
        "field": _surface_ink("#ffffff", ink, fallback),
    }


@register.simple_tag
def magazine_calendar_palette(design):
    """Match the magazine sidebar and its white day overlays."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS["magazin"]

    def setting(key):
        value = design.get(key) if isinstance(design, dict) else None
        return value.strip() if _is_valid_hex_color(value) else defaults[key]

    panel = setting("header_background_color_1")
    ink = _surface_ink(panel, setting("body_text_color"), "#5e5043")
    today = setting("post_date_color")
    return {
        "ink": ink,
        "plain": _surface_ink(_srgb_tint(panel, "#ffffff", 0.65), ink, "#5e5043"),
        "today": _surface_ink(today, "#ffffff"),
    }


@register.simple_tag
def studio_outer_palette(design):
    """Studio paints the sidebar on the page, independently of the post cards."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS["soho"]

    def setting(key):
        value = design.get(key) if isinstance(design, dict) else None
        return value.strip() if _is_valid_hex_color(value) else defaults[key]

    page = setting("outer_background_color_1")
    ink = _surface_ink(page, setting("body_text_color"), defaults["body_text_color"])
    heading = _surface_ink(page, setting("box_title_color"), defaults["box_title_color"], ink)

    def muted(alpha):
        return _surface_ink(page, _srgb_tint(page, ink, alpha), ink)

    return {
        "ink": ink,
        "heading": heading,
        "title": _surface_ink(page, setting("blog_title_color"), heading),
        "meta": muted(0.78),
        "note": muted(0.76),
        "weekday": muted(0.70),
        "empty": muted(0.74),
        "day": _surface_ink(_srgb_tint(page, "#ffffff", 0.14), ink),
        "post": _surface_ink(_srgb_tint(page, "#ffffff", 0.82), "#805318"),
        "arrow": _surface_ink(_srgb_tint(page, "#ffffff", 0.26), heading),
        "hover": _surface_ink(page, "#8b5a23", ink),
    }


@register.simple_tag
def post_date_ink(theme, design):
    """Resolve unmodified dates against their own panel or the article surface."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    reader = reader_palette(theme, design)
    if theme not in _PHOTO_POST_SURFACES and not reader:
        return factory_post_date_ink(theme, design)
    if not isinstance(design, dict):
        return None
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    if any(design.get(key) != defaults.get(key) for key in _DATE_FIELDS):
        return None
    # The opaque photo date panel is independent of the article palette.
    if theme in _PHOTO_POST_SURFACES:
        return _POST_DATE_INK[theme]

    day = text = reader["background"]
    if design["post_date_style"] == "card":
        day = text = _srgb_tint(day, design["post_date_color_2"], 0.12)
    elif design["post_date_style"] == "boxed_number":
        day = _srgb_tint(day, design["post_date_color_1"], 0.10)

    primary, secondary = _POST_DATE_INK[theme]
    return _surface_ink(day, primary, reader["ink"]), _surface_ink(text, secondary, reader["ink"])


def _premium_ink_on(surface):
    backing = _luminance(surface) + 0.05
    if backing / (_luminance("#835000") + 0.05) >= 4.5:
        return "dark"
    if (_luminance("#f1e2ac") + 0.05) / backing >= 4.5:
        return "light"
    return "solid"


# Keep profile paper independent of scenic date and reaction rules.
_PROFILE_SURFACES = {
    **_SCENIC_SURFACES,
    "zlatni_horizont": ("#1b110d", "#f0d6bd"),
    "iznad_oblaka": ("#fff7fc", "#5f6670"),
    "sumska_svjetlost": ("#f5fbef", "#5d6957"),
}


@register.simple_tag
def scenic_profile_palette(theme, design):
    """Provide solid backing for profile text shown directly over bright photos."""
    from blog.services import _is_valid_hex_color

    if theme not in _PROFILE_SURFACES:
        return None
    paper, accent = _PROFILE_SURFACES[theme]
    settings = design if isinstance(design, dict) else {}
    saved = settings.get("content_background_color")
    ink = settings.get("body_text_color")
    background = saved.strip() if _is_valid_hex_color(saved) else paper
    return {
        "paper": background,
        "ink": _surface_ink(background, ink.strip() if _is_valid_hex_color(ink) else accent, accent),
        "premium": _premium_ink_on(background),
    }


# These signatures use fixed theme ink even on a custom article background.
_FIXED_BYLINES = {
    "zlatni_horizont": ("#1b0d07", "#f0d6bd", "#ffcf9f"),
    "iznad_oblaka": ("#fff7fc", "#5f6670", "#514956"),
    "sumska_svjetlost": ("#f5fbef", "#5d6957", "#354b32"),
}


@register.simple_tag
def byline_palette(theme, design):
    """Match the signature surface, which can differ from the article and comments."""
    if theme in _FIXED_BYLINES:
        paper, ink, accent = _FIXED_BYLINES[theme]
        return {"background": paper, "ink": ink, "accent": accent, "premium": _premium_ink_on(paper)}
    if theme in {"default", "default_right", "classic", "classic_right", "magazin"}:
        return {"premium": "dark"}
    if theme in {"dark", "dark_right"}:
        return {"premium": "light"}
    if theme == "soho":
        reader = reader_palette(theme, design)
        return {"premium": _premium_ink_on(reader["background"]) if reader else "dark"}
    if theme not in _SCENIC_SURFACES or not isinstance(design, dict):
        return None

    surface = _saved_reading_surface(theme, design)
    if not surface:
        if theme == "planine_u_magli":
            return {"premium": "dark"}
        # The signature lies outside the opaque factory article on the glass card.
        paper, accent = _SCENIC_SURFACES[theme]
        ink = "#475569" if theme == "nebeski_mir" else "#5f675d"
        return {"background": paper, "ink": ink, "accent": accent, "premium": "dark"}
    return {
        "background": surface["paper"],
        "ink": surface["ink"],
        "accent": surface["accent"],
        "premium": _premium_ink_on(surface["paper"]),
    }


@register.simple_tag
def simple_panel_palette(theme, design):
    """Pattern and Image boxes are painted independently of the article."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS, _is_valid_hex_color

    if theme not in {"simple_pattern", "simple_image"} or not isinstance(design, dict):
        return None
    defaults = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]
    surface = design.get("box_background_color")
    if not _is_valid_hex_color(surface):
        surface = defaults["box_background_color"]
    surface = surface.strip().lower()
    body = design.get("body_text_color")
    if not _is_valid_hex_color(body):
        body = defaults["body_text_color"]
    body = _surface_ink(surface, body.strip())
    title = defaults["box_title_color"]
    return {
        "surface": surface,
        "body": body,
        "link": _surface_ink(surface, "#3d6274", body),
        "weekday": _surface_ink(surface, "#675e55", body),
        "calendar": _surface_ink(surface, title, body) if design.get("box_title_color", title) == title else None,
        "premium": _premium_ink_on(surface),
        "custom": surface != defaults["box_background_color"],
    }


# Keep the comment card independent of the photograph and the article palette.
_PHOTO_COMMENT_CARDS = {
    "litica_noci": "#10192a",
    "podvodna_tisina": "#111b2b",
    "vodopad_u_magli": "#f4f5ef",
    "planine_u_magli": "#f3f6fa",
    "nebeski_mir": "#f9fbff",
    "zlatni_horizont": "#251a13",
    "iznad_oblaka": "#fff7fc",
}


@register.simple_tag
def discussion_surface(theme, design):
    """Match the fixed reaction ink when short posts end above the photo fade."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    if theme not in _SCENIC_SURFACES and theme not in {"zlatni_horizont", "iznad_oblaka", "sumska_svjetlost"}:
        return None
    if not isinstance(design, dict):
        return None
    # The forest and cloud actions already have local backgrounds.
    title = DEFAULT_DESIGN_CUSTOMIZATIONS[theme]["post_title_color"]
    return {
        "background": "#ffffff" if theme == "nebeski_mir" else _PHOTO_COMMENT_CARDS.get(theme, "#f5fbef"),
        "actions": theme in _SCENIC_SURFACES or theme == "zlatni_horizont",
        "heading": theme != "iznad_oblaka" and design.get("post_title_color") == title,
    }


@register.simple_tag
def photo_comment_card(theme, design):
    background = _PHOTO_COMMENT_CARDS.get(theme)
    if not background:
        return None
    card = {"background": background}
    # These themes inherit article ink even when the comment card stays dark.
    if theme in {"litica_noci", "podvodna_tisina"}:
        from blog.services import _is_valid_hex_color

        ink = design.get("body_text_color") if isinstance(design, dict) else None
        fallback = "#d5e5ff"
        card["ink"] = _surface_ink(background, ink.strip(), fallback) if _is_valid_hex_color(ink) else fallback
    return card


@register.filter
def inherit_comment_mention_color(theme):
    """Use the readable comment text color instead of purple on dark cards."""
    return theme in {
        "dark", "dark_right", "dimni_akordi", "svemirski_horizont",
        "neonski_grad", "carobna_ljubicasta", "mjesecev_ples",
        "litica_noci", "podvodna_tisina", "zlatni_horizont",
    }


@register.simple_tag
def premium_comment_ink(theme, design):
    """Choose a name gradient only on known comment backings."""
    from blog.services import DEFAULT_DESIGN_CUSTOMIZATIONS

    if not isinstance(design, dict):
        return None
    reader = reader_palette(theme, design)
    if reader:
        # Custom reader cards have an opaque backing. The brightest dark
        # stop and the channel minima of the light stops bound the gradients.
        return _premium_ink_on(reader["background"])

    if theme in _PHOTO_COMMENT_CARDS:
        return _premium_ink_on(_PHOTO_COMMENT_CARDS[theme])

    # These cards are independent of article colors. The translucent dark
    # ones retain at least 90% of the theme color even over a white photo.
    if theme in {
        "vecer_uz_jezero", "vecer_zaljubljenih", "ponocna_elegancija",
        "staza_prema_vrhovima", "misticno_jezero", "stara_aleja",
        "dimni_akordi", "kraljevska_pozornica", "svemirski_horizont",
        "neonski_grad", "carobna_ljubicasta", "sjene_ulice",
        "mjesecev_ples", "asfaltni_plamen",
    }:
        return "light"
    if theme in {
        "ruzicasti_vrt", "nebeska_klasika", "polarna_svjetlost",
        "sumska_svjetlost", "zlatno_polje", "polje_lavande",
    }:
        return "dark"
    if theme == "magazin":
        # The comment card stays opaque #fffaf5 even on a dark article.
        from blog.services import _is_valid_hex_color

        return "dark" if _is_valid_hex_color(design.get("content_background_color")) else None
    if theme in {"simple_pattern", "simple_image", "simple_retro", "soho"}:
        setting = "content_background_color"
    elif theme in {"default", "default_right", "classic", "classic_right", "dark", "dark_right"}:
        setting = "body_text_color"
    else:
        return None
    if design.get(setting) != DEFAULT_DESIGN_CUSTOMIZATIONS[theme][setting]:
        return None
    return "light" if theme in {"dark", "dark_right"} else "dark"


def _is_premium_user(user):
    try:
        return bool(user.profile.has_active_premium)
    except Exception:
        return False


def _premium_crown_html():
    return (
        '<span class="premium-crown-icon" aria-label="Premium" title="Premium">'
        '<svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" focusable="false">'
        '<path d="M3 18h18v2H3v-2Zm1.2-2.2L3 7l5.2 3.6L12 4l3.8 6.6L21 7l-1.2 8.8H4.2Z"/>'
        '</svg>'
        '</span>'
    )


@register.filter
def premium_name(user):
    username = getattr(user, "username", "")
    if _is_premium_user(user):
        return mark_safe(
            f'<span class="premium-name-wrap">'
            f'<span class="premium-username">{username}</span>'
            f'{_premium_crown_html()}'
            f'</span>'
        )
    return username


@register.filter
def user_link(user):
    url = reverse('user_blog', args=[user.username])
    if _is_premium_user(user):
        return mark_safe(
            f'<a href="{url}" class="premium-user-link">'
            f'<span class="premium-name-wrap">'
            f'<span class="premium-username">{user.username}</span>'
            f'{_premium_crown_html()}'
            f'</span>'
            f'</a>'
        )
    return mark_safe(f'<a href="{url}" style="text-decoration:none;">{user.username}</a>')


@register.filter
def blog_link(user):
    url = reverse('user_blog', args=[user.username])
    return mark_safe(
        f'<a href="{url}" class="blog-link">{user.profile.blog_name}</a>'
    )


@register.filter
def month_hr(value):
    """
    Prima date/datetime ili broj mjeseca (1-12) i vraća naziv na hrvatskom.
    """
    month_num = None

    # date/datetime
    if hasattr(value, "month"):
        month_num = value.month
    else:
        # int ili string
        try:
            month_num = int(value)
        except:
            month_num = None

    if not month_num:
        return ""

    return MONTHS_HR.get(month_num, "")


@register.filter
def get_item(d, key):
    """
    Omogućuje: {{ some_dict|get_item:some_key }}
    """
    if d is None:
        return None
    return d.get(key)


@register.filter
def comment_words(value):
    import re
    from django.utils.html import escape
    from django.utils.safestring import mark_safe

    if value is None:
        return ""

    text = str(value)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\xa0", " ")

    # Ako je u tekstu slučajno ostao HTML iz starih pokušaja, makni ga.
    text = re.sub(r"<br\s*/?>", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", "", text)

    # Makni umjetne prijelome reda.
    # Cilj je da komentar bude običan tekst koji browser sam prelama.
    text = re.sub(r"\s+", " ", text).strip()

    if not text:
        return ""

    words = text.split(" ")

    html_words = []
    for word in words:
        safe_word = escape(word)
        html_words.append(f'<span class="bp-comment-word">{safe_word}</span>')

    return mark_safe(" ".join(html_words))

# BLOGPLATFORM_LIKED_BY_FILTER_START
@register.filter
def liked_by(post, user):
    """
    Pouzdana provjera lajka za template.
    Ako view već ima post.user_liked, koristi to.
    Ako nema, provjeri bazu.
    """
    if not getattr(user, "is_authenticated", False):
        return False

    cached_value = getattr(post, "user_liked", None)

    if isinstance(cached_value, bool):
        return cached_value

    try:
        return post.likes.filter(user=user).exists()
    except Exception:
        return False
# BLOGPLATFORM_LIKED_BY_FILTER_END

# BLOGPLATFORM_MENTION_LINKS_START
@register.filter
def link_mentions(value):
    import re
    from django.contrib.auth.models import User
    from django.urls import reverse
    from django.utils.html import escape
    from django.utils.safestring import mark_safe

    if value is None:
        return ""

    text = str(value)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\xa0", " ")
    text = re.sub(r"<br\s*/?>", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    if not text:
        return ""

    html_parts = []

    for token in text.split(" "):
        match = re.match(r"^@([A-Za-z0-9_.+-]{2,150})([.,!?;:]*)$", token)

        if match:
            typed_username = match.group(1)
            punctuation = match.group(2) or ""

            user = User.objects.filter(username__iexact=typed_username, is_active=True).first()

            if user:
                url = reverse("user_blog", args=[user.username])
                html_parts.append(
                    f'<a class="bp-mention-link bp-comment-word" href="{escape(url)}">'
                    f'@{escape(user.username)}'
                    f'</a>{escape(punctuation)}'
                )
                continue

        html_parts.append(f'<span class="bp-comment-word">{escape(token)}</span>')

    return mark_safe(" ".join(html_parts))


@register.filter
def notification_url(notification):
    from django.urls import reverse

    if getattr(notification, "notification_type", "") == "follow" and getattr(notification, "sender_id", None):
        return reverse("user_blog", args=[notification.sender.username])

    if getattr(notification, "post_id", None):
        url = reverse("post_detail", args=[notification.post.id])

        if getattr(notification, "comment_id", None):
            url += f"#comment-{notification.comment.id}"

        return url

    return reverse("notifications")


@register.filter
def notification_message(notification):
    from django.utils.html import escape
    from django.utils.safestring import mark_safe

    sender = getattr(notification, "sender", None)
    sender_name = escape(getattr(sender, "username", "Korisnik"))

    post = getattr(notification, "post", None)
    post_title = escape(getattr(post, "title", "")) if post else ""

    notification_type = getattr(notification, "notification_type", "")

    if notification_type == "follow":
        return mark_safe(f'<strong>{sender_name}</strong> vas je zapratio/la.')

    if notification_type == "like":
        if post_title:
            return mark_safe(f'<strong>{sender_name}</strong> je lajkao/la vaš post <strong>"{post_title}"</strong>.')
        return mark_safe(f'<strong>{sender_name}</strong> je lajkao/la vaš post.')

    if notification_type == "comment":
        if post_title:
            return mark_safe(f'<strong>{sender_name}</strong> je komentirao/la vaš post <strong>"{post_title}"</strong>.')
        return mark_safe(f'<strong>{sender_name}</strong> je komentirao/la vaš post.')

    if notification_type == "mention":
        if post_title:
            return mark_safe(f'<strong>{sender_name}</strong> vas je označio/la u komentaru na postu <strong>"{post_title}"</strong>.')
        return mark_safe(f'<strong>{sender_name}</strong> vas je označio/la u komentaru.')

    return mark_safe("Nova obavijest.")
# BLOGPLATFORM_MENTION_LINKS_END

# BLOGPLATFORM_NOTIFICATION_DROPDOWN_START
@register.filter
def bp_notification_icon(notification):
    notification_type = getattr(notification, "notification_type", "")

    if notification_type == "like":
        return "bi bi-heart"
    if notification_type == "comment":
        return "bi bi-chat-left-text"
    if notification_type == "follow":
        return "bi bi-person-plus"
    if notification_type == "mention":
        return "bi bi-at"

    return "bi bi-bell"


@register.filter
def bp_notification_message(notification):
    from django.utils.html import escape
    from django.utils.safestring import mark_safe

    sender = getattr(notification, "sender", None)
    sender_name = escape(getattr(sender, "username", "Korisnik"))

    post = getattr(notification, "post", None)
    post_title = escape(getattr(post, "title", "")) if post else ""

    notification_type = getattr(notification, "notification_type", "")

    if notification_type == "like":
        if post_title:
            return mark_safe(f'<strong>{sender_name}</strong> je lajkao/la vaš post <strong>"{post_title}"</strong>')
        return mark_safe(f'<strong>{sender_name}</strong> je lajkao/la vaš post')

    if notification_type == "comment":
        if post_title:
            return mark_safe(f'<strong>{sender_name}</strong> je komentirao/la vaš post <strong>"{post_title}"</strong>')
        return mark_safe(f'<strong>{sender_name}</strong> je komentirao/la vaš post')

    if notification_type == "follow":
        return mark_safe(f'<strong>{sender_name}</strong> vas je zapratio/la.')

    if notification_type == "mention":
        if post_title:
            return mark_safe(f'<strong>{sender_name}</strong> vas je označio/la u komentaru na postu <strong>"{post_title}"</strong>')
        return mark_safe(f'<strong>{sender_name}</strong> vas je označio/la u komentaru')

    return mark_safe("Nova obavijest")
# BLOGPLATFORM_NOTIFICATION_DROPDOWN_END
