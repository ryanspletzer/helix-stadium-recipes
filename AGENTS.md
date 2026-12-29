# Helix Stadium XL Floor — preset workspace

A repo to **store and design guitar presets** for a Line 6 Helix Stadium XL Floor,
monitored through a Line 6 Powercab 212 Plus.

## The core constraint

Helix Stadium presets are a **proprietary, non-text format** — they cannot be generated from text.
So the unit of work here is a **recipe**: a precise Markdown spec (signal chain, per-block parameters, snapshots,
expression assignments, Powercab setup) that the user dials in by hand in the Helix Stadium app.
Recipes live in `presets/`; exported binary backups live in `backups/`.

## When creating or editing a preset

Use the **`preset-authoring`** skill — it encodes the full workflow.
In short:

1. Apply the rules in `docs/signal-chain-conventions.md` (effect order;
   time-based effects after Amp+Cab to simulate effects-loop placement entirely inside the unit).
2. Use **only real Helix Stadium model names** —
   verify against `docs/platform-reference.md` or <https://line6.com/helix-stadium-models/>.
   **Never invent model names, parameter ranges, or counts.**
3. Set the Powercab output correctly (`docs/powercab-212-plus.md`): FRFR → Helix Cab block ON;
   speaker-model/IR → Helix Cab block OFF (never double-cab).
   No L6 LINK yet, so name the Powercab preset.
4. Copy `presets/_TEMPLATE.md`; fill every section; cite tone-research sources.
5. Fill the `### Snapshot matrix` (blocks and parameters × snapshots) by hand;
   its columns must match the frontmatter `snapshots:` list.
6. Run `uv run --script tools/render-recipe.py --apply` —
   it rebuilds everything between `<!-- …:start -->` / `<!-- …:end -->` markers (chain diagram, footswitch diagram,
   build checklist, README preset index) from the recipe's tables, so never edit those parts by hand.

For artist tones, delegate gear research to the **`artist-tone-research`** subagent (keeps bulky pages out of the main
thread).

## Rig facts

- All-internal rig — no external pedals today;
  the one planned exception is a future ISP Decimator II 2-stage gate (see conventions).
- Expression/controllers: the XL's onboard pedal (EXP 1 / EXP 2, toe-switch toggled) **plus two Line 6 EX2 pedals** —
  one on Control A/B, one on Control C/D (pedal = Control A/C expression; EX2 toe switch = Control B/D footswitch).
  See `docs/signal-chain-conventions.md` for per-controller conventions.
- Monitored via Powercab 212 Plus; speaker presets selected by hand until L6 LINK ships (it needs the unreleased Expand
  D10 box).

## Conventions

- This project defaults to **Sonnet** (`.claude/settings.json`);
  escalate per-session with `/model opus` only for genuinely hard reasoning.
- All Markdown must pass markdownlint-cli2 (`.markdownlint.yaml`, line length 120): `make docs`.
  Fix lint automatically.
- Markdown prose uses semantic line breaks (one sentence per line).
  `uv run --script tools/reflow-markdown.py --apply` re-wraps prose that way without changing how it renders.
- Python in `tools/` is standalone stdlib-only scripts with PEP 723 metadata;
  run them with `uv run --script tools/<name>.py`, never bare `python3`.
  They follow the house baseline in `ruff.toml`, with a type hint on every function signature.
  Lint and format check: `make lint`.
  Tests (pytest, in `tests/`): `make test`.
- Recipe validation and the generated-parts check: `make recipes`.
  `make check` runs all four targets.
- Keep this file lean — platform detail lives in `docs/` and the `helix-stadium-reference` skill, loaded on demand.

## House-rule exceptions

- `.github/workflows/ci.yml` triggers on `workflow_dispatch` only,
  not on `pull_request` and `push` to `main` (recorded 2026-12-29):
  automatic CI is overkill for a personal preset-recipe repo, and the same checks run locally before each commit.
