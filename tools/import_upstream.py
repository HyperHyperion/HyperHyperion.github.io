#!/usr/bin/env python3
"""Convert the Hyperion documentation to the pages of this site.

Usage: python3 tools/import_upstream.py PATH_TO_HYPERION_CLONE

The text stays as it is upstream. Only the format and the links change.
"""

import ast
import html
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath
from posixpath import normpath, relpath

from bs4 import BeautifulSoup, NavigableString

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
# Web address of the upstream documentation, used in many upstream links.
UPSTREAM_SITE = re.compile(r"^https?://sdl-hercules-390\.github\.io/(html/.*)$", re.I)
UPSTREAM_BLOB = re.compile(r"^https?://github\.com/SDL-Hercules-390/hyperion/blob/master/(.*)$", re.I)
PANDOC_MARKDOWN = "gfm+definition_lists"


def read_text(path):
    """Read an upstream file. Old files are not in UTF-8.

    path: The file to read.
    """
    data = path.read_bytes()
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace")


def pandoc(text, source_format):
    """Convert text to Markdown with pandoc.

    text: The input text.
    source_format: The pandoc name of the input format.
    """
    command = ["pandoc", "-f", source_format, "-t", PANDOC_MARKDOWN, "--wrap=none"]
    return subprocess.run(command, input=text, capture_output=True, text=True, check=True).stdout


def slugify(fragment):
    """Return the anchor that mdBook makes for the same heading.

    fragment: The anchor in the upstream file, with or without the # character.
    """
    return re.sub(r"[^\w#-]", "", fragment).lower()


class Links:
    """Changes upstream links so that they stay in this site when possible."""

    def __init__(self, manifest):
        """Make the map from upstream files to pages.

        manifest: The contents of manifest.toml.
        """
        self.commit = manifest["upstream"]["commit"]
        self.repository = manifest["upstream"]["repository"]
        self.pages = {page["source"].lower(): page["slug"] for page in all_pages(manifest)}
        self.anchors = manifest["anchors"]

    def rewrite(self, target, page):
        """Return the new target of a link.

        target: The upstream link target.
        page: The manifest entry of the page that contains the link.
        """
        target = target.strip()
        for old, new in self.anchors.items():
            target = re.sub(rf"#{re.escape(old)}$", new, target)
        absolute = UPSTREAM_SITE.match(target) or UPSTREAM_BLOB.match(target)
        if not absolute and (re.match(r"^([a-z][a-z0-9+.-]*:|#|//|$)", target, re.I)):
            # Page titles in Markdown files become anchors in lowercase.
            return slugify(target) if target.startswith("#") and page["source"].endswith(".md") else target
        path, _, fragment = (absolute.group(1) if absolute else target).partition("#")
        folder = "" if absolute or path.startswith("/") else PurePosixPath(page["source"]).parent
        path = normpath(str(PurePosixPath(folder) / path.lstrip("/")))
        slug = self.pages.get(path.lower())
        if not slug:
            # The file is not in this site, so link to the pinned upstream version.
            return f"{self.repository}/blob/{self.commit}/{path}" + (f"#{fragment}" if fragment else "")
        if path.lower().endswith(".md"):
            fragment = slugify(fragment)
        link = relpath(slug + ".md", PurePosixPath(page["slug"]).parent)
        return link + (f"#{fragment}" if fragment else "")

    def image(self, source, page):
        """Copy an image into the site and return its link.

        source: The upstream image path.
        page: The manifest entry of the page that contains the image.
        """
        if re.match(r"^https?:", source):
            return source
        path = normpath(str(PurePosixPath(page["source"]).parent / source))
        target = DOCS / "images" / PurePosixPath(path).name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(self.upstream / path, target)
        return relpath(f"images/{target.name}", PurePosixPath(page["slug"]).parent)


class Converter:
    """Base class. A subclass converts one upstream file format to Markdown."""

    def __init__(self, links):
        """Keep the link rules.

        links: The Links object for the site.
        """
        self.links = links

    def convert(self, text, page):
        """Return the Markdown body, without the page title.

        text: The upstream text.
        page: The manifest entry of the page.
        """
        raise NotImplementedError


class PlainText(Converter):
    """Shows a plain text file without changes."""

    def convert(self, text, page):
        """See Converter.convert."""
        return f"````text\n{text.expandtabs().strip(chr(10))}\n````\n"


class ManPage(Converter):
    """Converts a troff manual page."""

    def convert(self, text, page):
        """See Converter.convert."""
        return pandoc(text, "man")


class MarkdownFile(Converter):
    """Keeps a Markdown file, and changes its links."""

    LINK = (r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(\s*<?([^)\s>]+)>?((?:\s+\"[^\"]*\")?)\s*\)")
    # Code comes first, because a link in code is not a link.
    TOKEN = re.compile(
        r"(?P<code>^ *```.*?^ *```[^\n]*$|`[^`\n]+`)"
        rf"|(?P<link>{LINK})"
        r"|href=[\"']?(?P<href>[^\s\"'>]+)[\"']?"
        r"|(?P<tag><[A-Za-z]+(?=>)|<(?= (?:/dev/null|NUL|1024)))",
        re.M | re.S,
    )
    HTML_TAGS = {f"<{name}" for name in "a b big br center code dd dl dt em i li ol p pre small strong sub sup table td th tr u ul".split()}

    def convert(self, text, page):
        """See Converter.convert."""
        text = text.replace("\r\n", "\n")
        # The header image, the link to the main README and the title are not necessary here.
        text = re.sub(r"^!\[[^\]]*\]\([^)]*image_header[^)]*\)\s*$", "", text, flags=re.M)
        text = re.sub(r"^\[Return to master README\.md\]\([^)]*\)\s*$", "", text, flags=re.M)
        text = re.sub(r"\A\s*# .*\n", "", text)
        return self.TOKEN.sub(lambda m: self._token(m, page), text).strip() + "\n"

    def _token(self, match, page):
        """Return the new text for one match of TOKEN.

        match: The match of TOKEN.
        page: The manifest entry of the page.
        """
        if match["code"]:
            return match["code"]
        if match["href"]:
            return f'href="{self.links.rewrite(match["href"], page)}"'
        if match["tag"]:
            # Text such as <vendor> is not an HTML tag.
            return match["tag"] if match["tag"].lower() in self.HTML_TAGS else "&lt;" + match["tag"][1:]
        return self._link(re.fullmatch(self.LINK, match["link"]), page)

    def _link(self, match, page):
        """Return one Markdown link with its new target.

        match: The match of LINK.
        page: The manifest entry of the page.
        """
        bang, label, target, title = match.groups()
        target = self.links.image(target, page) if bang else self.links.rewrite(target, page)
        return f"{bang}[{label}]({target}{title})"


class HtmlFile(Converter):
    """Converts an old HTML page. Keeps anchors, because other pages link to them."""

    UNWRAP = ("center", "font", "big", "nobr", "tt_", "form")
    REMOVE = ("script", "style", "h1", "title", "link", "input")

    def convert(self, text, page):
        """See Converter.convert."""
        # The parser makes the same tree as a browser, also when end tags are missing.
        soup = BeautifulSoup(text, "html5lib")
        body = soup.body
        for tag in body.find_all(self.REMOVE):
            tag.decompose()
        for tag in body.select("a[onclick], a:has(img[src$=\"back.gif\"]), p.lastupd"):
            tag.decompose()
        for tag in body.find_all("tt"):
            tag.name = "code"
        for tag in body.find_all(self.UNWRAP):
            tag.unwrap()
        # Pandoc does not accept paragraphs or rules in a term.
        for tag in body.select("dt p, dt hr"):
            tag.unwrap() if tag.get_text(strip=True) else tag.decompose()
        self._repair_lists(soup, body)
        self._links(soup, body, page)
        self._anchors(soup, body)
        self._messages(soup, body)
        raw = self._keep_formatted_blocks(soup, body)
        for tag in body.find_all(True):
            for name in ("style", "class", "align", "valign", "width", "border", "bgcolor", "compact"):
                tag.attrs.pop(name, None)
            # Upstream has tags with errors, such as <td<b>.
            for name in [name for name in tag.attrs if "<" in name]:
                del tag.attrs[name]
        markdown = pandoc(str(body), "html")
        # A definition that starts with a list needs contents on its first line.
        markdown = re.sub(r"^([ >]*:)[ ]*$", r"\1   <!-- list -->", markdown, flags=re.M)
        for key, block in raw.items():
            markdown = self._insert(markdown, key, block)
        # Trailing rules separated the old footer.
        return re.sub(r"(\n+-{5,}\s*)+\Z", "\n", markdown.rstrip()) + "\n"

    def _repair_lists(self, soup, body):
        """Give a parent list to each item that has none. Change terms with no list to headings.

        soup: The parsed document.
        body: The body element.
        """
        for item in body.find_all("li"):
            if item.parent is None or item.parent.name in ("ul", "ol"):
                continue
            items = soup.new_tag("ul")
            item.insert_before(items)
            while isinstance(items.next_sibling, NavigableString) and not items.next_sibling.strip() or (
                items.next_sibling is not None and items.next_sibling.name == "li"
            ):
                items.append(items.next_sibling.extract())
        for tag in body.find_all(["dt", "dd"]):
            if not tag.find_parent("dl"):
                if tag.name == "dt":
                    tag.name = "h5"
                else:
                    tag.unwrap()

    def _links(self, soup, body, page):
        """Change the targets of links and images.

        soup: The parsed document.
        body: The body element.
        page: The manifest entry of the page.
        """
        for tag in body.find_all("a", href=True):
            tag["href"] = self.links.rewrite(tag["href"], page)
            for name in ("target", "onclick"):
                tag.attrs.pop(name, None)
        for tag in body.find_all("img", src=True):
            tag["src"] = self.links.image(tag["src"], page)
            tag.attrs = {k: v for k, v in tag.attrs.items() if k in ("src", "alt")}
            tag.attrs.setdefault("alt", "")

    def _anchors(self, soup, body):
        """Change each named anchor to an empty span with an id.

        soup: The parsed document.
        body: The body element.
        """
        seen = set()
        for tag in body.find_all(lambda t: t.get("id") or (t.name == "a" and t.get("name"))):
            identity = tag.attrs.pop("name", None) or tag.get("id")
            tag.attrs.pop("id", None)
            if identity not in seen:
                seen.add(identity)
                mark = soup.new_tag("span", id=identity)
                # A list or table cannot contain a span directly.
                (tag.insert_before if tag.name in ("dl", "ul", "ol", "table") else lambda m: tag.insert(0, m))(mark)
            if tag.name == "a" and not tag.get("href"):
                tag.unwrap()
        # A definition list can contain only terms and definitions.
        for mark in body.select("dl > span[id]"):
            term = mark.find_next_sibling(["dt", "dd"])
            if term:
                term.insert(0, mark.extract())

        # Some anchors are at the end of an entry, but they mark the entry after it.
        for mark in body.select("dd span[id]"):
            entry = mark.find_parent("dd")
            after = [n for n in mark.next_elements if entry in n.parents and n not in mark.descendants]
            term = entry.find_next_sibling("dt")
            if term and not any(isinstance(n, NavigableString) and n.strip() for n in after):
                term.insert(0, mark.extract())

    def _messages(self, soup, body):
        """Change each system message to a heading, so that search and links can find it.

        soup: The parsed document.
        body: The body element.
        """
        for messages in body.select("dl.messages"):
            for term in messages.find_all("dt", recursive=False):
                term.name = "h4"
                for code in term.find_all(["code", "pre"]):
                    code.unwrap()
            for meaning in messages.find_all("dd", recursive=False):
                meaning.unwrap()
            messages.unwrap()

    def _keep_formatted_blocks(self, soup, body):
        """Replace each pre element that has markup with a key. Return the HTML of each.

        soup: The parsed document.
        body: The body element.
        """
        raw = {}
        for pre in body.find_all("pre"):
            cell = pre.find_parent("table")
            # Old pages use a table with one cell only to draw a border.
            if cell and len(cell.find_all(["td", "th"])) == 1 and cell.get_text().strip() == pre.get_text().strip():
                cell.replace_with(pre)
            for code in pre.find_all("code"):
                code.unwrap()
            if pre.find_parent("table") or not pre.find(True):
                continue
            key = f"KEEPBLOCK{len(raw):04d}"
            inner = pre.decode_contents().strip("\n")
            raw[key] = f"<pre>{inner}</pre>"
            holder = soup.new_tag("p")
            holder.append(NavigableString(key))
            pre.replace_with(holder)
        return raw

    def _insert(self, markdown, key, block):
        """Put a kept block back into the Markdown text.

        markdown: The Markdown text.
        key: The key that marks the location.
        block: The HTML of the block.
        """
        match = re.search(rf"^(.*){key}", markdown, re.M)
        if not match:
            raise ValueError(f"pandoc removed the block {key}")
        # Blocks in lists and quotations must keep the prefix of the line.
        prefix = re.sub(r"[^\s>]", " ", match.group(1))
        lines = block.split("\n")
        return markdown.replace(key, "\n".join([lines[0]] + [prefix + line for line in lines[1:]]), 1)


class CommandTable(Converter):
    """Makes the command reference from the help text in cmdtab.h."""

    DEFINE = re.compile(r"^#define[ \t]+(\S+_(?:desc|help))\b((?:.*\\\r?\n)*.*)$", re.M)
    ENTRY = re.compile(r"^(COMMAND|CMDABBR)\(\s*\"((?:[^\"\\]|\\.)+)\"\s*,(.*)\)", re.M)
    STRING = re.compile(r'"(?:[^"\\]|\\.)*"')

    def convert(self, text, page):
        """See Converter.convert."""
        strings = {}
        for name, value in self.DEFINE.findall(text):
            # The default prefix characters are the only macro in the help text.
            value = value.replace("DEF_CMDPREFIXES", '".\\\\!"')
            literal = "".join(ast.literal_eval(part) for part in self.STRING.findall(value))
            strings.setdefault(name, literal)
        commands = {}
        for kind, name, rest in self.ENTRY.findall(text):
            fields = [field.strip() for field in rest.split(",")]
            shortest = int(fields.pop(0)) if kind == "CMDABBR" else None
            _, group, description, help_name = fields[:4]
            commands.setdefault(name.replace("\\\\", "\\"), (shortest, strings.get(description, ""), strings.get(help_name, "")))
        out = ["This page lists the console commands with the help text that Hyperion shows for `help command`.\n"]
        for name, (shortest, description, help_text) in sorted(commands.items(), key=lambda c: c[0].lower()):
            out.append(f"## `{name}`\n\n{html.escape(description, quote=False).replace('*', chr(92) + '*')}\n")
            if shortest:
                out.append(f"Shortest form: `{name[:shortest]}`\n")
            if help_text:
                out.append(f"```text\n{help_text.strip(chr(10))}\n```\n")
        return "\n".join(out)


def converter_for(source, links):
    """Return the converter for an upstream file.

    source: The upstream path.
    links: The Links object for the site.
    """
    kinds = {".html": HtmlFile, ".md": MarkdownFile, ".1": ManPage, ".4": ManPage, ".h": CommandTable}
    return kinds.get(PurePosixPath(source).suffix, PlainText)(links)


def all_pages(manifest):
    """Return all page entries, in the order of the sidebar.

    manifest: The contents of manifest.toml.
    """
    for section in manifest["section"]:
        if "index" in section:
            yield section["index"]
        yield from section["pages"]


def status_include(page):
    """Return the name of the status notice for a page.

    page: The manifest entry of the page.
    """
    if page["slug"].startswith("messages/"):
        return "messages"
    return f"stage-{page['stage']}" if page["stage"] else "background"


def coverage(manifest):
    """Return the page that shows where each upstream document is.

    manifest: The contents of manifest.toml.
    """
    pages = list(all_pages(manifest))
    address = f"{manifest['upstream']['repository']}/blob/{manifest['upstream']['commit']}"
    out = [
        "# Documentation coverage\n",
        f"This site contains {len(pages)} Hyperion documents, from "
        f"[commit {manifest['upstream']['commit'][:7]}]({manifest['upstream']['repository']}/tree/{manifest['upstream']['commit']}).\n",
        "## Included\n",
        "| Hyperion file | Page | Feature in HyperHyperion |",
        "| --- | --- | --- |",
    ]
    for page in sorted(pages, key=lambda p: p["source"].lower()):
        status = f"Stage {page['stage']}" if page["stage"] else "Background"
        title = page["title"].replace("\\", "\\\\")
        out.append(f"| [`{page['source']}`]({address}/{page['source']}) | [{title}](../{page['slug']}.md) | {status} |")
    out += ["\n## Not included\n", "| Hyperion file | Reason |", "| --- | --- |"]
    out += [f"| [`{name}`]({address}/{name}) | {reason} |" for name, reason in manifest["omitted"].items()]
    return "\n".join(out) + "\n"


def main():
    """Write all imported pages and the coverage page."""
    upstream = Path(sys.argv[1]).resolve()
    manifest = tomllib.loads((ROOT / "tools/manifest.toml").read_text())
    links = Links(manifest)
    links.upstream = upstream
    commit = manifest["upstream"]["commit"]
    actual = subprocess.run(["git", "-C", upstream, "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
    if actual.stdout.strip() != commit:
        sys.exit(f"The clone must be at commit {commit}")
    for page in all_pages(manifest):
        source = page["source"]
        body = converter_for(source, links).convert(read_text(upstream / source), page)
        up = "../" * page["slug"].count("/")
        address = f"{links.repository}/blob/{commit}/{source}"
        target = DOCS / f"{page['slug']}.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            f"# {page['title']}\n\n"
            f"{{{{#include {up}notices/{status_include(page)}.md}}}}\n\n"
            f"{body}\n"
            f"<p class=\"source\">Converted from <a href=\"{address}\">{source}</a> of Hyperion, "
            f"copyright Roger Bowler and others. The format and the links are changed. "
            f"<a href=\"{up}hyperion/license.html\">Q Public License 1.0</a>.</p>\n"
        )
    (DOCS / "project/coverage.md").write_text(coverage(manifest))


if __name__ == "__main__":
    main()
