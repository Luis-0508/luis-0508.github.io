#!/usr/bin/env python3
"""Dependency-free link and localization checks for Luis's static website."""
from html.parser import HTMLParser
from pathlib import Path
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://luis-0508.github.io"
PAGES = {
    "index.html": ("en", "/", "/de/"),
    "de/index.html": ("de", "/de/", "/"),
    "notes/monitoring.html": ("en", "/", "/de/notizen/monitoring.html"),
    "de/notizen/monitoring.html": ("de", "/de/", "/notes/monitoring.html"),
    "doppio/privacy.html": ("en", "/", "/de/doppio/privacy.html"),
    "doppio/terms.html": ("en", "/", "/de/doppio/terms.html"),
    "de/doppio/privacy.html": ("de", "/de/", "/doppio/privacy.html"),
    "de/doppio/terms.html": ("de", "/de/", "/doppio/terms.html"),
}
ALIASES = {
    "en/index.html": "/",
    "en/notes/monitoring.html": "/notes/monitoring.html",
    "notizen/monitoring.html": "/de/notizen/monitoring.html",
}
ROUTES = {
    "index.html": ("/", "/", "/de/"),
    "de/index.html": ("/de/", "/", "/de/"),
    "notes/monitoring.html": ("/notes/monitoring.html", "/notes/monitoring.html", "/de/notizen/monitoring.html"),
    "de/notizen/monitoring.html": ("/de/notizen/monitoring.html", "/notes/monitoring.html", "/de/notizen/monitoring.html"),
    "doppio/privacy.html": ("/doppio/privacy.html", "/doppio/privacy.html", "/de/doppio/privacy.html"),
    "doppio/terms.html": ("/doppio/terms.html", "/doppio/terms.html", "/de/doppio/terms.html"),
    "de/doppio/privacy.html": ("/de/doppio/privacy.html", "/doppio/privacy.html", "/de/doppio/privacy.html"),
    "de/doppio/terms.html": ("/de/doppio/terms.html", "/doppio/terms.html", "/de/doppio/terms.html"),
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
        self.og_url = []
        self.alternates = {}
        self.robots = []
        self.refresh = []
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
        if tag == "script":
            self.errors.append("unexpected script on the static site")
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
        if tag == "meta":
            if attrs.get("name") == "description":
                self.description.append(attrs.get("content"))
            if attrs.get("name") == "robots":
                self.robots.append(attrs.get("content", ""))
            if attrs.get("http-equiv", "").lower() == "refresh":
                self.refresh.append(attrs.get("content", ""))
            if attrs.get("property") == "og:url":
                self.og_url.append(attrs.get("content", ""))
        if tag == "link":
            if attrs.get("rel") == "canonical":
                self.canonical.append(attrs.get("href"))
            if attrs.get("rel") == "alternate" and attrs.get("hreflang"):
                locale = attrs["hreflang"]
                if locale in self.alternates:
                    self.errors.append(f"duplicate hreflang: {locale}")
                self.alternates[locale] = attrs.get("href")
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

def check_sitemap(failures):
    try:
        sitemap = ET.parse(ROOT / "sitemap.xml")
    except (OSError, ET.ParseError) as error:
        failures.append(f"sitemap.xml: {error}")
        return
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9",
          "x": "http://www.w3.org/1999/xhtml"}
    expected = {}
    for canonical, en_route, de_route in ROUTES.values():
        expected[SITE + canonical] = {
            "en": SITE + en_route,
            "de": SITE + de_route,
            "x-default": SITE + en_route,
        }
    seen = set()
    for entry in sitemap.findall("s:url", ns):
        loc = entry.findtext("s:loc", namespaces=ns)
        if loc in seen:
            failures.append(f"sitemap.xml: duplicate canonical URL: {loc}")
        seen.add(loc)
        alternates = {}
        for link in entry.findall("x:link", ns):
            locale = link.attrib.get("hreflang")
            if locale in alternates:
                failures.append(f"sitemap.xml: duplicate hreflang {locale} for {loc}")
            alternates[locale] = link.attrib.get("href")
        if loc not in expected:
            failures.append(f"sitemap.xml: unexpected URL: {loc}")
        elif alternates != expected[loc]:
            failures.append(f"sitemap.xml: incorrect alternates for {loc}")
    if seen != set(expected):
        failures.append("sitemap.xml: canonical URL set does not match the pages")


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
        canonical_route, en_route, de_route = ROUTES[name]
        expected_canonical = SITE + canonical_route
        if page.canonical != [expected_canonical] or page.og_url != [expected_canonical]:
            failures.append(f"{name}: wrong canonical or og:url")
        expected_alternates = {
            "en": SITE + en_route,
            "de": SITE + de_route,
            "x-default": SITE + en_route,
        }
        if page.alternates != expected_alternates:
            failures.append(f"{name}: incorrect canonical language alternates")
        if page.robots or page.refresh:
            failures.append(f"{name}: canonical page unexpectedly redirects or has robots restrictions")
        if set(page.switches) != {"en", "de"}:
            failures.append(f"{name}: missing bilingual language switch")
        else:
            for locale, route in (("en", en_route), ("de", de_route)):
                target, problem = resolve_link(path, page.switches[locale])
                expected, error = resolve_link(path, route)
                if problem or error or target is None or expected is None or target[0] != expected[0]:
                    failures.append(f"{name}: incorrect {locale} language switch")
        if len(page.description) != 1 or not page.description[0]:
            failures.append(f"{name}: missing or duplicate SEO description")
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
        path = (ROOT / alias).resolve()
        if not path.is_file():
            failures.append(f"{alias}: missing compatibility redirect")
            continue
        redirect = Page()
        redirect.feed(path.read_text(encoding="utf-8"))
        redirect.close()
        if redirect.lang != ("de" if alias.startswith("notizen/") else "en"):
            failures.append(f"{alias}: incorrect redirect language")
        if redirect.refresh != ["0;url=" + target]:
            failures.append(f"{alias}: incorrect refresh target")
        if redirect.canonical != [SITE + target]:
            failures.append(f"{alias}: wrong redirect canonical")
        if not any("noindex" in rule for rule in redirect.robots):
            failures.append(f"{alias}: redirect must be noindex")
        if target not in redirect.links:
            failures.append(f"{alias}: missing fallback link")
        failures.extend(f"{alias}: {error}" for error in redirect.errors)
    check_sitemap(failures)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "default language is **English**" not in readme or "German is the default language" in readme:
        failures.append("README.md: English-first routing is not documented correctly")
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        raise SystemExit(1)
    print(f"PASS: {len(pages)} pages, {len(ALIASES)} redirects, language routing, local links, anchors, SEO metadata, sitemap and README")

if __name__ == "__main__":
    main()
