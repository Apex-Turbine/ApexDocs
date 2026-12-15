"""Markdown extension: honor ordered-list start numbers (e.g. a list that begins at "4.").

Python-Markdown ignores the first number of an ordered list by default (``LAZY_OL``), so a
procedure split by a note or screenshot restarts at 1. Unlike ``sane_lists``, this changes
nothing else about how lists nest or combine.
"""

from markdown.extensions import Extension


class OrderedListStartExtension(Extension):
    def extendMarkdown(self, md):
        md.parser.blockprocessors["olist"].LAZY_OL = False


def makeExtension(**kwargs):
    return OrderedListStartExtension(**kwargs)
