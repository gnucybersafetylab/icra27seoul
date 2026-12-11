#!/usr/bin/env python3
"""Validate generated deployment artifacts, language links and local assets."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import hashlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://icra27seoul.roboracer.or.kr/"

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.switches, self.ids = [], [], set()
        self.h1 = 0
        self.lang = self.canonical = self.og_image = None
        self.alternates = {}
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang")
        if tag == "h1": self.h1 += 1
        if "id" in a:
            assert a["id"] not in self.ids, "Duplicate element ID"
            self.ids.add(a["id"])
        if tag == "a" and "hreflang" in a: self.switches.append(a)
        if tag == "link" and a.get("rel") == "canonical": self.canonical = a["href"]
        if tag == "link" and a.get("rel") == "alternate": self.alternates[a["hreflang"]] = a["href"]
        if tag == "meta" and a.get("property") == "og:image": self.og_image = a["content"]
        for key in ("href", "src"):
            if key in a: self.refs.append(a[key])

def resolve(file, value):
    target = (file.parent / unquote(value)).resolve() if value else file
    return target / "index.html" if target.is_dir() else target

def check():
    files = sorted(ROOT.glob("*.html")) + sorted((ROOT / "en").glob("*.html"))
    assert len(files) == 14, "Expected seven pages in each language"
    before = {f: hashlib.sha256(f.read_bytes()).digest() for f in files + [ROOT / "sitemap.xml"]}
    subprocess.run([sys.executable, str(ROOT / "tools/build_site.py")], check=True)
    assert before == {f: hashlib.sha256(f.read_bytes()).digest() for f in before}, "Generated artifacts are stale"
    pages = {}
    for file in files:
        page = Page()
        content = file.read_text()
        page.feed(content)
        assert page.h1 == 1, file
        assert page.lang == ("en" if file.parent.name == "en" else "ko"), file
        assert len(page.switches) == 1, file
        assert not re.search(r"PNU|HYUNSONG|BEXCO|Busan|부산", content), "Copied PNU event data"
        assert page.og_image == DOMAIN + "assets/hero-seoul.png", file
        rel = file.relative_to(ROOT).as_posix()
        rel = rel[:-10] if rel.endswith("index.html") else rel
        assert page.canonical == DOMAIN + rel, (file, page.canonical)
        assert set(page.alternates) == {"ko", "en", "x-default"}
        pages[file] = page
    count = 0
    for file, page in pages.items():
        for ref in page.refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc: continue
            target = resolve(file, url.path)
            assert target.is_relative_to(ROOT), "Link escapes site root"
            assert target.is_file(), (file.name, ref)
            if url.fragment and target in pages: assert url.fragment in pages[target].ids, (file.name, ref)
            count += 1
        other = resolve(file, page.switches[0]["href"])
        assert other in pages and pages[other].lang != page.lang, file
        assert resolve(other, pages[other].switches[0]["href"]) == file, file
        expected_other = other.relative_to(ROOT).as_posix()
        if expected_other.endswith("index.html"): expected_other = expected_other[:-10]
        assert page.alternates[pages[other].lang] == DOMAIN + expected_other, file
    for url in re.findall(r"url\([\"\x27]?([^\"\x27)]+)", (ROOT / "assets/site.css").read_text()):
        assert (ROOT / "assets" / url).is_file(), url
    sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
    assert len(sitemap) == 14
    assert (ROOT / "CNAME").read_text().strip() == "icra27seoul.roboracer.or.kr"
    print(f"PASS: 14 pages, {count} local links/assets/fragments, language round trips, canonical/hreflang, shared social image, deterministic generation and sitemap.")

if __name__ == "__main__":
    check()
