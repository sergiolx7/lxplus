from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

class Portal(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.assets = []
        self.lang = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if "id" in a:
            assert a["id"] not in self.ids, f"Duplicate id: {a['id']}"
            self.ids.add(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag in ("script", "img", "link"):
            for key in ("src", "href"):
                if key in a:
                    self.assets.append(a[key])

html = Path("index.html").read_text(encoding="utf-8")
parser = Portal()
parser.feed(html)
assert parser.lang == "pt-BR"
assert "<title>LX Group Apps" in html
assert 'name="viewport"' in html
assert {"inicio", "apps", "recursos", "instalacao", "vip", "faq", "privacidade"} <= parser.ids
assert "Download em preparação" in html
for link in parser.links:
    if link.startswith("#"):
        assert link[1:] in parser.ids, f"Broken anchor: {link}"
    else:
        assert urlsplit(link).scheme == "https", f"Unexpected link: {link}"
for asset in parser.assets:
    assert asset.startswith("data:image/"), f"Unexpected external dependency: {asset}"
print("LX Group Apps: static portal validated")
