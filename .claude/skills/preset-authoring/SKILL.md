---
name: preset-authoring
description: >-
  Author a Line 6 Helix Stadium preset recipe from a request such as "make an EVH lead tone" or
  "build a Billy Corgan Siamese Dream rhythm patch". Use whenever the user asks to create, design,
  make, or revise a guitar preset / tone / patch for the Helix Stadium. Produces a Markdown recipe
  that follows this repo's template and signal-chain conventions.
---

# Authoring a Helix Stadium preset recipe

Helix Stadium presets are a proprietary, non-text format — you **cannot** generate a preset file.
Your deliverable is a **recipe**: a precise,
dial-in-able Markdown spec the user enters by hand in the Helix Stadium app.
Optimise for "a human can recreate this exactly," not for prose.

## Before you start

Read these (they hold the facts and rules so you don't have to re-research):

- `docs/platform-reference.md` — routing, blocks, snapshots, expression pedals.
- `docs/model-parameters.md` — the per-model **parameter index** (confirmed control labels/units and the unverified
  queue).
  Check it before writing any block's params or flagging "confirm on unit".
- `reference/helix-stadium-models.md` — the **full verified model allowlist** (every amp/cab/effect,
  with the real gear each is "Based on").
  Use the *Based on* column to translate an artist's amp/pedal into the right Helix model.
  Only names from this list are valid.
- `docs/signal-chain-conventions.md` — canonical effect ordering and effects-loop simulation.
- `docs/powercab-212-plus.md` — FRFR vs speaker-model/IR and the Helix Cab-block coupling rule.
- `presets/_TEMPLATE.md` — the exact recipe format to copy.

## Workflow

1. **Clarify the target.**
   Artist, song/era, and role (clean / rhythm / lead / ambient).
   If the user named an artist, decide whether you need tone research.
2. **Research the tone (if needed).**
   Delegate to the `artist-tone-research` subagent for the artist's gear and signal chain —
   it keeps bulky web pages out of the main thread and returns a tight summary.
   Skip it for generic requests ("a warm jazz clean") you can design from first principles.
3. **Pick verified models.**
   Choose amp / cab / effect models that **actually exist on Helix Stadium**.
   Never invent a model name — every model you use must appear in `reference/helix-stadium-models.md` (the local
   allowlist).
   Match real gear to a model via that file's *Based on* column.
   **Prefer Agoura (and current Mono/Stereo) models over Legacy/HX captures of the same gear.**
   When two rows map to the same real amp/pedal, take the Agoura/current row, not the `Legacy` one —
   the Agoura amps are the newer Stadium-exclusive captures and often bundle multiple channels into one model
   (selectable via **Channel** / snapshots).
   Examples: Fender Bassman 5F6A → `US Tweedman` (not `Tweed Blues Brt`);
   Fender Twin Reverb → `US Double Black` (not `US Double Vib`); Vox AC-30 Top Boost → `Essex TB30CC` (not `Essex A30`);
   Marshall Super Lead → `Brit Plexi` (not `Brit Plexi Brt`).
   Use a Legacy model **only** when no Agoura/current equivalent exists (e.g. the Mu-Tron Bi-Phase is `Dual Phaser`
   (Legacy) only) — **or when the DSP budget forces a demotion in a multi-amp preset**;
   then swap to the non-Agoura model that best covers the voice the preset actually uses,
   preferring the "Guitar" tier over "Legacy Guitar" (worked example:
   the Plexi lane in `presets/billy-corgan-modern-rack.md` runs `Brit Trem Jump` —
   the jumped JTM-50 covers the low-drive clean/crunch voice and is the Super Tremolo's closest catalog relative).
4. **Order the chain** per `signal-chain-conventions.md`: pre-amp effects (wah, comp, gate, drive, EQ) before the Amp;
   time-based effects (mod, delay, reverb) after Amp+Cab to **simulate effects-loop placement** entirely inside the
   unit.
   The rig is all-internal — only reserve a `Send/Return`/`FX Loop` slot if the user explicitly wants the future ISP
   Decimator II 2-stage gate.
5. **Decide Powercab output.**
   Choose FRFR (Helix Cab block ON) or a Powercab speaker-model/IR preset (Helix Cab block OFF — never double-cab).
   Name the exact Powercab preset to select by hand (no L6 LINK yet).
   Set `powercab_mode`, `powercab_preset`, and `helix_cab` in the frontmatter accordingly.
6. **Assign controllers.**
   Onboard pedal: EXP 1 (wah/whammy auto-assign) / EXP 2 (volume auto-assign), toe-switch toggled.
   Two EX2s add expression on **Control A / Control C** and extra footswitches on **Control B / Control D** —
   see `docs/signal-chain-conventions.md` for the per-controller conventions.
7. **Choose the clean→distortion architecture** (see `signal-chain-conventions.md` → "Clean → distortion"):
   default to **one amp + snapshot-toggled drive/fuzz blocks** (most dynamic; the authentic EVH and Corgan method);
   use **two amps switched by snapshot** only when clean and dirty are genuinely different amps.
8. **Define snapshots.**
   Use snapshots for in-preset variations (clean/rhythm/lead) — list what each one bypasses or changes,
   rather than making separate presets.
9. **Write the recipe.**
   Copy `presets/_TEMPLATE.md` to `presets/<artist-or-name-slug>.md`, fill every section,
   and cite tone-research sources.
10. **Fill the Snapshot matrix.**
    Under `## Snapshots`, the `### Snapshot matrix` table has one column per snapshot (same names and order as the
    frontmatter `snapshots:` list) and one row per block that any snapshot toggles or parameter that differs.
    Bypass rows hold only `**ON**`, `off`, `opt`, or `—`; parameter rows hold the value.
    Only put a number where the recipe states one.
11. **Render the derived parts.**
    Run `uv run --script tools/render-recipe.py --apply` (no file arguments, so the README preset index is rebuilt too).
    It writes the chain diagram, the footswitch diagram, and the Build checklist between HTML-comment markers,
    from the recipe's tables and frontmatter — never hand-edit between the markers.
    The chain table's **Path** column sets the diagram's shape (`1A`/`2A`, `pre-split`, `Mix` — see the template),
    and "off by default" in Key params draws a block dashed and lists it in the checklist.
    Re-run it after any change to a table or the frontmatter.
12. **Validate, then lint.**
    Run `uv run --script tools/check-preset.py presets/<file>.md` and fix every ERROR (unknown model names,
    Powercab double-cab); review the warnings.
    Then run `uv run --script tools/reflow-markdown.py --apply presets/<file>.md` (semantic line breaks) and `make docs`
    (markdownlint-cli2), and fix to zero issues.

## Pre-finalize checklist

Before calling a recipe done, confirm all of these — these are the mistakes that recur:

- [ ] **Every model name is in the allowlist.**
      `tools/check-preset.py` passes with 0 errors.
- [ ] **Exact parameter labels**, not generic synonyms —
      the block's real controls (e.g. flanger is `Rate`/`Width`/`Manual`/`Regeneration`, not "rate/depth/regen").
      Verify against the manual mirror (`reference/helix-stadium-manual/effect-blocks.md`) or the unit;
      look up known sets in `docs/model-parameters.md` first,
      and record newly confirmed sets there (not just in the recipe).
- [ ] **Derived parts are current.**
      `uv run --script tools/render-recipe.py --check` exits 0.
- [ ] **Snapshot matrix matches** the frontmatter `snapshots:` list and the chain table's models.
- [ ] **No double-cab.**
      Powercab speaker-model/IR → Helix Cab block OFF; FRFR → Cab ON.
      Frontmatter `powercab_mode` and `helix_cab` agree.
- [ ] **Chain order** follows the effects-loop simulation: pre-amp effects before Amp; time-based after Amp+Cab.
- [ ] **Concrete values** everywhere (knob positions / numbers), no "crank it."
- [ ] **Full param spell-out** — every block lists every parameter it exposes, defaults included (e.g. Cab: Mic,
      Position, Angle, Distance, Low/High Cut, Level, Cab 2/Pan/Delay status).
- [ ] **Powercab preset named** for hand-selection (no L6 LINK yet).
- [ ] **Sources cited** for artist tones; `status` set honestly (`draft` until dialed on the unit).

## Hard rules

- Never fabricate model names, parameter ranges, or counts — verify or say "confirm on the unit."
- Keep parameter values concrete (knob positions / numeric values), not vague ("crank the gain").
- **Spell out every parameter a block exposes — no implicit defaults.**
  List defaults explicitly (e.g. the Cab block's full row: Mic, Position, Angle, Distance, Low/High Cut, Level 0.0 dB,
  Cab 2 No Cab with Pan/Delay unused).
  If a model's full set isn't in `docs/model-parameters.md` yet,
  list what's known and flag the rest "(confirm on unit)".
- One preset can hold up to 8 snapshots — use them before spawning extra presets.
- If a tone genuinely needs an external pedal the user doesn't own, say so rather than faking it.
