#!/usr/bin/env python3
"""Turn the syllabus Markdown into the course web page.

You don't need to run this yourself: GitHub runs it every time you push.
To preview on your own computer (optional): pip install markdown, then
    python3 build.py
and open _site/index.html in a browser.

How the Markdown becomes the page
  ---                      optional settings block at the very top;
  short title: ...         "short title" is the label at the top left of the bar;
  meets: / room: /         course details shown under the title, with icons
  instructor: / email: /
  office hours:
  ---
  # Title                  first top-level heading = the page title
  (lines under the title)  the small subtitle under it
  # Section name           every other top-level heading = a section,
                           with its own link in the top bar
  ## Unit II — Truth       inside a section: a unit divider
  ## Wk 5 - Feb 9, 2027    inside a section: a week ("Wk/Week/Exam ... - date");
  **Week title**           the first bold line under it is the week's title
  ## Anything else         an ordinary sub-heading
A section that contains weeks starts with an "at a glance" list of them,
and each week ends with links to the previous and next week. A sidebar follows
the reader down the schedule with every week, its date and what is due.
  Due: First essay         inside a week: a deadline, shown in the week and in the
  Due Feb 19: First essay  sidebar (add a day if it is not the day of class)
"""
import hashlib
import html
import re
import shutil
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "Syllabus_v2.md"   # the syllabus file to publish
OUT = HERE / "_site"

UNIT_RE = re.compile(r"^Unit\s+(\S+)\s*[—–-]\s*(.+)$")
WEEK_RE = re.compile(r"^((?:Wk|Week|Exam|Final)\b.*?)\s+[-–—]\s+(.+)$", re.I)


LIST_ITEM = re.compile(r"^\s{0,3}(?:[-*+]|\d+[.)])\s+")


def loosen_lists(text):
    """Allow a list to start right under a line of text (as on GitHub)."""
    out, prev = [], ""
    for line in text.splitlines():
        if LIST_ITEM.match(line) and prev.strip() and not LIST_ITEM.match(prev) and not prev.startswith((" ", "\t")):
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def md(text):
    return markdown.markdown(loosen_lists(text), extensions=["smarty", "tables", "sane_lists"])


def slug(text, used):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"
    base, n = s, 2
    while s in used:
        s, n = f"{base}-{n}", n + 1
    used.add(s)
    return s


def split_on(text, level):
    """Split Markdown into (heading, body) chunks at headings of one level."""
    marker = "#" * level + " "
    chunks, head, buf = [], None, []
    in_code = False
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if not in_code and line.startswith(marker):
            chunks.append((head, "\n".join(buf)))
            head, buf = line[len(marker):].strip(), []
        else:
            buf.append(line)
    chunks.append((head, "\n".join(buf)))
    return chunks


def short_date(d):
    return re.sub(r",?\s*\d{4}$", "", d)


def label_text(label):
    m = re.match(r"^Wk\s*(\d+)$", label, re.I)
    return f"Week {m.group(1)}" if m else label


LABEL_LINE = re.compile(r"^\*[^*\s][^*]*\*\s*$")
EMPTY_BULLET = re.compile(r"^\s*[-*+]\s*$")


def separate_labels(text):
    """Give each label line (a line that is all *italic*) a paragraph of its own,
    whether or not there is a blank line around it, and drop empty bullets."""
    out = []
    for line in text.splitlines():
        if EMPTY_BULLET.match(line):
            continue
        out += ["", line.strip(), ""] if LABEL_LINE.match(line) else [line]
    return "\n".join(out)


# A deadline: a line of its own in a week, "Due: First essay" or "Due Feb 19: First essay".
DUE_LINE = re.compile(r"^\**Due(?:\s+([^:*]+?))?\s*:\**\s*(.+?)\s*$", re.M)


def timeline_notes(title, body):
    """Short notes shown under a week in the schedule sidebar."""
    notes = []
    if re.search(r"no class", title, re.I):
        notes.append(("off", "No class"))
    if re.search(r"^\*Exercise[^*]*\*\s*$", body, flags=re.M | re.I):
        notes.append(("ex", "Exercise due"))
    for day, what in DUE_LINE.findall(body):
        what = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", what).replace("*", "").rstrip(".")
        notes.append(("due", f"{what} due" + (f" {day}" if day else "")))
    return notes


def week_body(body):
    """Pull out the bold title line; turn every label line into the same small heading."""
    m = re.search(r"^\*\*(.+?)\*\*(.*)$", body, flags=re.M)
    title, rest = "", body
    if m:
        title = m.group(1).strip()
        extra = m.group(2).strip()
        rest = (extra + "\n" if extra else "") + body[m.end():]
    due = "".join(
        f'<p class="due"><span>Due{" " + html.escape(day) if day else ""}</span> {re.sub("^<p>|</p>$", "", md(what))}</p>'
        for day, what in DUE_LINE.findall(rest))
    h = due + md(separate_labels(DUE_LINE.sub("", rest)))
    h = re.sub(r"<p><em>([^<]*)</em></p>", r"<h4>\1</h4>", h)
    h = re.sub(r"(<h4>Additional[^<]*</h4>\s*)<ul>", r'\1<ul class="extra">', h)
    return title, h


def build_section(name, body, used):
    sid = slug(name, used)
    parts = split_on(body, 2)
    intro = md(parts[0][1])
    weeks, blocks = [], []
    for head, text in parts[1:]:
        u = UNIT_RE.match(head)
        w = WEEK_RE.match(head)
        if u:
            blocks.append(("unit", u.group(1), u.group(2).strip()))
        elif w:
            title, h = week_body(text)
            wk = {"label": label_text(w.group(1).strip()), "date": w.group(2).strip(),
                  "title": title, "html": h, "id": slug(w.group(1), used),
                  "notes": timeline_notes(title, text)}
            m = re.search(r"\d+", wk["label"])
            wk["num"] = m.group(0) if m else "–"
            weeks.append(wk)
            blocks.append(("week", wk))
        else:
            blocks.append(("sub", head, md(text)))

    out = [f'<section class="sec" id="{sid}"><h2 class="sec-title">{html.escape(name)}</h2>{intro}']
    if weeks:
        # "at a glance" list, grouped by unit
        groups, cur = [], ["", []]
        for b in blocks:
            if b[0] == "unit":
                if cur[1] or cur[0]:
                    groups.append(cur)
                cur = [f"{b[1]} · {b[2]}", []]
            elif b[0] == "week":
                cur[1].append(b[1])
        groups.append(cur)
        g = []
        for gname, ws in groups:
            if not ws:
                continue
            items = "".join(
                f'<li><a href="#{w["id"]}"><span class="n">{w["num"]}</span>'
                f'<span class="t">{html.escape(w["title"] or w["label"])}</span>'
                f'<span class="d">{html.escape(short_date(w["date"]))}</span></a></li>'
                for w in ws)
            head = f"<h3>{html.escape(gname)}</h3>" if gname else ""
            g.append(f'<div class="glance-group">{head}<ul>{items}</ul></div>')
        out.append(f'<nav class="glance" aria-label="Weeks at a glance">{"".join(g)}</nav>')

        # sidebar that follows you down the schedule: every week, its date and what is due
        rows = "".join(
            f'<li><a href="#{w["id"]}" title="{html.escape(w["title"])}">'
            f'<span class="w">{html.escape(w["label"])}</span><span class="d">{html.escape(short_date(w["date"]))}</span>'
            + "".join(f'<small class="{kind}">{html.escape(note)}</small>' for kind, note in w["notes"])
            + "</a></li>"
            for w in weeks)
        out.append('<div class="weeks"><aside class="side"><nav id="timeline" aria-label="Weeks and deadlines">'
                   f'<ul>{rows}</ul></nav></aside>'
                   '<button class="side-btn" id="side-btn" aria-expanded="false" aria-controls="timeline">Weeks</button>')

    for i, b in enumerate(blocks):
        if b[0] == "unit":
            nums = []
            for nb in blocks[i + 1:]:
                if nb[0] == "unit":
                    break
                if nb[0] == "week" and nb[1]["num"].isdigit():
                    nums.append(nb[1]["num"])
            rng = f"Weeks {nums[0]}–{nums[-1]}" if len(nums) > 1 else (f"Week {nums[0]}" if nums else "")
            out.append(f'<div class="unit"><span>Unit {html.escape(b[1])} — {html.escape(b[2])}</span><small>{rng}</small></div>')
        elif b[0] == "sub":
            out.append(f"<h3 class=\"sub\">{html.escape(b[1])}</h3>{b[2]}")
        else:
            w = b[1]
            k = weeks.index(w)
            prev = weeks[k - 1] if k > 0 else None
            nxt = weeks[k + 1] if k + 1 < len(weeks) else None
            pn = (
                '<nav class="pn">'
                + (f'<a href="#{prev["id"]}">← {html.escape(prev["label"])}</a>' if prev else "<span></span>")
                + f'<a class="up" href="#{sid}">All weeks ↑</a>'
                + (f'<a href="#{nxt["id"]}">{html.escape(nxt["label"])} →</a>' if nxt else "<span></span>")
                + "</nav>")
            out.append(
                f'<article class="wk" id="{w["id"]}">'
                f'<div class="meta"><span class="lab">{html.escape(w["label"])}</span>'
                f'<span class="date">{html.escape(w["date"])}</span></div>'
                f'<div class="body"><h3 class="wk-title">{html.escape(w["title"])}</h3>{w["html"]}{pn}</div>'
                "</article>")
    out.append("</div></section>" if weeks else "</section>")
    return sid, "".join(out)


# course details shown under the title, with a small icon each
# (any of these lines in the settings block; leave one out to hide it)
ICONS = {
    "meets": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "room": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "instructor": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    "email": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "office hours": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
}
LABELS = {"meets": "Meets", "room": "Room", "instructor": "Instructor", "email": "Email", "office hours": "Office hours"}


# Which details share a line, and which keep a visible label.
INFO_ROWS = [["meets", "room"], ["instructor", "email"], ["office hours"]]
SHOW_LABEL = {"instructor", "office hours"}


def info_list(settings):
    rows = []
    for keys in INFO_ROWS:
        items = []
        for key in keys:
            value = settings.get(key)
            if not value:
                continue
            text = html.escape(value)
            if key == "email" and "@" in value:
                text = f'<a href="mailto:{html.escape(value)}">{text}</a>'
            if key == "instructor" and settings.get("website"):
                text = f'<a href="{html.escape(settings["website"])}">{text}</a>'
            svg = (f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" '
                   f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[key]}</svg>')
            label = (f'<span class="k">{LABELS[key]}:</span> ' if key in SHOW_LABEL
                     else f'<span class="sr">{LABELS[key]}: </span>')
            items.append(f'<span class="item" title="{LABELS[key]}">{svg}{label}<span class="v">{text}</span></span>')
        if items:
            rows.append(f'<li>{"".join(items)}</li>')
    return f'<ul class="info">{"".join(rows)}</ul>' if rows else ""


def main():
    text = SOURCE.read_text(encoding="utf-8")
    # optional settings block at the very top of the file, e.g.
    #   ---
    #   short title: PHI 420/555 · Spring 2027
    #   ---
    settings = {}
    m = re.match(r"---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
    if m:
        for line in m.group(1).splitlines():
            key, sep, value = line.partition(":")
            if sep:
                settings[key.strip().lower()] = value.strip()
        text = text[m.end():]
    chunks = split_on(text, 1)
    used = set()
    title, subtitle = "Syllabus", ""
    sections, nav = [], []
    first = True
    for head, body in chunks:
        if head is None:
            continue
        if first:
            title, subtitle, first = head, md(body), False
            continue
        sid, h = build_section(head, body, used)
        sections.append(h)
        nav.append(f'<a href="#{sid}">{html.escape(head)}</a>')

    page = (HERE / "template.html").read_text(encoding="utf-8")
    # stamp the stylesheet link with a version, so browsers never use an old copy
    version = hashlib.md5((HERE / "style.css").read_bytes()).hexdigest()[:8]
    page = page.replace('href="style.css"', f'href="style.css?v={version}"')
    full = re.sub(r"\s*[—–-]\s*Syllabus.*$", "", title)
    main_title, _, tagline = full.partition(": ")
    brand = settings.get("short title") or main_title   # label at the top left of the bar
    page_info = info_list(settings)
    page = (page.replace("{{brand}}", html.escape(brand))
                .replace("{{title}}", html.escape(main_title))
                .replace("{{tagline}}", html.escape(tagline))
                .replace("{{info}}", page_info)
                .replace("{{subtitle}}", subtitle)
                .replace("{{nav}}", "".join(nav))
                .replace("{{content}}", "".join(sections)))
    emblem = HERE / "emblem.svg"   # the small logo in the top bar; delete the file to show none
    page = page.replace("{{emblem}}", emblem.read_text(encoding="utf-8") if emblem.exists() else "")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "index.html").write_text(page, encoding="utf-8")
    shutil.copy(HERE / "style.css", OUT / "style.css")
    (OUT / ".nojekyll").write_text("")
    build_extra_pages(settings, brand, version)
    print(f"Built {OUT / 'index.html'}: {len(nav)} sections")


EXTRA_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400..900&family=Space+Grotesk:wght@300..700&family=IBM+Plex+Mono:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&display=swap">
<link rel="stylesheet" href="../style.css?v={version}">
</head>
<body>
<header class="bar">
  <a class="brand" href="../index.html"><span class="logo" aria-hidden="true">{emblem}</span><span class="name">{brand}</span></a>
  <nav class="links" aria-label="Back"><a href="{back}">&larr; Back to the syllabus</a></nav>
</header>
<main>
<section class="sec"><h2 class="sec-title">{title}</h2>{body}</section>
</main>
</body>
</html>
"""


def build_extra_pages(settings, brand, version):
    """Turn each Markdown file in assignments/ into its own page.

    A file may start with a small settings block, e.g.
        ---
        week: Wk 3
        ---
    so that "Back to the syllabus" returns to that week. The first "# " heading
    is the page title. Other files in assignments/ (PDFs, images) are copied as they are.
    """
    src = HERE / "assignments"
    if not src.is_dir():
        return
    dest = OUT / "assignments"
    dest.mkdir()
    emblem = HERE / "emblem.svg"
    logo = emblem.read_text(encoding="utf-8") if emblem.exists() else ""
    for f in sorted(src.iterdir()):
        if f.name.startswith("."):
            continue
        if f.suffix.lower() != ".md":
            shutil.copy(f, dest / f.name)
            continue
        text = f.read_text(encoding="utf-8")
        meta = {}
        m = re.match(r"---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
        if m:
            for line in m.group(1).splitlines():
                k, sep, v = line.partition(":")
                if sep:
                    meta[k.strip().lower()] = v.strip()
            text = text[m.end():]
        title = f.stem
        h = re.search(r"^# (.+)$", text, flags=re.M)
        if h:
            title = h.group(1).strip()
            text = text[:h.start()] + text[h.end():]
        back = "../index.html"
        if meta.get("week"):
            back += "#" + re.sub(r"[^a-z0-9]+", "-", meta["week"].lower()).strip("-")
        page = EXTRA_PAGE.format(title=html.escape(title), version=version, emblem=logo,
                                 brand=html.escape(brand), back=back, body=md(text))
        (dest / (f.stem + ".html")).write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
