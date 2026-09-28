#!/usr/bin/env python3
"""Dependency-free checks for the bilingual static website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "index.html": "de",
    "en/index.html": "en",
    "notizen/monitoring.html": "de",
    "en/notes/monitoring.html": "en",
}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.errors = []
        self.links = []
        self.language = None
        self.h1 = 0
        self.switches = set()
        self.canonical = 0
        self.description = 0
        self.wordmarks = []
        self.main_nav_links = []
        self.in_main_nav = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "nav" and "site-nav" in attrs.get("class", "").split():
            self.in_main_nav = True
        if tag == "a":
            if "wordmark" in attrs.get("class", "").split():
                self.wordmarks.append(attrs.get("href"))
            if self.in_main_nav:
                self.main_nav_links.append(attrs.get("href"))
        if tag == "html":
            self.language = attrs.get("lang")
        if tag == "h1":
            self.h1 += 1
        if "id" in attrs:
            ident = attrs["id"]
            if ident in self.ids:
                self.errors.append(f"duplicate id: {ident}")
            self.ids.add(ident)
        if tag == "img":
            if not attrs.get("alt"):
                self.errors.append("image missing alt text")
            if not attrs.get("width") or not attrs.get("height"):
                self.errors.append("image missing intrinsic dimensions")
        if tag == "meta" and attrs.get("name") == "description":
            self.description += 1
            if not attrs.get("content"):
                self.errors.append("empty meta description")
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical += 1
        if tag in ("a", "link"):
            href = attrs.get("href")
            if href is not None:
                self.links.append(href)
            if tag == "a" and attrs.get("hreflang") in {"de", "en"}:
                self.switches.add(attrs["hreflang"])
            if tag == "a" and attrs.get("target") == "_blank":
                rel = set(attrs.get("rel", "").split())
                if not {"noopener", "noreferrer"}.issubset(rel):
                    self.errors.append("new-tab link missing rel protection")

    def handle_endtag(self, tag):
        if tag == "nav" and self.in_main_nav:
            self.in_main_nav = False


def resolve_link(page, href):
    parsed = urlsplit(href)
    if parsed.scheme or parsed.netloc:
        if parsed.scheme != "https":
            return None, f"external link must use HTTPS: {href}"
        return None, None
    if href.startswith("//") or href == "#":
        return None, f"invalid link: {href}"
    path = unquote(parsed.path)
    if path.startswith("/"):
        target = ROOT / path.lstrip("/")
    elif path:
        target = page.parent / path
    else:
        target = page
    if target.is_dir():
        target = target / "index.html"
    target = target.resolve()
    if not target.is_relative_to(ROOT):
        return None, f"link escapes repository: {href}"
    if not target.is_file():
        return None, f"missing local target: {href}"
    return (target, parsed.fragment), None


def main():
    failures = []
    pages = {}
    for name, lang in PAGES.items():
        path = (ROOT / name).resolve()
        if not path.is_file():
            failures.append(f"{name}: missing page")
            continue
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        pages[path] = page
        expected_home = (ROOT / ("en/index.html" if lang == "en" else "index.html")).resolve()
        if len(page.wordmarks) != 1 or not page.main_nav_links:
            failures.append(f"{name}: missing wordmark or main navigation")
        for href in page.wordmarks + page.main_nav_links:
            target, problem = resolve_link(path, href)
            if problem or target is None or target[0] != expected_home:
                failures.append(f"{name}: navigation changes language or has invalid target: {href}")
        if page.language != lang:
            failures.append(f"{name}: expected language {lang}, got {page.language}")
        if page.h1 != 1:
            failures.append(f"{name}: expected one h1, got {page.h1}")
        if page.switches != {"de", "en"}:
            failures.append(f"{name}: missing bilingual language switch")
        if page.canonical != 1 or page.description != 1:
            failures.append(f"{name}: missing or duplicate SEO metadata")
        failures.extend(f"{name}: {error}" for error in page.errors)

    for path, page in pages.items():
        for href in page.links:
            target, problem = resolve_link(path, href)
            if problem:
                failures.append(f"{path.relative_to(ROOT)}: {problem}")
            elif target and target[1] and target[0].suffix == ".html":
                other_page = pages.get(target[0])
                if other_page is None or target[1] not in other_page.ids:
                    failures.append(f"{path.relative_to(ROOT)}: missing anchor {href}")

    if failures:
        for failure in failures:
            print("FAIL:", failure)
        raise SystemExit(1)
    print(f"PASS: {len(pages)} HTML pages; local links, anchors, languages, metadata, and image attributes")


if __name__ == "__main__":
    main()
