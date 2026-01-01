# `Mark` Extension
# ================

# A Python-Markdown extension to mark and insert text.

# License: [BSD](https://opensource.org/licenses/bsd-license.php)

"""
Adds `<mark>` and `<ins>` inline markup to Python-Markdown.

`==text==` is wrapped in `<mark>` tags, and `++text++` in `<ins>` tags.
"""

from __future__ import annotations

from . import Extension
from ..inlinepatterns import SimpleTagInlineProcessor

MARK_RE = r'(={2})(.+?)\1'
INS_RE = r'(\+{2})(.+?)\1'


class MarkExtension(Extension):
    """ Wrap `==text==` in `<mark>` tags. """

    def extendMarkdown(self, md):
        md.inlinePatterns.register(SimpleTagInlineProcessor(MARK_RE, 'mark'), 'mark', 65)


class InsExtension(Extension):
    """ Wrap `++text++` in `<ins>` tags. """

    def extendMarkdown(self, md):
        md.inlinePatterns.register(SimpleTagInlineProcessor(INS_RE, 'ins'), 'ins', 64)
