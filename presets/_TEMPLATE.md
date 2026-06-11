---
name: Preset Name
artist: Artist Name or "Original"
songs:
  - Song or album reference
genre: rock
amp: Helix Stadium amp model used
cab: Helix Stadium cab/IR used, or "off (Powercab speaker model)"
based_on: Real gear this emulates (amp, pedals)
dsp_paths: 1            # 1 or 2 — how many DSP paths the preset uses
snapshots:
  - clean
  - rhythm
  - lead
powercab_mode: frfr     # frfr | speaker-model | ir
powercab_preset: "FRFR / Flat"   # exact Powercab preset to select by hand (no L6 LINK yet)
helix_cab: on           # on for FRFR; off when Powercab supplies the cab (speaker-model/ir)
status: draft           # draft | dialed-in | retired
tags:
  - example
---

# Preset Name

## Overview

One or two sentences: what tone this is, the song/era it targets, and what it's for.

## Signal chain

Blocks in order. Pre-amp effects before the Amp; time-based effects after Amp+Cab to simulate the
amp's effects loop entirely inside the unit. See `../docs/signal-chain-conventions.md`.

| # | Block | Model | Key params | Path | Notes |
|---|-------|-------|-----------|------|-------|
| 1 | Noise Gate | … | thr …, decay … | 1A | placement |
| 2 | Drive | … | gain …, level … | 1A | in front of amp |
| 3 | Amp | … | gain …, bass …, mid …, treble …, presence …, master … | 1A | |
| 4 | Cab / IR | … | mic …, distance … | 1A | OFF if Powercab in speaker mode |
| 5 | Delay | … | time …, fb …, mix … | 1A | post-amp = "in the loop" |
| 6 | Reverb | … | decay …, mix … | 1A | |

## Snapshots

| Snapshot | What changes |
|----------|--------------|
| Clean | Drive off, amp gain via snapshot value, delay low mix |
| Rhythm | Drive on, tighter gate |
| Lead | Boost on, delay + reverb up, level boost |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 | Wah or Volume (toe-switch toggles) |
| EXP 2 | Whammy / parameter morph |
| FX Loop slot | Reserved for future ISP Decimator II 2-stage gate (omit if unused) |

## Dial-in notes

Guitar/pickup choice, picking dynamics, and any gotchas (e.g. gain staging, output level).

## Powercab setup

- **Mode:** FRFR _or_ speaker-model/IR.
- **Powercab preset to select:** name/slot (select by hand — no L6 LINK yet).
- **Helix Cab block:** ON for FRFR, OFF for speaker-model/IR (never double-cab).

## References / sources

- Tone research citations (URLs).
