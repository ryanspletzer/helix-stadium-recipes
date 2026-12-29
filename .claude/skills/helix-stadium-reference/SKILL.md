---
name: helix-stadium-reference
description: >-
  Authoritative facts about the Line 6 Helix Stadium XL Floor and Powercab 212 Plus rig — signal routing,
  blocks, snapshots, footswitches, expression inputs, the amp/cab/effect catalog, the user IR loader, file
  formats, and Powercab monitoring. Use when discussing, designing, or troubleshooting Helix Stadium tones
  so the numbers and model names are correct without re-researching.
---

# Helix Stadium XL Floor — quick reference

Use these verified facts when working on presets.
For full detail and sources, see `docs/platform-reference.md` and `docs/powercab-212-plus.md`;
for ordering rules see `docs/signal-chain-conventions.md`.

## Hardware essentials

- **Dual DSP**, **4 paths** (1A/1B, 2A/2B), **up to 12 blocks per path**.
  Parallel via **Split** (Y / A/B / Crossover / Dynamic) → **Merge > Mixer**.
- **8 snapshots per preset**; **12 footswitches (FS1–FS12)**.
- **4 expression-pedal inputs** (Control A/B, Control C/D) — this rig uses 2 pedals today.

## Models

- **~139 amps listed** (135 distinct; some appear as both **Agoura** new-method and **Legacy/HX** old-method under one
  name) and **70 cabs** at firmware 1.3 — see `reference/helix-stadium-models.md` for exact, regenerable counts;
  don't hard-code.
- **User WAV IR loader: yes**, via the desktop app — third-party cab IRs work.
- Effects cover dynamics, EQ, drive, modulation, delay, reverb, pitch, filter, wah, volume, looper.
- Verified names you can use directly: `Brit Plexi Brt`/`Brit Plexi Nrm`, `4x12 Greenback 25`, `4x12 Brit V30`,
  `Script Mod Phase`, `Gray Flanger`, `Transistor Tape`, `Bucket Brigade`, `Hot Springs`, `Dynamic Plate`, `Noise Gate`.
  Confirm anything else on the models page; never invent model names.

## Presets are recipes, not files

Format is proprietary, non-text: **`.hsp`** preset, **`.hss`** setlist, **`.hsf`** favorite.
No public generator exists.
Author **recipes** (Markdown) that the user dials in by hand; back up the exported binary under `backups/`.

## Effects-loop simulation (the signature move)

The modeled Amp block already includes the power amp, so simulate an amp's effects loop **by ordering**:
pre-amp effects (wah, comp, gate, drive, EQ) **before** the Amp; time-based effects (mod, delay,
reverb) **after** Amp+Cab.
No external loop hardware needed — the rig is all-internal.

## Powercab 212 Plus monitoring

- Modes: **Flat (FRFR)**, **Speaker Modeling** (12 onboard models), **IR**.
  128 user presets.
- **Cab-block rule:** Speaker/IR mode → **Helix Cab OFF**; Flat/FRFR → **Helix Cab ON** (never double-cab).
- **No L6 LINK yet** — it needs the unreleased **Expand D10** box, so select Powercab presets by hand.
