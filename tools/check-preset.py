#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Validate Helix Stadium preset recipes against the model allowlist and conventions.

Deterministic guardrail for recipes in presets/. It catches the failure modes
that are easy to miss by eye:

  ERROR (exit 1):
    - a backticked model name that isn't in the verified catalog
      (reference/helix-stadium-models.json) — i.e. an invented or mistyped model
    - a Powercab double-cab violation: the Helix Cab block and the Powercab
      speaker/IR modeling must never both be on (and FRFR needs the Cab on)
    - a Snapshot matrix whose columns differ from the frontmatter snapshots:
      list, that names a model missing from the signal chain, or whose bypass
      rows hold anything but ON / off / opt / —

  WARN (exit 0):
    - a missing template section, Snapshot matrix, or required frontmatter key
    - a frontmatter amp:/cab: value not found in the catalog

Run on everything, or pass specific files:
    uv run --script tools/check-preset.py
    uv run --script tools/check-preset.py presets/eddie-van-halen-brown-sound.md

Regenerate the catalog with tools/fetch-line6-models.py. Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CATALOG = "reference/helix-stadium-models.json"
REQUIRED_SECTIONS = [
    "Signal chain",
    "Snapshots",
    "Controllers / expression",
    "Dial-in notes",
    "Powercab setup",
    "References / sources",
]
MATRIX_HEADING = "### Snapshot matrix"
BYPASS_CELLS = {"on", "off", "opt", "—"}
REQUIRED_FRONTMATTER = ["name", "amp", "cab", "powercab_mode", "helix_cab", "status"]
# Backticked tokens shaped like model names but that are structural blocks or
# routing primitives, not catalog models — never flag these as unknown.
NON_MODEL_BLOCKS = {
    "Split",
    "Merge",
    "Mixer",
    "Send",
    "Return",
    "Send/Return",
    "Input",
    "Output",
    "FX Loop",
    "Loop",
}


def load_catalog(path: Path) -> set[str]:
    data = json.loads(path.read_text())
    return {m["name"] for models in data.values() for m in models}


def parse_frontmatter(text: str) -> dict[str, str]:
    """Tiny scalar-only YAML frontmatter reader (key: value per line)."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    fm: dict[str, str] = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if km:
            fm[km.group(1)] = scalar_value(km.group(2))
    return fm


def scalar_value(raw: str) -> str:
    """Strip an inline YAML comment and surrounding quotes from a scalar,
    e.g. 'frfr     # frfr | speaker-model | ir' -> 'frfr'. A '#' inside a
    double-quoted value is kept."""
    raw = raw.strip()
    if raw.startswith('"'):
        end = raw.find('"', 1)
        if end != -1:
            return raw[1:end]
    return re.sub(r"(^|\s)#.*$", "", raw).strip()


def frontmatter_list(text: str, key: str) -> list[str]:
    """Items of a block-style YAML list in the frontmatter, e.g. snapshots:."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return []
    items: list[str] = []
    inside = False
    for line in m.group(1).splitlines():
        if re.match(r"^[a-z_]+:", line):
            inside = line.startswith(f"{key}:")
        elif inside and line.strip().startswith("- "):
            items.append(scalar_value(line.strip()[2:]))
    return items


def section(text: str, heading: str) -> str:
    """Body of a Markdown section, up to the next heading of the same or higher level."""
    level = len(heading) - len(heading.lstrip("#"))
    m = re.search(rf"^{re.escape(heading)}\s*$(.*?)(?=^#{{1,{level}}} |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def check_snapshot_matrix(text: str) -> tuple[list[str], list[str]]:
    """The matrix must agree with the frontmatter snapshots and the signal chain."""
    body = section(text, MATRIX_HEADING)
    rows = [
        [c.strip() for c in line.strip().strip("|").split("|")]
        for line in body.splitlines()
        if line.startswith("|")
    ]
    if len(rows) < 3:
        return [], [f"missing section: {MATRIX_HEADING} (with a table)"]
    errors: list[str] = []
    want = [s.lower() for s in frontmatter_list(text, "snapshots")]
    got = [c.lower() for c in rows[0][1:]]
    if got != want:
        errors.append(f"snapshot matrix columns {got} differ from frontmatter snapshots {want}")
    chain_models = set(re.findall(r"`([^`]+)`", section(text, "## Signal chain")))
    for row in rows[2:]:
        errors.extend(
            f"snapshot matrix row `{tok}` is not a model in the signal chain"
            for tok in re.findall(r"`([^`]+)`", row[0])
            if tok not in chain_models
        )
        if re.fullmatch(r"`[^`]+`", row[0]):
            bad = [c for c in row[1:] if c.replace("*", "").lower() not in BYPASS_CELLS]
            if bad:
                errors.append(f"snapshot matrix bypass row {row[0]} has non-bypass cells: {bad}")
    return errors, []


def model_from_frontmatter(value: str) -> str:
    """Strip trailing notes from an amp:/cab: value to get the bare model name,
    e.g. '4x12 Greenback 25 (FRFR) — or OFF ...' -> '4x12 Greenback 25'."""
    return re.split(r"\s+\(|\s+[—-]{1,2}\s+", value, maxsplit=1)[0].strip()


def is_model_candidate(tok: str) -> bool:
    """A backticked token that looks like a model name (Title/digit-led, no path
    or key punctuation), excluding known structural blocks."""
    if tok in NON_MODEL_BLOCKS:
        return False
    if "/" in tok or ":" in tok or tok.endswith(".md"):
        return False
    return bool(re.match(r"^[A-Z0-9]", tok))


def check(path: Path, names: set[str]) -> tuple[list[str], list[str]]:
    # Fenced blocks (the generated Mermaid diagrams) are dropped first: a ``` fence
    # would otherwise unbalance the inline-backtick pairing for the rest of the file.
    text = re.sub(r"^```.*?^```[^\n]*$", "", path.read_text(), flags=re.M | re.S)
    errors: list[str] = []
    warns: list[str] = []

    # 1. Model names in the body (backticked) must exist in the catalog.
    errors.extend(
        f"unknown model name `{tok}` — not in catalog (typo or invented?)"
        for tok in dict.fromkeys(re.findall(r"`([^`]+)`", text))  # de-dupe, keep order
        if is_model_candidate(tok) and tok not in names
    )

    fm = parse_frontmatter(text)

    # 2. Required frontmatter keys.
    warns.extend(
        f"missing frontmatter key: {key}"
        for key in REQUIRED_FRONTMATTER
        if key not in fm or not fm[key]
    )

    # 3. Frontmatter amp/cab should name a real model.
    for key in ("amp", "cab"):
        if fm.get(key):
            bare = model_from_frontmatter(fm[key])
            if bare and bare.lower() not in {"off", "none"} and bare not in names:
                warns.append(f"frontmatter {key}: '{bare}' not found in catalog")

    # 4. Powercab cab-block coupling (never double-cab; FRFR needs the Cab on).
    mode = fm.get("powercab_mode", "").lower()
    cab = fm.get("helix_cab", "").lower()
    if mode and cab:
        wants_cab_off = "speaker" in mode or "ir" in mode
        wants_cab_on = "frfr" in mode or "flat" in mode
        if wants_cab_off and cab != "off":
            errors.append(
                f"double-cab: powercab_mode '{mode}' needs helix_cab off, but it is '{cab}'"
            )
        if wants_cab_on and cab != "on":
            errors.append(f"powercab_mode '{mode}' (FRFR) needs helix_cab on, but it is '{cab}'")

    # 5. Required template sections.
    headings = set(re.findall(r"^##\s+(.+?)\s*$", text, re.M))
    warns.extend(
        f"missing section: ## {section}" for section in REQUIRED_SECTIONS if section not in headings
    )

    # 6. Snapshot matrix agrees with the frontmatter and the signal chain.
    matrix_errors, matrix_warns = check_snapshot_matrix(text)
    errors += matrix_errors
    warns += matrix_warns

    return errors, warns


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument(
        "files",
        nargs="*",
        help="preset files (default: all presets/*.md; _TEMPLATE.md is always skipped)",
    )
    ap.add_argument(
        "--catalog", default=CATALOG, help="model allowlist JSON (default: %(default)s)"
    )
    args = ap.parse_args()

    catalog_path = Path(args.catalog)
    if not catalog_path.exists():
        print(
            f"ERROR: catalog not found at {catalog_path} — run tools/fetch-line6-models.py",
            file=sys.stderr,
        )
        return 2
    names = load_catalog(catalog_path)

    if args.files:
        # Skip the template even under a shell glob (its frontmatter is placeholders).
        files = [p for p in map(Path, args.files) if p.name != "_TEMPLATE.md"]
    else:
        files = sorted(p for p in Path("presets").glob("*.md") if p.name != "_TEMPLATE.md")

    total_errors = 0
    for path in files:
        errors, warns = check(path, names)
        total_errors += len(errors)
        if not errors and not warns:
            print(f"✓ {path}  (OK)")
            continue
        print(f"{'✗' if errors else '⚠'} {path}")
        for e in errors:
            print(f"    ERROR  {e}")
        for w in warns:
            print(f"    warn   {w}")

    print(f"\n{len(files)} file(s), {total_errors} error(s)")
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
