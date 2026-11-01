#!/usr/bin/env python3
"""Build dist/, the version of this site that gets published as a Claude artifact.

The artifact viewer blocks stylesheets and fonts from CDNs, so KaTeX's CSS and
fonts are downloaded and served alongside the pages. The KaTeX scripts can stay
on cdnjs. The root page gets a publish-time skeleton, so index.html loses its
own document tags and sets data-page from a script instead.
"""
import glob
import pathlib
import re
import shutil
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
KATEX = "https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9"


def fetch(url):
    with urllib.request.urlopen(url) as r:
        return r.read()


shutil.rmtree(DIST, ignore_errors=True)
(DIST / "assets/katex/fonts").mkdir(parents=True)
for f in ("style.css", "site.js"):
    shutil.copy(ROOT / "assets" / f, DIST / "assets" / f)

css = fetch(f"{KATEX}/katex.min.css").decode()
for name in sorted(set(re.findall(r"fonts/([\w-]+\.woff2)", css))):
    (DIST / "assets/katex/fonts" / name).write_bytes(fetch(f"{KATEX}/fonts/{name}"))
css = re.sub(r',url\(fonts/[^)]*\.(woff|ttf)\) format\("(woff|truetype)"\)', "", css)
(DIST / "assets/katex/katex.min.css").write_text(css)

for path in glob.glob(str(ROOT / "*.html")):
    name = pathlib.Path(path).name
    s = open(path).read().replace(f"{KATEX}/katex.min.css", "assets/katex/katex.min.css")
    if name == "index.html":
        title = re.search(r"<title>.*?</title>", s).group(0)
        links = "".join(re.findall(r"<link [^>]*>\n", s))
        body = s[s.index("<main>"):s.index("</body>")]
        s = f'{title}\n{links}<script>document.body.setAttribute("data-page","index");</script>\n{body}'
    (DIST / name).write_text(s)

print(f"built {DIST}")
