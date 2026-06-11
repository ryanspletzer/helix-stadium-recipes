# Signal-chain conventions

The rules every recipe in this repo follows. The `preset-authoring` skill enforces them.
For hardware facts (path/block/snapshot counts, model catalog) see
[`platform-reference.md`](platform-reference.md); for monitoring see
[`powercab-212-plus.md`](powercab-212-plus.md).

## Canonical block order

Default front-of-amp-to-output order:

```text
Wah / Volume → Compressor → Noise Gate → Drive / Distortion / Fuzz / Boost → EQ
  → Amp → Cab/IR → Modulation → Delay → Reverb → Output
```

This is a starting convention, not a law — deviate when a tone calls for it (e.g. fuzz before wah,
or modulation in front for a specific vintage sound), and say why in the recipe's notes.

## Pre-amp vs "in the loop" (the key idea)

A real amp's effects loop sits **after the preamp** (where the gain/distortion is generated) and feeds
the power amp, so time-based effects there stay clean and defined instead of being smeared by distortion.

On Helix Stadium the modeled **Amp block already includes the power amp**, so you reproduce that loop
placement purely by **ordering blocks** — no external loop hardware required:

- **Before the Amp block** (the "preamp input" position): wah, volume, compressor, noise gate, drives,
  boosts, pre-amp EQ. These hit the front of the amp like pedals into the input.
- **After the Amp + Cab blocks** (the "effects-loop" position): modulation, delay, reverb. These sit
  post-distortion, so repeats and washes stay articulate — exactly what an amp's FX loop achieves.

This is what "send/return loops simulated in the pedal" means here: it is achieved **entirely internally**
by placement, and is the default for every preset.

## Send / Return and FX Loop blocks

This rig is **all-internal** — no external pedals today. Treat `FX Loop` / `Send` / `Return` blocks as
**optional placeholders**, not part of the standard chain.

**The one anticipated exception** is a possible future **ISP Decimator II** (a 2-stage noise gate / the
"G String" style setup). A 2-stage gate works in two positions at once:

- **Stage 1** at the very front of the chain, keyed off the dry guitar signal, gates the input.
- **Stage 2** in the effects loop (post-preamp / after the Amp), gating the amplified/effected signal so
  decay tails cut cleanly.

When that hardware is in play, a recipe reserves an `FX Loop` block (with its Send pre-drive and Return
post-amp) for it. Until then, achieve the same two-position gating with Helix's **built-in Noise Gate
blocks** placed in those two spots.

## Expression pedals

The rig has **two external expression pedals**, EXP 1 and EXP 2 (the XL Floor itself supports up to four —
Control A/B and Control C/D — so there's room to add two more). Assign them per preset and document the
assignment:

- **EXP 1** — typically Wah or Volume; a wah block's toe-switch can toggle wah on/off.
- **EXP 2** — typically Whammy/pitch, or a multi-parameter **morph** (e.g. simultaneously open up gain,
  delay mix, and reverb for a swell into a solo).

Prefer assigning expression pedals to musically useful, real-time-swept parameters; static tone shaping
belongs in snapshots, not on a pedal.

## Snapshots before new presets

A single preset holds multiple **snapshots** — full state variations (block bypass + assigned parameter
values + routing). Use them for clean / rhythm / lead / ambient variations of one sound before creating
a separate preset. Reserve new presets for genuinely different rigs (different amp, radically different
chain).

## Output / monitoring (Powercab 212 Plus)

Every recipe declares how it is monitored, because it changes the Helix Cab block:

- **Powercab in FRFR / flat mode** → the Powercab is transparent, so the **Helix Cab/IR block stays ON**
  (Helix supplies the full amp+cab voicing).
- **Powercab in speaker-model / IR mode** → the Powercab supplies the cabinet voicing, so the
  **Helix Cab/IR block is turned OFF**. Never stack a Helix cab on top of a Powercab speaker model
  ("double-cab" — it smears and comb-filters the tone).

There is **no L6 LINK** between Helix Stadium and the Powercab yet — it requires the **unreleased Expand
D10** hardware box — so the Powercab preset is **selected by hand on the unit**. Each recipe names the
exact Powercab preset to use.
See [`powercab-212-plus.md`](powercab-212-plus.md) for details and the future upgrade path.
