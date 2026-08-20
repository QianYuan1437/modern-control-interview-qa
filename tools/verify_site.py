from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.extend(value for key, value in attrs if key == "href")


root = Path(__file__).resolve().parents[1] / "docs"
pages = list(root.rglob("*.html"))
missing: list[tuple[Path, str]] = []
for page in pages:
    parser = Links()
    parser.feed(page.read_text(encoding="utf-8"))
    for href in parser.hrefs:
        if not href or href.startswith(("http:", "https:", "#", "mailto:", "javascript:")):
            continue
        target = page.parent / unquote(href.split("#", 1)[0])
        if not target.exists():
            missing.append((page.relative_to(root), href))

assert len(pages) == 19, f"expected 19 HTML pages, got {len(pages)}"
assert not missing, f"missing local links: {missing}"
assert "现代控制理论" in (root / "index.html").read_text(encoding="utf-8")
for number in range(1, 8):
    text = (root / "stages" / f"stage-{number:02d}.html").read_text(encoding="utf-8")
    assert text.count("<h2") == 10, f"stage {number:02d} does not contain 10 questions"
    assert "&lt;span class=&quot;seq&quot;&gt;" not in text, f"stage {number:02d} leaks badge markup into TOC"
    assert "顺序 01" in text, f"stage {number:02d} lacks a plain-text ordered TOC label"

print(f"OK: {len(pages)} HTML pages; all local links resolve; stage question counts pass.")
