"""Keep nested lists nested.

On GitHub a line belongs to a list item when it starts below the text of that
item, which takes two or three spaces. Python-Markdown needs four spaces per
level and flattens the list otherwise. This hook adds the missing spaces, so
pages that are written for GitHub keep their structure on the site. Lines that
already have enough spaces are left untouched.
"""

from __future__ import annotations

import re

# "- item", "* item", "+ item" or "1. item", up to the text of the item.
ITEM_RE = re.compile(r"^ *(?:[-*+]|\d{1,9}[.)]) +(?=\S)")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def on_page_markdown(markdown, page, config, files):
    out = []
    items = []  # for each open list item, the column where its text starts
    missing, in_fence = 0, False
    for line in markdown.splitlines(keepends=True):
        if not line.strip():
            out.append(line)
            continue
        # A code block moves as a whole, by the spaces its first line needs.
        if not in_fence:
            indent = len(line) - len(line.lstrip(" "))
            while items and indent < items[-1]:
                items.pop()
            missing = max(4 * len(items) - indent, 0)
            if item := ITEM_RE.match(line):
                items.append(item.end())
        if FENCE_RE.match(line):
            in_fence = not in_fence
        out.append(" " * missing + line)
    return "".join(out)
