"""Render guide.md -> a tabbed single page (guide_template.html -> _site/guide/index.html).

Pure standard library. Called from build.py.
"""
import hashlib
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent


class GuideError(Exception):
    pass


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "section"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def inline(s):
    s = esc(s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def code_block(text, lang=""):
    return ('<div class="code"><button class="copy" type="button">Copy</button>'
            f'<pre><code>{esc(text)}</code></pre></div>')


def render_blocks(lines):
    """Render body lines (no tab/sub-tab headings) to HTML."""
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            if i >= n:
                raise GuideError("Unclosed ``` code fence")
            i += 1
            out.append(code_block("\n".join(buf)))
            continue
        if line.startswith("@include "):
            path = ROOT / line[len("@include "):].strip()
            if not path.is_file():
                raise GuideError(f"@include file not found: {path.name}")
            out.append(code_block(path.read_text(encoding="utf-8").rstrip("\n")))
            i += 1
            continue
        m = re.match(r"(#{2,3}) (.+)", line)
        if m:
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if line.startswith(">"):
            buf = []
            while i < n and lines[i].startswith(">"):
                buf.append(lines[i][1:].strip())
                i += 1
            out.append('<div class="callout">' + inline(" ".join(buf)) + "</div>")
            continue
        if re.match(r"- ", line):
            buf = []
            while i < n and lines[i].startswith("- "):
                buf.append(lines[i][2:])
                i += 1
            out.append(render_list(buf))
            continue
        buf = []
        while i < n and lines[i].strip() and not re.match(r"(```|- |>|@include |#{2,3} )", lines[i]):
            buf.append(lines[i])
            i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


def render_list(items):
    checks = all(re.match(r"\[[ x]\] ", t) for t in items)
    lis = []
    for t in items:
        if checks:
            text = t[4:]
            cid = hashlib.md5(text.encode()).hexdigest()[:8]
            lis.append(f'<li class="chk"><label><input type="checkbox" data-id="{cid}"> '
                       f'<span>{inline(text)}</span></label></li>')
            continue
        m = re.match(r"(Say|Do): (.*)", t)
        if m:
            kind = m.group(1).lower()
            lis.append(f'<li class="{kind}"><span class="chip">{m.group(1)}</span>'
                       f'<span class="txt">{inline(m.group(2))}</span></li>')
        else:
            lis.append(f"<li>{inline(t)}</li>")
    cls = ' class="checks"' if checks else ""
    return f"<ul{cls}>" + "".join(lis) + "</ul>"


def parse(md):
    md = re.sub(r"\A\s*<!--.*?-->", "", md, flags=re.S)
    tabs, cur, in_fence = [], None, False
    for line in md.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
        m = None if in_fence else re.match(r"# (.+)", line)
        if m:
            title = m.group(1).strip()
            sub = title.endswith("{subtabs}")
            title = title.replace("{subtabs}", "").strip()
            cur = {"title": title, "id": slug(title), "sub": sub, "lines": []}
            tabs.append(cur)
        elif cur is not None:
            cur["lines"].append(line)
    if not tabs:
        raise GuideError("guide.md has no '# Tab' headings")
    return tabs


def split_subtabs(lines):
    subs, cur, in_fence = [], None, False
    for line in lines:
        if line.startswith("```"):
            in_fence = not in_fence
        m = None if in_fence else re.match(r"## (.+)", line)
        if m:
            cur = {"title": m.group(1).strip(), "id": slug(m.group(1)), "lines": []}
            subs.append(cur)
        elif cur is not None:
            cur["lines"].append(line)
    return subs


def render(md):
    tabs = parse(md)
    nav, panels = [], []
    for t in tabs:
        nav.append(f'<button class="tab" data-tab="{t["id"]}" type="button">{esc(t["title"])}</button>')
        if t["sub"]:
            subs = split_subtabs(t["lines"])
            if not subs:
                raise GuideError(f"Tab '{t['title']}' has {{subtabs}} but no '## ' headings")
            pills = "".join(
                f'<button class="pill" data-sub="{s["id"]}" type="button">{esc(s["title"])}</button>' for s in subs)
            bodies = "".join(
                f'<div class="sub" data-sub="{s["id"]}">{render_blocks(s["lines"])}</div>' for s in subs)
            panels.append(f'<section class="panel" data-tab="{t["id"]}" data-first="{subs[0]["id"]}">'
                          f'<div class="pills">{pills}</div>{bodies}</section>')
        else:
            panels.append(f'<section class="panel" data-tab="{t["id"]}">{render_blocks(t["lines"])}</section>')
    return "".join(nav), "\n".join(panels), tabs[0]["id"]


def build(out_dir):
    md = (ROOT / "guide.md").read_text(encoding="utf-8")
    nav, panels, first = render(md)
    tpl = (ROOT / "guide_template.html").read_text(encoding="utf-8")
    page = tpl.replace("%%NAV%%", nav).replace("%%PANELS%%", panels).replace("%%FIRST%%", first)
    dest = pathlib.Path(out_dir) / "guide"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "index.html").write_text(page, encoding="utf-8")
    return dest / "index.html"
