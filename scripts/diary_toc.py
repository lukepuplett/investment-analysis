#!/usr/bin/env python3
"""Rebuild the contents list at the top of diary month files.

Usage: python3 scripts/diary_toc.py diary/2026-12.md [diary/2026-11.md ...]

An entry is a level 2 or 3 heading whose text starts with a date, for example
`### 2026-12-11 08:24 — Title` or `### 10 Dec 2026 — Title`. Headings without a
date (sub-sections inside an entry) are left out. Entries are listed in file
order, grouped by day. The list sits between `<!-- toc:start -->` and
`<!-- toc:end -->`; if the markers are missing the block is added under the
first line. Nothing else in the file is changed, and running it twice gives the
same result. Anchors follow GitHub's heading rules, including -1, -2 suffixes
for repeated headings.
"""
import datetime
import re
import sys
import unicodedata
from collections import Counter

MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
ISO = re.compile(r"^(\d{4})-(\d{2})-(\d{2})(?:\s+~?(\d{1,2}):(\d{2}))?")
DMY = re.compile(r"^(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (\d{4})(?:,?\s*~?(\d{1,2}):(\d{2}))?")
HEADING = re.compile(r"^(#{1,6}) (.*)$")
START, END = "<!-- toc:start -->", "<!-- toc:end -->"
MAX_TITLE = 110


def parse_date(text):
    """Return (date, time or None, remainder) for a heading that starts with a date, else None."""
    m = ISO.match(text)
    if m:
        date = f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    else:
        m = DMY.match(text)
        if not m:
            return None
        date = f"{m.group(3)}-{MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}"
    time = f"{int(m.group(4)):02d}:{m.group(5)}" if m.group(4) else None
    return date, time, text[m.end():]


def clean_title(rest):
    rest = re.sub(r"^\s*(\(filed [^)]*\))?\s*(UK|London|BST|GMT)?\s*[—:\-–]*\s*", "", rest)
    rest = re.sub(r"^(clipping( \(background\))?|Source):\s*", "", rest)
    rest = re.sub(r"(\s+#[\w-]+)+\s*$", "", rest).strip()
    rest = rest.replace("[", "(").replace("]", ")")
    return rest if len(rest) <= MAX_TITLE else rest[: MAX_TITLE - 1].rstrip() + "…"


def slug(heading):
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    h = re.sub(r"[`*]", "", h).strip().lower()
    h = "".join(c for c in h if c in " -_" or unicodedata.category(c)[0] in "LN")
    return h.replace(" ", "-")


def build_toc(lines):
    seen, entries, in_code, in_toc = Counter(), [], False, False
    for line in lines:
        if line.strip() == START:
            in_toc = True
        if in_toc:
            if line.strip() == END:
                in_toc = False
            continue
        if line.startswith("```"):
            in_code = not in_code
        m = None if in_code else HEADING.match(line)
        if not m:
            continue
        text = m.group(2)
        s = slug(text)
        n = seen[s]
        seen[s] += 1
        anchor = s if n == 0 else f"{s}-{n}"
        if len(m.group(1)) in (2, 3):
            parsed = parse_date(text)
            if parsed:
                date, time, rest = parsed
                entries.append((date, time, clean_title(rest) or text, anchor))
    out = [START, "", "**Contents** (entries in file order, grouped by day; the heading time is when it was filed or posted)", ""]
    current = None
    for date, time, title, anchor in entries:
        if date != current:
            current = date
            d = datetime.date.fromisoformat(date)
            out += ["", f"**{d.strftime('%a')} {d.day} {d.strftime('%b')}**", ""]
        out.append(f"- {time + ' · ' if time else ''}[{title}](#{anchor})")
    out += ["", END]
    return out, len(entries)


def rebuild(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    trailing_newline = bool(lines) and lines[-1] == ""
    if trailing_newline:
        lines.pop()
    toc, count = build_toc(lines)
    if START in lines and END in lines:
        a, b = lines.index(START), lines.index(END)
        lines[a : b + 1] = toc
    else:
        lines[1:1] = [""] + toc
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + ("\n" if trailing_newline else ""))
    print(f"{path}: {count} entries in the contents list")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: diary_toc.py diary/YYYY-MM.md [...]")
    for p in sys.argv[1:]:
        rebuild(p)
