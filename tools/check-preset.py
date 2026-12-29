#!/usr/bin/env python3
"""Validate Helix Stadium preset recipes against the model allowlist and conventions.

Deterministic guardrail for recipes in presets/. It catches the failure modes
that are easy to miss by eye:

  ERROR (exit 1):
    - a backticked model name that isn't in the verified catalog
      (reference/helix-stadium-models.json) — i.e. an invented or mistyped model
    - a Powercab double-cab violation: the Helix Cab block and the Powercab
      speaker/IR modeling must never both be on (and FRFR needs the Cab on)

  WARN (exit 0):
    - a missing template section or required frontmatter key
    - a frontmatter amp:/cab: value not found in the catalog

Run on everything, or pass specific files:
    python3 tools/check-preset.py
    python3 tools/check-preset.py presets/eddie-van-halen-brown-sound.md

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
    text = path.read_text()
    errors: list[str] = []
    warns: list[str] = []

    # 1. Model names in the body (backticked) must exist in the catalog.
    for tok in dict.fromkeys(re.findall(r"`([^`]+)`", text)):  # de-dupe, keep order
        if is_model_candidate(tok) and tok not in names:
            errors.append(f"unknown model name `{tok}` — not in catalog (typo or invented?)")

    fm = parse_frontmatter(text)

    # 2. Required frontmatter keys.
    for key in REQUIRED_FRONTMATTER:
        if key not in fm or not fm[key]:
            warns.append(f"missing frontmatter key: {key}")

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
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            warns.append(f"missing section: ## {section}")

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
