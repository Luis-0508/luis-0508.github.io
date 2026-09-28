#!/usr/bin/env python3
"""Dependency-free link and localization checks for Luis's static website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "index.html": ("en", "/", "/de/"),
    "de/index.html": ("de", "/de/", "/"),
    "notes/monitoring.html": ("en", "/", "/de/notizen/monitoring.html"),
    "de/notizen/monitoring.html": ("de", "/de/", "/notes/monitoring.html"),
}
ALIASES = {
    "en/index.html": "/",
    "en/notes/monitoring.html": "/notes/monitoring.html",
    "notizen/monitoring.html": "/de/notizen/monitoring.html",
}

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.errors = []
        self.links = []
        self.lang = None
        self.h1 = 0
        self.switches = {}
        self.canonical = []
        self.description = []
        self.wordmarks = []
        self.main_nav_links = []
        self.in_main_nav = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "nav" and "site-nav" in attrs.get("class", "").split():
            self.in_main_nav = True
        if tag == "html":
            self.lang = attrs.get("lang")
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
            if urlsplit(attrs.get("src", "")).scheme == "http":
                self.errors.append("image uses insecure HTTP")
        if tag == "meta" and attrs.get("name") == "description":
            self.description.append(attrs.get("content"))
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href"))
        if tag in ("a", "link"):
            href = attrs.get("href")
            if href is not None:
                self.links.append(href)
            if tag == "a":
                if "wordmark" in attrs.get("class", "").split():
                    self.wordmarks.append(href)
                if self.in_main_nav:
                    self.main_nav_links.append(href)
                if attrs.get("hreflang") in {"en", "de"}:
                    self.switches[attrs["hreflang"]] = href
                if attrs.get("target") == "_blank":
                    rel = set(attrs.get("rel", "").split())
                    if not {"noopener", "noreferrer"}.issubset(rel):
                        self.errors.append("new-tab link missing rel protection")

    def handle_endtag(self, tag):
        if tag == "nav":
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
        target /= "index.html"
    target = target.resolve()
    if not target.is_relative_to(ROOT):
        return None, f"link escapes repository: {href}"
    if not target.is_file():
        return None, f"missing local target: {href}"
    return (target, parsed.fragment), None

def main():
    failures = []
    pages = {}
    for name, (lang, home, alternate) in PAGES.items():
        path = (ROOT / name).resolve()
        if not path.is_file():
            failures.append(f"{name}: missing page")
            continue
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        pages[path] = page
        expected_home = (ROOT / home.lstrip("/") / "index.html").resolve()
        if len(page.wordmarks) != 1 or not page.main_nav_links:
            failures.append(f"{name}: missing wordmark or navigation")
        for href in page.wordmarks + page.main_nav_links:
            target, problem = resolve_link(path, href)
            if problem or not target or target[0] != expected_home:
                failures.append(f"{name}: navigation leaves current language: {href}")
        if page.lang != lang or page.h1 != 1:
            failures.append(f"{name}: expected language {lang} and exactly one h1")
        if set(page.switches) != {"en", "de"}:
            failures.append(f"{name}: missing bilingual language switch")
        elif page.switches[lang] != ("/" if name == "index.html" else "/de/" if name == "de/index.html" else "/notes/monitoring.html" if lang == "en" else "/de/notizen/monitoring.html"):
            failures.append(f"{name}: wrong current-language URL")
        if len(page.canonical) != 1 or len(page.description) != 1 or not page.description[0]:
            failures.append(f"{name}: missing or duplicate SEO metadata")
        failures.extend(f"{name}: {error}" for error in page.errors)
    for path, page in pages.items():
        for href in page.links:
            target, problem = resolve_link(path, href)
            if problem:
                failures.append(f"{path.relative_to(ROOT)}: {problem}")
            elif target and target[1] and target[0].suffix == ".html":
                other = pages.get(target[0])
                if other is None or target[1] not in other.ids:
                    failures.append(f"{path.relative_to(ROOT)}: missing anchor {href}")
    for alias, target in ALIASES.items():
        path = ROOT / alias
        if not path.is_file() or f'url={target}' not in path.read_text(encoding="utf-8"):
            failures.append(f"{alias}: missing compatibility redirect to {target}")
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for url in ("https://luis-0508.github.io/", "https://luis-0508.github.io/de/",
                "https://luis-0508.github.io/notes/monitoring.html",
                "https://luis-0508.github.io/de/notizen/monitoring.html"):
        if f"<loc>{url}</loc>" not in sitemap:
            failures.append(f"sitemap missing canonical: {url}")
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        raise SystemExit(1)
    print(f"PASS: {len(pages)} pages, {len(ALIASES)} redirects, navigation, local links, anchors, metadata and image attributes")

if __name__ == "__main__":
    main()
