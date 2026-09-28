#!/usr/bin/env python3
"""Check the English-first portfolio, German translation, and legacy redirects."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://luis-0508.github.io"

PAGES = {
    "index.html": ("en", "/", "/de/", "/"),
    "de/index.html": ("de", "/de/", "/de/", "/"),
    "notes/monitoring.html": (
        "en", "/notes/monitoring.html", "/de/notizen/monitoring.html", "/notes/monitoring.html"
    ),
    "de/notizen/monitoring.html": (
        "de", "/de/notizen/monitoring.html", "/de/notizen/monitoring.html", "/notes/monitoring.html"
    ),
}

REDIRECTS = {
    "en/index.html": ("en", "../index.html", "/"),
    "notizen/monitoring.html": (
        "de", "../de/notizen/monitoring.html", "/de/notizen/monitoring.html"
    ),
    "en/notes/monitoring.html": (
        "en", "../../notes/monitoring.html", "/notes/monitoring.html"
    ),
}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.errors = []
        self.links = []
        self.language = None
        self.h1 = 0
        self.switches = {}
        self.alternates = {}
        self.canonical = []
        self.description = []
        self.og_url = []
        self.robots = []
        self.refresh = []
        self.wordmarks = []
        self.main_nav_links = []
        self.in_main_nav = False

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "nav" and "site-nav" in attrs.get("class", "").split():
            self.in_main_nav = True
        if tag == "html":
            self.language = attrs.get("lang")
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
        if tag == "meta":
            if attrs.get("name") == "description":
                self.description.append(attrs.get("content", ""))
            if attrs.get("name") == "robots":
                self.robots.append(attrs.get("content", ""))
            if attrs.get("http-equiv", "").lower() == "refresh":
                self.refresh.append(attrs.get("content", ""))
            if attrs.get("property") == "og:url":
                self.og_url.append(attrs.get("content", ""))
        if tag == "link":
            if attrs.get("rel") == "canonical":
                self.canonical.append(attrs.get("href", ""))
            if attrs.get("rel") == "alternate" and attrs.get("hreflang"):
                locale = attrs["hreflang"]
                if locale in self.alternates:
                    self.errors.append(f"duplicate hreflang link: {locale}")
                self.alternates[locale] = attrs.get("href")
        if tag in {"a", "link"}:
            href = attrs.get("href")
            if href is not None:
                self.links.append(href)
            if tag == "a":
                if "wordmark" in attrs.get("class", "").split():
                    self.wordmarks.append(href)
                if self.in_main_nav:
                    self.main_nav_links.append(href)
                if attrs.get("hreflang") in {"de", "en"}:
                    self.switches[attrs["hreflang"]] = href
                if attrs.get("target") == "_blank":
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
    route = unquote(parsed.path)
    target = (ROOT / route.lstrip("/")) if route.startswith("/") else (page.parent / route) if route else page
    if target.is_dir():
        target = target / "index.html"
    target = target.resolve()
    if not target.is_relative_to(ROOT):
        return None, f"link escapes repository: {href}"
    if not target.is_file():
        return None, f"missing local target: {href}"
    return (target, parsed.fragment), None


def check_sitemap(failures):
    path = ROOT / "sitemap.xml"
    try:
        tree = ET.parse(path)
    except (OSError, ET.ParseError) as error:
        failures.append(f"sitemap.xml: {error}")
        return
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9",
          "x": "http://www.w3.org/1999/xhtml"}
    expected_urls = {SITE + config[1] for config in PAGES.values()}
    seen = set()
    for entry in tree.findall("s:url", ns):
        loc = entry.findtext("s:loc", namespaces=ns)
        seen.add(loc)
        links = {
            element.attrib.get("hreflang"): element.attrib.get("href")
            for element in entry.findall("x:link", ns)
        }
        config = next((cfg for cfg in PAGES.values() if SITE + cfg[1] == loc), None)
        if config is None:
            failures.append(f"sitemap.xml: unexpected URL {loc}")
        else:
            _, _, de, en = config
            want = {"de": SITE + de, "en": SITE + en, "x-default": SITE + en}
            if links != want:
                failures.append(f"sitemap.xml: wrong alternates for {loc}")
    if seen != expected_urls:
        failures.append("sitemap.xml: canonical URL set does not match pages")


def main():
    failures = []
    parsed_pages = {}
    for name, (lang, canonical, de_url, en_url) in PAGES.items():
        path = (ROOT / name).resolve()
        if not path.is_file():
            failures.append(f"{name}: missing page")
            continue
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        parsed_pages[path] = page
        if page.language != lang or page.h1 != 1:
            failures.append(f"{name}: expected lang={lang} and exactly one h1")
        if len(page.description) != 1 or not page.description[0]:
            failures.append(f"{name}: missing or empty description")
        if page.canonical != [SITE + canonical] or page.og_url != [SITE + canonical]:
            failures.append(f"{name}: wrong canonical or og:url")
        want_alternates = {"de": SITE + de_url, "en": SITE + en_url, "x-default": SITE + en_url}
        if page.alternates != want_alternates:
            failures.append(f"{name}: wrong canonical language alternates")
        if page.robots or page.refresh:
            failures.append(f"{name}: canonical page unexpectedly redirects or has robots restriction")
        expected_switch = {
            "de": (ROOT / ("de/notizen/monitoring.html" if "monitoring" in name else "de/index.html")).resolve(),
            "en": (ROOT / ("notes/monitoring.html" if "monitoring" in name else "index.html")).resolve(),
        }
        if set(page.switches) != {"de", "en"}:
            failures.append(f"{name}: missing DE/EN language switch")
        else:
            for locale, href in page.switches.items():
                target, problem = resolve_link(path, href)
                if problem or target is None or target[0] != expected_switch[locale]:
                    failures.append(f"{name}: wrong {locale} language switch: {href}")
        expected_home = (ROOT / ("de/index.html" if lang == "de" else "index.html")).resolve()
        if len(page.wordmarks) != 1 or not page.main_nav_links:
            failures.append(f"{name}: missing wordmark or main navigation")
        for href in page.wordmarks + page.main_nav_links:
            target, problem = resolve_link(path, href)
            if problem or target is None or target[0] != expected_home:
                failures.append(f"{name}: navigation leaves the current language: {href}")
        failures.extend(f"{name}: {error}" for error in page.errors)

    for name, (lang, target_href, canonical) in REDIRECTS.items():
        path = (ROOT / name).resolve()
        if not path.is_file():
            failures.append(f"{name}: missing legacy redirect")
            continue
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        parsed_pages[path] = page
        if page.language != lang or page.h1 != 1:
            failures.append(f"{name}: legacy redirect has incorrect language or heading")
        if len(page.refresh) != 1:
            failures.append(f"{name}: missing or duplicate refresh redirect")
        else:
            match = re.fullmatch(r"0;\s*url=(.+)", page.refresh[0])
            if not match or match.group(1) != target_href:
                failures.append(f"{name}: redirect does not target {target_href}")
        if page.canonical != [SITE + canonical] or not any("noindex" in rule for rule in page.robots):
            failures.append(f"{name}: legacy redirect needs canonical and noindex")
        if target_href not in page.links:
            failures.append(f"{name}: legacy redirect missing fallback link")
        failures.extend(f"{name}: {error}" for error in page.errors)

    for path, page in parsed_pages.items():
        for href in page.links:
            target, problem = resolve_link(path, href)
            if problem:
                failures.append(f"{path.relative_to(ROOT)}: {problem}")
            elif target and target[1] and target[0].suffix == ".html":
                other = parsed_pages.get(target[0])
                if other is None or target[1] not in other.ids:
                    failures.append(f"{path.relative_to(ROOT)}: missing anchor {href}")

    check_sitemap(failures)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "I use this repository" not in readme or "English as the default language" not in readme:
        failures.append("README.md: first-person voice or English default is undocumented")
    if "German is the default language" in readme:
        failures.append("README.md: stale German-default documentation")

    if failures:
        for failure in failures:
            print("FAIL:", failure)
        raise SystemExit(1)
    print(
        f"PASS: {len(PAGES)} canonical pages, {len(REDIRECTS)} redirects, "
        "internal links, anchors, language routing, SEO metadata, sitemap, and README"
    )


if __name__ == "__main__":
    main()
