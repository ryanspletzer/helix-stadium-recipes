# Line 6 Helix Stadium XL Floor — presets

A personal workspace to **store, design, and iterate on guitar presets** for a Line 6 Helix Stadium
XL Floor, monitored through a Line 6 Powercab 212 Plus — with help from Claude.

## Why this is a "recipe" repo, not a preset-file repo

Helix Stadium presets are a **proprietary, non-text format** with no tooling to generate them from
scratch. So this repo doesn't try to compile presets. Instead, each preset is captured as a
**human-readable recipe** — the full signal chain, every block's parameters, snapshots, expression-pedal
assignments, and Powercab setup — that you **dial in by hand** in the Helix Stadium app. The exported
binary preset is kept alongside as a backup.

This keeps tones **diffable, reviewable, and version-controlled**, and lets you ask Claude to design new
ones with correct effect ordering and effects-loop placement.

## Workflow

1. Ask Claude (or yourself) for a tone — e.g. _"an Eddie Van Halen brown-sound lead with the delay in the
   loop"_ or _"a Billy Corgan_ Siamese Dream _rhythm wall"_.
2. Claude writes a recipe into `presets/` following the repo's conventions (see below).
3. `python3 tools/check-preset.py` validates the recipe —
   every model name must exist in the verified catalog (`reference/helix-stadium-models.json`),
   and the Helix Cab block and Powercab speaker modeling must never both be on.
   CI runs the same check on every push and PR.
4. `python3 tools/render-chain.py --apply` draws each recipe's signal chain as a Mermaid flowchart,
   generated from the recipe's own table, for a quick visual reference while building the preset in the app.
   `--check` fails when a diagram no longer matches its table.
5. You dial it into the Helix Stadium app, tweak to taste, and update the recipe with what you changed.
6. Export the preset from the Stadium Librarian into `backups/` as a backup.

## Layout

```text
presets/        Preset recipes (Markdown + YAML frontmatter). _TEMPLATE.md is the format.
backups/        Exported binary preset backups (.hsp-family), tracked in plain git.
docs/           Reference: platform facts, signal-chain conventions, Powercab guidance.
reference/      Verified model catalog (JSON + Markdown) and a mirrored copy of the Line 6 manual.
tools/          Stdlib-only Python: the recipe validator, the chain-diagram renderer, and the catalog/manual fetchers.
.claude/        Project Claude config: skills, the tone-research agent, Sonnet default.
```

## Key references

- [`docs/platform-reference.md`](docs/platform-reference.md) — routing, blocks, snapshots, model catalog.
- [`docs/signal-chain-conventions.md`](docs/signal-chain-conventions.md) — effect order and simulating
  an amp's effects loop entirely inside the unit.
- [`docs/powercab-212-plus.md`](docs/powercab-212-plus.md) — FRFR vs speaker-model/IR and the
  Helix-Cab-block rule (there is no L6 LINK to the Powercab yet).

## Rig

All-internal signal chain (no external pedals today; a future ISP Decimator II 2-stage gate is the one
planned exception), two external expression pedals, monitored via a Powercab 212 Plus.

## Future automation

The Helix Stadium editor talks to the hardware over Wi-Fi via an OSC-like protocol, and third parties
have already demonstrated reading/writing parameters programmatically. If that matures (or Line 6 ships
the **Expand D10** box that enables L6 LINK for the Stadium), the structured recipes here could one day be
**pushed to the device automatically**. The repo is intentionally structured to make that feasible later — but today, recipes
are dialed in by hand.
