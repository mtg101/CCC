"""Build the short-link site from SHORT_LINKS.md.

Each row of the table becomes:
- <out>/<name>/index.html: the handout itself, turned from Markdown into a web
  page. Every link opens in a new tab, so students never lose the handout by
  clicking a tutorial, and leaving the page (back button, closing the tab) asks
  "are you sure?" first.
- <out>/<name>/tv/index.html: for the classroom TV: the row's course, title and
  summary (what we're doing this week), the short link in giant letters
  for assistants to copy, and its QR code, for phones (families at pickup).

The handout's page has the QR code too, small in its top corner: click it and
it fills the screen, for a phone to scan from a laptop.

Pages a handout links to that have no short link of their own (a course's
course README, a guide) are built too, at <out>/p/<their path>.html, along with
any pictures. Links from those go on to GitHub. Links between handouts go to
each other's pages here.

Web pages in STATIC are copied onto the site as they are: <out>/code/ is the
take-your-code-home page (Microbit/tools/take_home/).

Table rows: | short name | page | course | title | summary |. Course, title and
summary can be left empty. Fails (so the workflow goes red) if a row's file
doesn't exist, a name is used twice or has odd characters, or a page links to
a file that doesn't exist.

Needs markdown-it-py and segno, for the QR codes (see requirements.txt next to this file).
Usage: python build_short_links.py [out_dir]   (default: _site)
"""
import html
import posixpath
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import segno
from markdown_it import MarkdownIt
from markdown_it.token import Token
from mdit_py_plugins.anchors import anchors_plugin

REPO = Path(__file__).resolve().parents[2]
BLOB = "https://github.com/mtg101/CCC/blob/main/"
TREE = "https://github.com/mtg101/CCC/tree/main/"
HOME = "https://github.com/mtg101/CCC"
SHORT = "mtg101.github.io/CCC/"
NAME_OK = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
EXTRA = "p"  # folder for pages without a short link, so never a short name
# Web pages copied onto the site as they are, at SHORT + their name (so never a short name either). A file is a path
# in the folder, or (its name on the site, its path in the repo) for one from elsewhere.
STATIC = {"code": ("Microbit/tools/take_home", [  # take your code home
    "index.html", "pack.js", "lib/qrcode.js",
    ("hackers.hex", "Microbit/2 - Microbits - Microbit to Pico/drivers/hackers.hex"),  # for micro:bit to Pico code at home
])}
SERVED = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".hex"}  # copied onto the site (.hex: starter projects to download)

REDIRECT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta http-equiv="refresh" content="0; url={url}">
<link rel="canonical" href="{url}">
<script>location.replace({js_url});</script>
</head>
<body>
<p>Going to <a href="{url}">{title}</a>...</p>
</body>
</html>
"""

# A handout. Built for the school's small laptop screens: compact headings and spacing,
# a comfortable reading width, wiring diagrams as wide as the text (click one to open it
# full size in a new tab, for reading hole numbers), and tables that scroll rather than squash. Soft colours rather than glaring white, and a dark version
# when the laptop is set to dark mode.
# The script asks "are you sure?" before leaving the page: browsers only show it once
# the page has been clicked or tapped, and write their own message.
HANDOUT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<style>
:root {{ --bg: #f3f1ec; --text: #24292f; --muted: #5b636d; --link: #0b5cc2;
        --line: #d6d2c8; --code: #e6e2d8; --panel: #ebe8e0; }}
@media (prefers-color-scheme: dark) {{
  :root {{ --bg: #1e2227; --text: #d5d9de; --muted: #9aa3ad; --link: #74b4ff;
          --line: #3a4048; --code: #2d333b; --panel: #262b31; }}
}}
html {{ background: var(--bg); }}
body {{ font-family: "Segoe UI", -apple-system, Helvetica, Arial, sans-serif;
       font-size: clamp(15px, 1.1vw + 9px, 18px); line-height: 1.5;
       color: var(--text); background: var(--bg); margin: 0; }}
main {{ max-width: 46em; margin: 0 auto; padding: .6em 1.2em 2em; }}
h1 {{ font-size: 1.15em; font-weight: 600; color: var(--muted); margin: .4em 0 0; }}
h2 {{ font-size: 1.45em; margin: .2em 0 .5em; padding-bottom: .2em; border-bottom: 1px solid var(--line); }}
h3 {{ font-size: 1.2em; margin: 1.1em 0 .4em; }}
h4 {{ font-size: 1.05em; margin: 1em 0 .3em; }}
h1, h2, h3, h4 {{ line-height: 1.25; }}
h1 + h2 {{ margin-top: .1em; }}
p, ul, ol, table, pre, blockquote {{ margin: .5em 0; }}
ul, ol {{ padding-left: 1.4em; }}
li {{ margin: .15em 0; }}
li > ul, li > ol {{ margin: .15em 0; }}
a {{ color: var(--link); text-underline-offset: 2px; }}
code {{ font-family: Consolas, Menlo, monospace; font-size: 88%; background: var(--code);
       padding: .1em .3em; border-radius: 4px; }}
pre {{ background: var(--panel); padding: .7em 1em; border-radius: 6px; overflow: auto; }}
pre code {{ background: none; padding: 0; }}
table {{ border-collapse: collapse; display: block; overflow-x: auto; max-width: 100%; }}
th, td {{ border: 1px solid var(--line); padding: .3em .6em; vertical-align: top; }}
th {{ background: var(--panel); text-align: left; }}
img {{ max-width: 100%; height: auto; display: block; margin: .6em auto; border-radius: 6px; }}
a.picture {{ display: block; cursor: zoom-in; }}
blockquote {{ padding: .1em 1em; color: var(--muted); border-left: .25em solid var(--line); }}
hr {{ border: 0; border-top: 1px solid var(--line); margin: 1.2em 0; }}
footer {{ margin-top: 2em; font-size: 85%; color: var(--muted); }}
#qr {{ float: right; width: 7.5em; margin: .3em 0 .6em 1em; padding: 0; border: 0; background: none;
      font: inherit; font-size: 75%; line-height: 1.25; color: var(--muted); text-align: center; cursor: zoom-in; }}
#qr svg {{ display: block; width: 100%; height: auto; border-radius: 6px; margin-bottom: .2em; }}
#qr.big {{ position: fixed; inset: 0; z-index: 9; float: none; width: auto; margin: 0; background: var(--bg);
          font-size: 130%; color: var(--text); cursor: zoom-out;
          display: flex; flex-direction: column; align-items: center; justify-content: center; }}
#qr.big svg {{ width: min(80vw, 75vh); margin-bottom: .6em; }}
@media print {{ #qr {{ cursor: auto; }} }}
@media (prefers-color-scheme: dark) {{
  img {{ filter: brightness(.9); }}
}}
</style>
</head>
<body>
<main>
{qr}{body}
<footer><a href="{github}" target="_blank" rel="noopener">This page on GitHub</a></footer>
</main>
<script>
window.addEventListener('beforeunload', function (e) {{
  e.preventDefault();
  e.returnValue = '';
}});
var qr = document.getElementById('qr');
if (qr) qr.addEventListener('click', function () {{
  var big = qr.classList.toggle('big');
  qr.title = big ? 'Click to make it small again' : 'Click to make it fill the screen';
}});
</script>
</body>
</html>
"""

# Monospace link so 1 and l, 0 and O look different. The script sizes the link
# to fill the screen's width; the CSS sizes are the fallback if scripts are off.
TV_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{link}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
html, body {{ height: 100%; margin: 0; background: #fff; color: #000; }}
body {{ display: flex; flex-direction: column; align-items: center; justify-content: center;
       font-family: sans-serif; text-align: center; }}
#course {{ font-size: 3vw; color: #555; margin: 0 4vw 1vh; }}
#title {{ font-weight: bold; font-size: 5vw; margin: 0 4vw; }}
#summary {{ font-size: 2.6vw; color: #333; max-width: 85vw; margin: 2vh 0 0; line-height: 1.3; }}
#link {{ font-family: "DejaVu Sans Mono", Consolas, Menlo, monospace; font-weight: bold;
        font-size: 5.5vw; white-space: nowrap; margin-top: 4vh; }}
#qr {{ display: flex; align-items: center; justify-content: center; gap: 2.5vw; margin-top: 3vh;
      font-size: 2.6vw; color: #333; text-align: left; line-height: 1.3; }}
#qr svg {{ height: 30vh; width: 30vh; flex: none; }}
</style>
</head>
<body>
{top}<div id="link">{link}</div>
<div id="qr">{qr}<span>On a phone?<br>Scan this with its camera.</span></div>
<script>
function fit() {{
  var el = document.getElementById('link');
  el.style.fontSize = '100px';
  el.style.fontSize = Math.min(100 * window.innerWidth * 0.94 / el.scrollWidth,
                               window.innerHeight * 0.2) + 'px';
}}
window.addEventListener('resize', fit);
fit();
</script>
</body>
</html>
"""

MD = MarkdownIt("gfm-like", {"linkify": True, "html": True}).use(anchors_plugin, max_level=6)


def read_links():
    links, errors = {}, []
    text = (REPO / "SHORT_LINKS.md").read_text(encoding="utf-8")
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.strip().startswith("|") or len(cells) not in (2, 5):
            continue
        name, page = cells[:2]
        course, title, summary = cells[2:] if len(cells) == 5 else ("", "", "")
        if name.lower() == "short name" or set(name) <= set("-: "):
            continue  # header and divider rows
        if not NAME_OK.match(name) or name == EXTRA or name in STATIC:
            errors.append(f"{name!r}: use lower-case letters, numbers and dashes only "
                          f"(and not {', '.join(repr(n) for n in [EXTRA, *STATIC])}, which the site uses)")
        elif name in links:
            errors.append(f"{name!r} is in the table twice")
        elif not (REPO / page).is_file():
            errors.append(f"{name!r}: no such file {page!r}")
        else:
            links[name] = (page, course, title, summary)
    return links, errors


def redirect(title, url):
    return REDIRECT.format(title=html.escape(title), url=html.escape(url, quote=True),
                           js_url=repr(url))


def qr_svg(url):
    """A web address as a QR code: an SVG to put straight into a page. Black on white whatever the page's
    colours, with the white edge scanners need."""
    return segno.make(url, error="m", micro=False).svg_inline(
        border=4, dark="#000", light="#fff", omitsize=True,
        title="QR code for " + url.removeprefix("https://"))


def tv_top(course, title, summary):
    top = f'<div id="course">{html.escape(course)}</div>\n' if course else ""
    top += f'<div id="title">{html.escape(title)}</div>\n' if title else ""
    return top + (f'<p id="summary">{html.escape(summary)}</p>\n' if summary else "")


def walk(tokens):
    for tok in tokens:
        yield tok
        if tok.children:
            yield from walk(tok.children)


def picture_links(children):
    """Wrap each picture that isn't already a link in a link to itself."""
    out, depth = [], 0
    for tok in children:
        depth += tok.type == "link_open"
        depth -= tok.type == "link_close"
        if tok.type == "image" and depth == 0:
            link = Token("link_open", "a", 1)
            link.attrs = {"href": tok.attrGet("src"), "target": "_blank", "rel": "noopener",
                          "class": "picture", "title": "Open the picture full size"}
            out += [link, tok, Token("link_close", "a", -1)]
        else:
            out.append(tok)
    return out


def local_target(href, page):
    """The repo path and #fragment a relative link points at, or None if it's not local."""
    parts = urlsplit(href)
    if parts.scheme or parts.netloc or not parts.path:
        return None
    path = posixpath.normpath(posixpath.join(posixpath.dirname(page), unquote(parts.path)))
    return path, ("#" + parts.fragment if parts.fragment else "")


class Site:
    def __init__(self, out, links):
        self.out = out
        self.short = {page: name for name, (page, *_) in links.items()}
        self.extra = set()  # pages without a short link that a handout links to
        self.errors = []

    def url_of(self, path):
        """Where a repo file ends up on the site, from the site's top folder."""
        if path in self.short:
            return self.short[path] + "/"
        if path in self.extra:
            return f"{EXTRA}/{path[:-3]}.html"
        return f"{EXTRA}/{path}"  # a picture

    def linked_pages(self, page):
        """The .md files a page links to."""
        tokens = MD.parse((REPO / page).read_text(encoding="utf-8"))
        for tok in walk(tokens):
            target = tok.attrGet("href") if tok.type == "link_open" else None
            local = target and local_target(target, page)
            if local and local[0].endswith(".md") and (REPO / local[0]).is_file():
                yield local[0]

    def render(self, page, out_file, title="", short=""):
        """Build a page. short: its short link's address, for a QR code in its top corner."""
        here = posixpath.dirname(out_file.relative_to(self.out).as_posix())
        tokens = MD.parse((REPO / page).read_text(encoding="utf-8"))
        for tok in walk(tokens):
            if tok.type == "link_open":
                tok.attrSet("href", self.fix(tok.attrGet("href") or "", page, here))
                if not tok.attrGet("href").startswith("#"):
                    tok.attrSet("target", "_blank")
                    tok.attrSet("rel", "noopener")
            elif tok.type == "image":
                tok.attrSet("src", self.fix(tok.attrGet("src") or "", page, here))
        for tok in walk(tokens):  # every picture opens full size in a new tab
            if tok.type == "inline" and tok.children:
                tok.children = picture_links(tok.children)
        for i, tok in enumerate(tokens):  # no title given: the first heading, for the browser tab
            if not title and tok.type == "heading_open":
                title = tokens[i + 1].content
        title = title or page
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text(HANDOUT.format(title=html.escape(title), body=MD.renderer.render(
            tokens, MD.options, {}), github=html.escape(BLOB + quote(page), quote=True),
            qr=short and '<button id="qr" type="button" title="Click to make it fill the screen">'
                         f'{qr_svg(short)}This page on a phone: scan me</button>\n'),
            encoding="utf-8")

    def fix(self, href, page, here):
        """Point a link or picture somewhere that works on the site."""
        if href.startswith("http://mtg101.github.io/"):
            return "https://" + href[len("http://"):]  # a short link typed without https://
        local = local_target(href, page)
        if local is None:
            return href  # another website, or a #heading on this page
        path, fragment = local
        file = REPO / path
        if not file.exists():
            self.errors.append(f"{page} links to {href!r}, which doesn't exist")
            return href
        if file.is_dir():
            return TREE + quote(path)
        if path in self.short or path in self.extra:
            pass
        elif file.suffix.lower() in SERVED:
            copy = self.out / EXTRA / path
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, copy)
        else:
            return BLOB + quote(path) + fragment  # assistants' pages, code: on GitHub
        url = self.url_of(path)
        rel = posixpath.relpath(url, here or ".") + ("/" if url.endswith("/") else "")
        return quote(rel) + fragment


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
    links, errors = read_links()
    if errors:
        sys.exit("SHORT_LINKS.md has problems:\n- " + "\n- ".join(errors))
    if not links:
        sys.exit("SHORT_LINKS.md has no links in its table")
    out.mkdir(parents=True, exist_ok=True)
    site = Site(out, links)
    for page, *_ in links.values():
        site.extra.update(p for p in site.linked_pages(page) if p not in site.short)
    (out / "index.html").write_text(redirect("Catford Coding Club", HOME), encoding="utf-8")
    for name, (path, course, title, summary) in links.items():
        site.render(path, out / name / "index.html", title, short="https://" + SHORT + name)
        (out / name / "tv").mkdir(exist_ok=True)
        (out / name / "tv" / "index.html").write_text(
            TV_PAGE.format(link=html.escape(SHORT + name), top=tv_top(course, title, summary),
                           qr=qr_svg("https://" + SHORT + name)),
            encoding="utf-8")
        print(f"{name} -> {path}")
    for name, (folder, files) in STATIC.items():
        for file in files:
            file, source = file if isinstance(file, tuple) else (file, f"{folder}/{file}")
            (out / name / file).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / source, out / name / file)
        print(f"{name}/ <- {folder} (copied as it is)")
    for path in sorted(site.extra):
        site.render(path, out / EXTRA / (path[:-3] + ".html"))
        print(f"{EXTRA}/{path[:-3]}.html (linked from a handout)")
    if site.errors:
        sys.exit("Broken links:\n- " + "\n- ".join(site.errors))


if __name__ == "__main__":
    main()
