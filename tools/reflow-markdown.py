#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Reflow Markdown prose to semantic line breaks without changing how it renders.

House style puts each sentence on its own line, and breaks a sentence that is
still too long after a clause (comma, semicolon, colon, dash). This script
re-wraps paragraphs, list items, and block quotes that way. It only moves line
breaks inside a paragraph, so the rendered output is the same.

Left exactly as they are:

  - YAML frontmatter, fenced code, tables, headings, HTML comments and blocks
  - everything between a generated `<!-- name:start ... -->` / `<!-- name:end -->`
    pair (tools/render-recipe.py owns those)
  - any paragraph that uses a hard line break (two trailing spaces or a backslash)

Inside prose, a line never breaks within inline code or a link, and never at a
point where the next line would start like a list item, heading, or quote.

Modes (one named outcome per file: current, stale, updated):
    uv run --script tools/reflow-markdown.py            dry run: report, change nothing
    uv run --script tools/reflow-markdown.py --apply    rewrite stale files
    uv run --script tools/reflow-markdown.py --check    exit 1 if any file is stale

Default files: every tracked *.md outside reference/ (the vendored manual).
Stdlib only.
"""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIDTH = 120
SPACE = "\x00"  # stands in for a space that must not become a line break

# Only the last `>` may take a trailing space, so there is one way to match a run of
# quote marks: an optional space after each one made the pattern backtrack exponentially.
QUOTE_RE = re.compile(r"^((?:(?:[ \t]*>)+[ \t]?)?)(.*)$")
MARKER_RE = re.compile(r"^([-*+]|\d+[.)])([ \t]+)(\[[ xX]\][ \t]+)?(?=\S)")
# A line that starts a block of its own, so it can neither join the paragraph
# above it nor be produced as the start of a wrapped line.
BLOCK_START_RE = re.compile(
    r"^(?:[-*+][ \t]|\d+[.)][ \t]|#{1,6}(?:[ \t]|$)|>|\||<(?!https?:)|```|~~~|\[!|\[[^\]]+\]:"
    r"|(?:[-*_][ \t]*){3,}$|=+[ \t]*$)"
)
PROTECTED_RE = re.compile(r"`[^`]*`|!?\[[^\]]*\]\([^)]*\)|<[^>\s]+>")
SENTENCE_END_RE = re.compile(r"[.!?][\"')\]*_]*$")
NOT_A_SENTENCE_END_RE = re.compile(r"(?:\b(?:e\.g|i\.e|vs|cf|approx|etc)\.|\b[A-Z]\.|\.\.\.)$")
SENTENCE_START_RE = re.compile(r"^[\"'(\[*_`]*[A-Z0-9`]")
CLAUSE_END_RE = re.compile(r"(?:[,;:][\"')\]*_]*|\u2014|\u2013)$")
GENERATED_START_RE = re.compile(r"^<!-- ([a-z-]+):start\b.*-->$")


def starts_block(word_line: str) -> bool:
    return bool(BLOCK_START_RE.match(word_line.replace(SPACE, " ")))


def mask(text: str) -> str:
    """Hide the spaces inside code spans, links, and autolinks."""
    return PROTECTED_RE.sub(lambda m: m.group(0).replace(" ", SPACE), text)


def sentences(words: list[str]) -> list[list[str]]:
    """Split a paragraph's words into sentences."""
    out: list[list[str]] = [[]]
    for i, word in enumerate(words):
        out[-1].append(word)
        if i + 1 == len(words):
            break
        nxt = words[i + 1]
        if (
            SENTENCE_END_RE.search(word)
            and not NOT_A_SENTENCE_END_RE.search(word.rstrip("\"')]*_"))
            and SENTENCE_START_RE.match(nxt)
            and not starts_block(nxt + " ")
        ):
            out.append([])
    return out


def wrap(words: list[str], width: int) -> list[str]:
    """Lines for one sentence: whole if it fits, else broken after clauses."""
    lines: list[str] = []
    rest = words
    while rest:
        if len(" ".join(rest)) <= width:
            lines.append(" ".join(rest))
            break
        fit = 1
        while fit < len(rest) and len(" ".join(rest[: fit + 1])) <= width:
            fit += 1
        allowed = [
            n for n in range(1, fit + 1) if n < len(rest) and not starts_block(rest[n] + " ")
        ]
        clause = [
            n
            for n in allowed
            if CLAUSE_END_RE.search(rest[n - 1]) and len(" ".join(rest[:n])) >= width // 3
        ]
        cut = (clause or allowed or [len(rest)])[-1]
        lines.append(" ".join(rest[:cut]))
        rest = rest[cut:]
    return lines


def reflow_paragraph(text: str, first_width: int, width: int) -> list[str]:
    """Semantic lines for one paragraph's text (no prefixes)."""
    out: list[str] = []
    for sentence in sentences(mask(text).split()):
        out += wrap(sentence, first_width if not out else width)
    return [line.replace(SPACE, " ") for line in out]


def split_prefix(line: str) -> tuple[str, str, str]:
    """(quote prefix, list marker with its spacing, content) of a line."""
    m = QUOTE_RE.match(line)
    quote, rest = m.groups() if m else ("", line)
    indent = rest[: len(rest) - len(rest.lstrip())]
    rest = rest.lstrip()
    mm = MARKER_RE.match(rest)
    marker = mm.group(0) if mm else ""
    return quote, indent + marker, rest[len(marker) :]


def reflow(text: str) -> str:
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    if lines and lines[0] == "---":  # frontmatter
        end = next((n for n in range(1, len(lines)) if lines[n] == "---"), 0)
        out += lines[: end + 1]
        i = end + 1
    while i < len(lines):
        line = lines[i]
        quote, lead, content = split_prefix(line)
        generated = GENERATED_START_RE.match(line)
        if generated:
            end_mark = f"<!-- {generated.group(1)}:end -->"
            end = next((n for n in range(i, len(lines)) if lines[n] == end_mark), i)
            out += lines[i : end + 1]
            i = end + 1
            continue
        if content.startswith(("```", "~~~")):
            fence = content[:3]
            end = next(
                (
                    n
                    for n in range(i + 1, len(lines))
                    if split_prefix(lines[n])[2].startswith(fence)
                ),
                len(lines) - 1,
            )
            out += lines[i : end + 1]
            i = end + 1
            continue
        if not content.strip() or starts_block(content):
            out.append(line)
            i += 1
            continue
        # A paragraph: this line plus the plain lines that continue it.
        block = [content]
        j = i + 1
        while j < len(lines):
            q, nlead, ncontent = split_prefix(lines[j])
            marker_free = nlead.strip() == ""
            if (
                bool(q.strip()) != bool(quote.strip())
                or not ncontent.strip()
                or not marker_free
                or starts_block(ncontent)
            ):
                break
            block.append(ncontent)
            j += 1
        raw = lines[i:j]
        if any(x.endswith(("  ", "\\")) for x in raw):
            out += raw
        else:
            first = quote + lead
            # Continuation lines keep the quote marks and align under the item's text.
            cont = quote + " " * len(lead)
            flowed = reflow_paragraph(
                " ".join(x.strip() for x in block), WIDTH - len(first), WIDTH - len(cont)
            )
            out += [(first if n == 0 else cont) + x for n, x in enumerate(flowed)]
        i = j
    return "\n".join(out)


def default_files() -> list[Path]:
    listed = subprocess.run(  # noqa: S603 -- fixed git command, no user input
        ["git", "-C", str(ROOT), "ls-files", "*.md"],  # noqa: S607 -- git from PATH
        check=True,
        capture_output=True,
        text=True,
    ).stdout.split("\n")
    return [ROOT / f for f in listed if f and not f.startswith("reference/")]


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument(
        "files", nargs="*", help="Markdown files (default: all tracked, not reference/)"
    )
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="rewrite stale files")
    mode.add_argument("--check", action="store_true", help="exit 1 if any file is stale")
    args = ap.parse_args()

    stale = 0
    for path in [Path(f).resolve() for f in args.files] or default_files():
        text = path.read_text()
        new = reflow(text)
        if new == text:
            outcome = "current"
        elif args.apply:
            path.write_text(new)
            outcome = "updated"
        else:
            outcome = "stale"
            stale += 1
        shown = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        print(f"{outcome:8} {shown}")
    if stale and not args.apply:
        print(f"\n{stale} file(s) stale — run: uv run --script tools/reflow-markdown.py --apply")
    return 1 if (stale and args.check) else 0


if __name__ == "__main__":
    raise SystemExit(main())
