"""Zensical export hook shared by the English and Spanish sites."""

import re

# The browser paints fractional stars and numbered stations. In Markdown
# the score and the ordered list already carry the same information.
DECORATION = re.compile(
    r'<span class="(?:tool-rating__stars|architecture-stage__number)" aria-hidden="true">'
    r'(?:★{5}|\d{2})</span>'
)
# With autoclean on, Zensical drops an entire link that starts with a
# Twemoji SVG. Remove the inline icon and leave its authored label intact.
ICON = re.compile(r'<span aria-hidden="true" class="twemoji(?: [^"]*)?"><svg\b.*?</svg></span>', re.S)


def preprocess(html: str, output: str) -> str:
    """Keep page links and strip only the site's decorative text before conversion."""
    return DECORATION.sub("", ICON.sub("", html))
