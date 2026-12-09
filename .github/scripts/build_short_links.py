"""Build the short-link site from SHORT_LINKS.md.

Each row of the table becomes <out>/<name>/index.html, a tiny page that jumps
straight to the file on GitHub, and <out>/<name>/tv/index.html for the
classroom TV: the row's course, title and summary (what we're doing this week),
and the short link in giant letters for assistants to copy.

Table rows: | short name | page | course | title | summary |. Course, title and
summary can be left empty. Fails (so the workflow goes red) if a row's
file doesn't exist, a name is used twice, or a name has odd characters.

Usage: python build_short_links.py [out_dir]   (default: _site)
"""
import html
import re
import sys
from pathlib import Path
from urllib.parse import quote

REPO = Path(__file__).resolve().parents[2]
BLOB = "https://github.com/mtg101/CCC/blob/main/"
HOME = "https://github.com/mtg101/CCC"
SHORT = "mtg101.github.io/CCC/"
NAME_OK = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

PAGE = """<!DOCTYPE html>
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
        font-size: 5.5vw; white-space: nowrap; margin-top: 8vh; }}
</style>
</head>
<body>
{top}<div id="link">{link}</div>
<script>
function fit() {{
  var el = document.getElementById('link');
  el.style.fontSize = '100px';
  el.style.fontSize = Math.min(100 * window.innerWidth * 0.94 / el.scrollWidth,
                               window.innerHeight * 0.3) + 'px';
}}
window.addEventListener('resize', fit);
fit();
</script>
</body>
</html>
"""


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
        if not NAME_OK.match(name):
            errors.append(f"{name!r}: use lower-case letters, numbers and dashes only")
        elif name in links:
            errors.append(f"{name!r} is in the table twice")
        elif not (REPO / page).is_file():
            errors.append(f"{name!r}: no such file {page!r}")
        else:
            links[name] = (page, course, title, summary)
    return links, errors


def page(title, url):
    return PAGE.format(title=html.escape(title), url=html.escape(url, quote=True),
                       js_url=repr(url))


def tv_top(course, title, summary):
    top = f'<div id="course">{html.escape(course)}</div>\n' if course else ""
    top += f'<div id="title">{html.escape(title)}</div>\n' if title else ""
    return top + (f'<p id="summary">{html.escape(summary)}</p>\n' if summary else "")


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
    links, errors = read_links()
    if errors:
        sys.exit("SHORT_LINKS.md has problems:\n- " + "\n- ".join(errors))
    if not links:
        sys.exit("SHORT_LINKS.md has no links in its table")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page("Catford Coding Club", HOME), encoding="utf-8")
    for name, (path, course, title, summary) in links.items():
        (out / name).mkdir(exist_ok=True)
        url = BLOB + quote(path)
        (out / name / "index.html").write_text(page(title or path, url), encoding="utf-8")
        (out / name / "tv").mkdir(exist_ok=True)
        (out / name / "tv" / "index.html").write_text(
            TV_PAGE.format(link=html.escape(SHORT + name), top=tv_top(course, title, summary)),
            encoding="utf-8")
        print(f"{name} -> {url}")


if __name__ == "__main__":
    main()
