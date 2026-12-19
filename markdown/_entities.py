# Python Markdown

# A Python implementation of John Gruber's Markdown.

# License: BSD (see LICENSE.md for details).

"""
Find the character references (entities) in a piece of text.
"""

from __future__ import annotations

import re

ENTITY_RE = re.compile(r'&(\#[0-9]+|\#x[0-9a-f]+|[0-9a-z]+);', re.I)


def find_entities(text: str) -> list[str]:
    """ Return the names of the character references found in `text`, in order. """
    return [m.group(1) for m in ENTITY_RE.finditer(text)]


def has_entity(text: str) -> bool:
    """ Return `True` if `text` contains a character reference. """
    return ENTITY_RE.search(text) is not None
