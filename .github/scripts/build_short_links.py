"""Build the short-link site from SHORT_LINKS.md.

Each row of the table becomes <out>/<name>/index.html, a tiny page that jumps
straight to the file on GitHub. Fails (so the workflow goes red) if a row's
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


def read_links():
    links, errors = {}, []
    text = (REPO / "SHORT_LINKS.md").read_text(encoding="utf-8")
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.strip().startswith("|") or len(cells) != 2:
            continue
        name, page = cells
        if name.lower() == "short name" or set(name) <= set("-: "):
            continue  # header and divider rows
        if not NAME_OK.match(name):
            errors.append(f"{name!r}: use lower-case letters, numbers and dashes only")
        elif name in links:
            errors.append(f"{name!r} is in the table twice")
        elif not (REPO / page).is_file():
            errors.append(f"{name!r}: no such file {page!r}")
        else:
            links[name] = page
    return links, errors


def page(title, url):
    return PAGE.format(title=html.escape(title), url=html.escape(url, quote=True),
                       js_url=repr(url))


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
    links, errors = read_links()
    if errors:
        sys.exit("SHORT_LINKS.md has problems:\n- " + "\n- ".join(errors))
    if not links:
        sys.exit("SHORT_LINKS.md has no links in its table")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page("Catford Coding Club", HOME), encoding="utf-8")
    for name, path in links.items():
        (out / name).mkdir(exist_ok=True)
        url = BLOB + quote(path)
        (out / name / "index.html").write_text(page(path, url), encoding="utf-8")
        print(f"{name} -> {url}")


if __name__ == "__main__":
    main()
