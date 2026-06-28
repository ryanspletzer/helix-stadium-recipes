#!/usr/bin/env python3
"""Mirror a Line 6 online manual to local Markdown.

Line 6's manual site (manuals.line6.com) exposes two undocumented but stable
endpoints under any manual's base URL:

  <base>/__pagetree.json   -> recursive table of contents (title + path)
  <path>.md                -> the Markdown source of a single page

This script walks the page tree and saves every page's `.md` locally, so the
manual can be read offline / by tools without re-fetching. Re-run it to refresh
when Line 6 publishes a new firmware revision (the version is in each page's
YAML frontmatter).

Usage:
    python3 tools/fetch-line6-manual.py
    python3 tools/fetch-line6-manual.py --base https://manuals.line6.com/en/helix-stadium/live --out reference/helix-stadium-manual

Stdlib only — no pip install required.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

DEFAULT_BASE = "https://manuals.line6.com/en/helix-stadium/live"
DEFAULT_OUT = "reference/helix-stadium-manual"
UA = "Mozilla/5.0 (manual-mirror; +https://manuals.line6.com)"


def fetch(url: str, *, retries: int = 3, delay: float = 1.0) -> bytes:
    """GET a URL with a browser UA and simple retry/backoff."""
    last: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except (urllib.error.URLError, urllib.error.HTTPError) as exc:
            last = exc
            if attempt < retries:
                time.sleep(delay * attempt)
    raise RuntimeError(f"failed to fetch {url}: {last}")


def walk_tree(nodes: list[dict]) -> list[tuple[str, str]]:
    """Flatten the pagetree into (title, path) pairs, depth-first, in order."""
    out: list[tuple[str, str]] = []
    for node in nodes:
        out.append((node["title"], node["path"]))
        out.extend(walk_tree(node.get("children", [])))
    return out


def render_index(base: str, pages: list[tuple[str, str]], nodes: list[dict]) -> str:
    """Build a README that mirrors the manual's hierarchy as a nested list."""
    lines = [
        "# Line 6 manual mirror",
        "",
        f"Source: <{base}>  ",
        f"Fetched by `tools/fetch-line6-manual.py` ({len(pages)} pages).",
        "",
        "Re-run the fetcher to refresh; the firmware revision is in each page's frontmatter.",
        "",
        "## Contents",
        "",
    ]

    def slug(path: str) -> str:
        return urlsplit(path).path.rstrip("/").rsplit("/", 1)[-1]

    def emit(children: list[dict], depth: int) -> None:
        for node in children:
            lines.append(f"{'  ' * depth}- [{node['title']}]({slug(node['path'])}.md)")
            emit(node.get("children", []), depth + 1)

    emit(nodes, 0)
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", default=DEFAULT_BASE, help="manual base URL (default: %(default)s)")
    ap.add_argument("--out", default=DEFAULT_OUT, help="output directory (default: %(default)s)")
    ap.add_argument("--delay", type=float, default=0.3, help="seconds between requests (default: %(default)s)")
    args = ap.parse_args()

    base = args.base.rstrip("/")
    origin = "{0.scheme}://{0.netloc}".format(urlsplit(base))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    print(f"Fetching page tree from {base}/__pagetree.json")
    nodes = json.loads(fetch(f"{base}/__pagetree.json"))
    pages = walk_tree(nodes)
    print(f"  {len(pages)} pages")

    failures: list[str] = []
    for i, (title, path) in enumerate(pages, 1):
        slug = urlsplit(path).path.rstrip("/").rsplit("/", 1)[-1]
        url = f"{origin}{path}.md"
        try:
            data = fetch(url)
        except RuntimeError as exc:
            print(f"  [{i}/{len(pages)}] FAIL {slug}: {exc}", file=sys.stderr)
            failures.append(slug)
            continue
        (out / f"{slug}.md").write_bytes(data)
        print(f"  [{i}/{len(pages)}] {slug}.md  ({len(data)} bytes)  {title}")
        time.sleep(args.delay)

    (out / "README.md").write_text(render_index(base, pages, nodes))
    print(f"Wrote {len(pages) - len(failures)} pages + README.md to {out}/")
    if failures:
        print(f"WARNING: {len(failures)} page(s) failed: {', '.join(failures)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
