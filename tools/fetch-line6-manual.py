#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Mirror a Line 6 online manual to local Markdown (incrementally).

Line 6's manual site (manuals.line6.com) exposes two undocumented but stable
endpoints under any manual's base URL:

  <base>/__pagetree.json   -> recursive table of contents (title + path)
  <path>.md                -> the Markdown source of a single page

This script walks the page tree and saves every page's `.md` locally. It is
*incremental*: a page is only re-written when its content actually changed, so
re-running produces a clean git diff showing exactly what Line 6 updated. It
ends with a summary (firmware version, and which pages were added / changed /
removed) so a wrapper agent can relay just the delta.

Usage:
    uv run --script tools/fetch-line6-manual.py
    uv run --script tools/fetch-line6-manual.py \
        --base https://manuals.line6.com/en/helix-stadium/live \
        --out reference/helix-stadium-manual

Exit code 0 on success (whether or not anything changed); 1 if any page failed
to fetch. Stdlib only — no pip install required.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

DEFAULT_BASE = "https://manuals.line6.com/en/helix-stadium/live"
DEFAULT_OUT = "reference/helix-stadium-manual"
UA = "Mozilla/5.0 (manual-mirror; +https://manuals.line6.com)"
VERSION_RE = re.compile(rb'^version:\s*"?([^"\n]+?)"?\s*$', re.MULTILINE)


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


def slug_of(path: str) -> str:
    return urlsplit(path).path.rstrip("/").rsplit("/", 1)[-1]


def version_of(data: bytes) -> str | None:
    m = VERSION_RE.search(data)
    return m.group(1).decode("utf-8", "replace").strip() if m else None


def render_index(base: str, pages: list[tuple[str, str]], nodes: list[dict]) -> str:
    """Build a README that mirrors the manual's hierarchy as a nested list."""
    lines = [
        "# Line 6 manual mirror",
        "",
        f"Source: <{base}>  ",
        f"Fetched by `tools/fetch-line6-manual.py` ({len(pages)} pages).",
        "",
        "Files are stored flat (slugs are unique); this list preserves the manual's hierarchy.",
        "Re-run the fetcher to refresh; the firmware revision is in each page's frontmatter.",
        "",
        "## Contents",
        "",
    ]

    def emit(children: list[dict], depth: int) -> None:
        for node in children:
            lines.append(f"{'  ' * depth}- [{node['title']}]({slug_of(node['path'])}.md)")
            emit(node.get("children", []), depth + 1)

    emit(nodes, 0)
    lines.append("")
    return "\n".join(lines)


def write_if_changed(path: Path, data: bytes) -> bool:
    """Write only when content differs. Returns True if the file was written."""
    if path.exists() and path.read_bytes() == data:
        return False
    path.write_bytes(data)
    return True


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--base", default=DEFAULT_BASE, help="manual base URL (default: %(default)s)")
    ap.add_argument("--out", default=DEFAULT_OUT, help="output directory (default: %(default)s)")
    ap.add_argument(
        "--delay", type=float, default=0.3, help="seconds between requests (default: %(default)s)"
    )
    args = ap.parse_args()

    base = args.base.rstrip("/")
    origin = "{0.scheme}://{0.netloc}".format(urlsplit(base))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    old_version = next(
        (version_of(f.read_bytes()) for f in sorted(out.glob("*.md")) if f.name != "README.md"),
        None,
    )

    print(f"Fetching page tree from {base}/__pagetree.json")
    nodes = json.loads(fetch(f"{base}/__pagetree.json"))
    pages = walk_tree(nodes)
    print(f"  {len(pages)} pages in tree")

    added: list[str] = []
    changed: list[str] = []
    failed: list[str] = []
    new_version: str | None = None
    keep = {"README.md"}

    for i, (_title, path) in enumerate(pages, 1):
        slug = slug_of(path)
        dest = out / f"{slug}.md"
        keep.add(dest.name)
        try:
            data = fetch(f"{origin}{path}.md")
        except RuntimeError as exc:
            print(f"  [{i}/{len(pages)}] FAIL {slug}: {exc}", file=sys.stderr)
            failed.append(slug)
            continue
        if new_version is None:
            new_version = version_of(data)
        existed = dest.exists()
        if write_if_changed(dest, data):
            (added if not existed else changed).append(f"{slug}.md")
            print(f"  [{i}/{len(pages)}] {'ADD ' if not existed else 'CHG '}{slug}.md")
        time.sleep(args.delay)

    # Pages removed upstream: local .md files no longer present in the tree.
    removed = sorted(p.name for p in out.glob("*.md") if p.name not in keep)
    for name in removed:
        (out / name).unlink()

    write_if_changed(out / "README.md", render_index(base, pages, nodes).encode("utf-8"))

    # --- Summary (kept terse so a wrapper agent can relay it verbatim) ---
    if old_version == new_version:
        version_line = f"{new_version or 'unknown'} (unchanged)"
    else:
        version_line = f"{old_version or 'none'} -> {new_version or 'unknown'}"
    print("\n=== Manual refresh summary ===")
    print(f"Version:  {version_line}")
    print(
        f"Pages:    {len(pages)} total | {len(added)} added | "
        f"{len(changed)} changed | {len(removed)} removed | {len(failed)} failed"
    )
    if added:
        print(f"Added:    {', '.join(added)}")
    if changed:
        print(f"Changed:  {', '.join(changed)}")
    if removed:
        print(f"Removed:  {', '.join(removed)}")
    if not (added or changed or removed):
        print("No content changes since last fetch.")
    if failed:
        print(f"FAILED:   {', '.join(failed)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
