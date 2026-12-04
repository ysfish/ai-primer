#!/usr/bin/env python3
"""Add plain-text copies of the guide to the built website, for AI assistants.

Runs after `zensical build`, on the built site folder. For every page in the menu
(`nav:` in mkdocs.yml) it writes the page's Markdown next to the website's own
files, so `/METHOD/` is also at `/METHOD.md`. It also writes `/llms-full.txt`, the
whole guide in reading order in one file, and copies the set-me-up walkthrough.

In the plain copies, the Set me up and skill set boxes are filled in, notes meant
only for GitHub readers are left out, and links point at full addresses, so the
text makes sense on its own.

It never changes the repo, only the built site. And it stops with an error if a
page in the menu is missing from llms.txt, so the map for AI assistants can't fall
behind the guide.

  python3 tools/agent_files.py site --dry-run   # show what it would write
  python3 tools/agent_files.py site             # write the files into site/
"""

import argparse
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Files outside the menu that get a plain copy too: the walkthrough is written for
# assistants, and llms.txt links to it.
EXTRAS = ["setup/WALKTHROUGH.md"]

SNIPPET = re.compile(r'^--8<-- "([^"]+)"\s*$', re.M)
GITHUB_ONLY = re.compile(r'<p class="github-only">.*?</p>\n*', re.S)
LINK = re.compile(r'(\]\()([^)\s]+)(\))')
HREF = re.compile(r'(href=")([^"]+)(")')


def settings():
    """The site's address, title and menu pages (in order) from mkdocs.yml."""
    text = (ROOT / "mkdocs.yml").read_text()
    url = re.search(r"^site_url:\s*(\S+)", text, re.M).group(1).rstrip("/") + "/"
    name = re.search(r'^site_name:\s*"?([^"\n]+)"?', text, re.M).group(1)
    nav = text.split("\nnav:", 1)[1]
    pages = re.findall(r"^\s*- (?:[^\n]*?: )?([\w./-]+\.md)\s*$", nav, re.M)
    return url, name, pages


def plain(page, url):
    """A page's Markdown, made to stand on its own."""
    text = (ROOT / page).read_text()
    text = SNIPPET.sub(lambda m: (ROOT / m.group(1)).read_text().rstrip("\n"), text)
    text = GITHUB_ONLY.sub("", text)

    def absolute(m):
        target = m.group(2)
        if re.match(r"^([a-z]+:|#|/)", target):
            return m.group(0)
        path, _, anchor = target.partition("#")
        full = posixpath.normpath(posixpath.join(posixpath.dirname(page), path))
        return m.group(1) + url + full + ("#" + anchor if anchor else "") + m.group(3)

    text = LINK.sub(absolute, text)
    return HREF.sub(absolute, text).rstrip("\n") + "\n"


def main():
    parser = argparse.ArgumentParser(description="Add plain-text copies of the guide to the built site.")
    parser.add_argument("site", help="the built site folder, usually site")
    parser.add_argument("--dry-run", action="store_true", help="show what would be written, write nothing")
    args = parser.parse_args()

    site = Path(args.site)
    if not (site / "index.html").is_file():
        sys.exit(f"{site} doesn't look like a built site (no index.html). Run zensical build first.")

    url, name, pages = settings()

    # Every menu page must be in llms.txt, linked by its plain copy.
    llms = (ROOT / "llms.txt").read_text()
    missing = [p for p in pages if f"{url}{p})" not in llms]
    if missing:
        sys.exit("llms.txt is missing these pages; add a line for each:\n  " + "\n  ".join(missing))

    writes = {}
    for page in pages + EXTRAS:
        writes[page] = plain(page, url)

    # The whole guide in one file: llms.txt's title and summary, then every page.
    intro = llms.split("\n## ", 1)[0].rstrip("\n")
    parts = [intro, f"This file holds every page of {name}, in reading order."]
    for page in pages:
        parts.append(f"---\n\nSource: {url}{page}\n\n{writes[page]}")
    writes["llms-full.txt"] = "\n\n".join(parts).rstrip("\n") + "\n"

    for rel, content in writes.items():
        size = len(content.encode())
        if args.dry_run:
            print(f"would write: {site / rel} ({size:,} bytes)")
        else:
            out = site / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(content)
            print(f"wrote:       {out} ({size:,} bytes)")


if __name__ == "__main__":
    main()
