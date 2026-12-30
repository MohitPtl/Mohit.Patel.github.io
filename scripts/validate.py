"""Check static site files, internal links, and required accessibility basics."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("index.html", "style.css", "script.js", "resume.pdf")
for filename in REQUIRED:
    path = ROOT / filename
    assert path.is_file() and path.stat().st_size > 0, f"Missing or empty: {filename}"

class Site(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.h1 = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            assert attrs["id"] not in self.ids, f"Duplicate ID: {attrs['id']}"
            self.ids.add(attrs["id"])
        self.h1 += tag == "h1"
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])

parser = Site()
html = (ROOT / "index.html").read_text(encoding="utf-8")
parser.feed(html)
assert parser.h1 == 1, "Expected one H1"
assert "Mohit" in html and 'lang="en"' in html
for link in parser.links:
    parsed = urlsplit(link)
    if parsed.scheme or parsed.netloc:
        continue
    if parsed.path:
        assert (ROOT / parsed.path).is_file(), f"Broken file link: {link}"
    elif parsed.fragment:
        assert parsed.fragment in parser.ids, f"Broken section link: {link}"
assert (ROOT / "resume.pdf").read_bytes().startswith(b"%PDF-"), "Invalid PDF header"
print("PASS: required files, local links, unique IDs, page heading, and PDF signature.")
