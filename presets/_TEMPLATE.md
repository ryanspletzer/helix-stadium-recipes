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

Spell out **every parameter the block exposes**, including ones left at default — check
`../docs/model-parameters.md` for known full sets, and flag unknowns "(confirm on unit)".

| # | Block | Model | Key params | Path | Notes |
|---|-------|-------|-----------|------|-------|
| 1 | Noise Gate | … | Threshold …, Decay … | 1A | placement |
| 2 | Drive | … | Gain …, Level … | 1A | in front of amp |
| 3 | Amp | … | Drive …, Bass …, Mid …, Treble …, Presence …, Master …, Level …, Sag/Ripple … | 1A | |
| 4 | Cab / IR | … | Mic …, Position …, Angle …, Distance …, Low/High Cut …, Level …, Cab 2 … | 1A | OFF if Powercab in speaker mode |
| 5 | Delay | … | Time …, Feedback …, Mix …, Headroom …, Trails … | 1A | post-amp = "in the loop" |
| 6 | Reverb | … | Decay …, Predelay …, Mix …, Level …, Trails … | 1A | |

## Snapshots

| Snapshot | What changes |
|----------|--------------|
| Clean | Drive off, amp gain via snapshot value, delay low mix |
| Rhythm | Drive on, tighter gate |
| Lead | Boost on, delay + reverb up, level boost |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Wah or `Pitch Wham` Position auto-assigns here; bypass on the onboard toe switch |
| EXP 2 (onboard) | Volume for swells and cleanup (a `Volume` block's Position auto-assigns to EXP 2) |
| Control A (EX2 #1 pedal) | Primary morph (e.g. lead lift: amp Level + delay Mix) |
| Control B (EX2 #1 toe switch) | Extra stomp toggle (works in any footswitch mode) |
| Control C (EX2 #2 pedal) | Secondary sweep (e.g. trem Speed, phaser Rate) |
| Control D (EX2 #2 toe switch) | Extra stomp toggle |
| FX Loop slot | Reserved for future ISP Decimator II 2-stage gate (omit if unused) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Dial-in notes

Guitar/pickup choice, picking dynamics, and any gotchas (e.g. gain staging, output level).

## Powercab setup

- **Mode:** FRFR _or_ speaker-model/IR.
- **Powercab preset to select:** name/slot (select by hand — no L6 LINK yet).
- **Helix Cab block:** ON for FRFR, OFF for speaker-model/IR (never double-cab).

## References / sources

- Tone research citations (URLs).
