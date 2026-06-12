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
Your deliverable is a **recipe**: a precise, dial-in-able Markdown spec the user enters by hand in the
Helix Stadium app. Optimise for "a human can recreate this exactly," not for prose.

## Before you start

Read these (they hold the facts and rules so you don't have to re-research):

- `docs/platform-reference.md` — routing, blocks, snapshots, model catalog, expression pedals.
- `docs/signal-chain-conventions.md` — canonical effect ordering and effects-loop simulation.
- `docs/powercab-212-plus.md` — FRFR vs speaker-model/IR and the Helix Cab-block coupling rule.
- `presets/_TEMPLATE.md` — the exact recipe format to copy.

## Workflow

1. **Clarify the target.** Artist, song/era, and role (clean / rhythm / lead / ambient). If the user
   named an artist, decide whether you need tone research.
2. **Research the tone (if needed).** Delegate to the `artist-tone-research` subagent for the artist's
   gear and signal chain — it keeps bulky web pages out of the main thread and returns a tight summary.
   Skip it for generic requests ("a warm jazz clean") you can design from first principles.
3. **Pick verified models.** Choose amp / cab / effect models that **actually exist on Helix Stadium**.
   Never invent a model name — confirm against `docs/platform-reference.md`, and if unsure, check
   <https://line6.com/helix-stadium-models/>. Prefer the Agoura Stadium-exclusive amps where they fit.
4. **Order the chain** per `signal-chain-conventions.md`: pre-amp effects (wah, comp, gate, drive, EQ)
   before the Amp; time-based effects (mod, delay, reverb) after Amp+Cab to **simulate effects-loop
   placement** entirely inside the unit. The rig is all-internal — only reserve a `Send/Return`/`FX Loop`
   slot if the user explicitly wants the future ISP Decimator II 2-stage gate.
5. **Decide Powercab output.** Choose FRFR (Helix Cab block ON) or a Powercab speaker-model/IR preset
   (Helix Cab block OFF — never double-cab). Name the exact Powercab preset to select by hand (no L6 LINK
   yet). Set `powercab_mode`, `powercab_preset`, and `helix_cab` in the frontmatter accordingly.
6. **Assign expression pedals.** Map EXP 1 / EXP 2 (e.g. wah/volume, whammy, or a parameter morph).
7. **Choose the clean→distortion architecture** (see `signal-chain-conventions.md` → "Clean → distortion"):
   default to **one amp + snapshot-toggled drive/fuzz blocks** (most dynamic; the authentic EVH and Corgan
   method); use **two amps switched by snapshot** only when clean and dirty are genuinely different amps.
8. **Define snapshots.** Use snapshots for in-preset variations (clean/rhythm/lead) — list what each one
   bypasses or changes, rather than making separate presets.
9. **Write the recipe.** Copy `presets/_TEMPLATE.md` to `presets/<artist-or-name-slug>.md`, fill every
   section, and cite tone-research sources.
10. **Lint.** Run markdownlint-cli2 (the `mdlinter` skill) and fix to zero issues.

## Hard rules

- Never fabricate model names, parameter ranges, or counts — verify or say "confirm on the unit."
- Keep parameter values concrete (knob positions / numeric values), not vague ("crank the gain").
- One preset can hold up to 8 snapshots — use them before spawning extra presets.
- If a tone genuinely needs an external pedal the user doesn't own, say so rather than faking it.
