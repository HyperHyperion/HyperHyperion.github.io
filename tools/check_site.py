#!/usr/bin/env python3
"""Check the built site.

Usage: python3 tools/check_site.py [PATH_TO_HYPERION_CLONE]

The checks find internal links that do not work. With a Hyperion clone, they
also find upstream documents that are not in the manifest, and lost text.
"""

import re
import sys
import tomllib
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
sys.path.insert(0, str(ROOT / "tools"))


def load_pages():
    """Return the parsed HTML of each built page, by path."""
    return {
        path: BeautifulSoup(path.read_text(), "html5lib")
        for path in sorted(BUILD.rglob("*.html"))
        if path.name not in ("print.html", "toc.html", "404.html")
    }


def broken_links(pages):
    """Yield each internal link that does not work.

    pages: The result of load_pages.
    """
    identities = {path: {t["id"] for t in soup.find_all(id=True)} for path, soup in pages.items()}
    for path, soup in pages.items():
        for tag, name in ((t, n) for n in ("href", "src") for t in soup.find_all(attrs={n: True})):
            url = urlsplit(tag[name])
            if url.scheme or url.netloc:
                continue
            base = BUILD if url.path.startswith("/") else path.parent
            target = (base / unquote(url.path).lstrip("/")).resolve() if url.path else path
            if target.is_dir():
                target /= "index.html"
            if not target.exists():
                yield f"{path.relative_to(BUILD)}: no file for {tag[name]}"
            elif url.fragment and target in identities and unquote(url.fragment) not in identities[target]:
                yield f"{path.relative_to(BUILD)}: no anchor for {tag[name]}"


def visible_markup(pages):
    """Yield each page that shows HTML tags of the conversion as text.

    pages: The result of load_pages.
    """
    for path, soup in pages.items():
        if re.search(r"<span id=|<!-- list|KEEPBLOCK|\{\{#include", soup.body.get_text()):
            yield f"{path.relative_to(BUILD)}: shows markup as text"


def words(text):
    """Count the words in a text, without punctuation.

    text: The text to count.
    """
    return Counter(re.findall(r"[A-Za-z0-9]+", text))


def lost_text(upstream, manifest, pages):
    """Yield each page that has lost words from its upstream document.

    upstream: The path of the Hyperion clone.
    manifest: The contents of manifest.toml.
    pages: The result of load_pages.
    """
    from import_upstream import all_pages, read_text

    for page in all_pages(manifest):
        # Only HTML sources have text that is easy to compare.
        if not page["source"].endswith(".html"):
            continue
        source = BeautifulSoup(read_text(upstream / page["source"]), "html5lib").body
        for tag in source.select("script, style, h1, a[onclick], p.lastupd"):
            tag.decompose()
        built = pages[BUILD / "docs" / f"{page['slug']}.html"].main
        # A heading or a syntax-highlighted block can divide a word, so compare with no tags between.
        lost = words(source.get_text(" ")) - words(built.get_text(" ")) - words(built.get_text(""))
        total = words(source.get_text(" ")).total()
        if lost.total() > 0.002 * total:
            yield f"{page['slug']}: {lost.total()} of {total} words lost: {dict(lost.most_common(8))}"


def missing_documents(upstream, manifest):
    """Yield each upstream document that the manifest does not name.

    upstream: The path of the Hyperion clone.
    manifest: The contents of manifest.toml.
    """
    from import_upstream import all_pages

    known = {page["source"] for page in all_pages(manifest)} | set(manifest["omitted"])
    for pattern in ("html/*.html", "readme/*.md", "man/*.[0-9]", "BUILDING", "INSTALL", "CHANGES", "RELEASE.NOTES"):
        for path in sorted(upstream.glob(pattern)):
            name = str(path.relative_to(upstream))
            if name not in known:
                yield f"{name}: not in the manifest"


def main():
    """Run the checks and show the problems."""
    pages = load_pages()
    problems = [*broken_links(pages), *visible_markup(pages)]
    if len(sys.argv) > 1:
        upstream = Path(sys.argv[1]).resolve()
        manifest = tomllib.loads((ROOT / "tools/manifest.toml").read_text())
        problems += missing_documents(upstream, manifest)
        problems += lost_text(upstream, manifest, pages)
    print("\n".join(problems))
    print(f"{len(pages)} pages checked, {len(problems)} problems")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
