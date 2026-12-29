# Signal-chain conventions

The rules every recipe in this repo follows.
The `preset-authoring` skill enforces them.
For hardware facts (path/block/snapshot counts, model catalog) see [`platform-reference.md`](platform-reference.md);
for monitoring see [`powercab-212-plus.md`](powercab-212-plus.md).

## Canonical block order

Default front-of-amp-to-output order:

```text
Wah → Compressor → Noise Gate → Drive / Distortion / Fuzz / Boost → EQ
  → Amp → Cab/IR → Volume (swells) → Modulation → Delay → Reverb → Output
```

This is a starting convention, not a law — deviate when a tone calls for it (e.g. fuzz before wah,
or modulation in front for a specific vintage sound), and say why in the recipe's notes.

### Volume pedal placement (two different jobs)

- **Post-Amp+Cab, before delay/reverb — the default.**
  There the Volume block is a master-volume ride: swells keep the amp's gain character at every pedal position,
  and delay/reverb trails bloom past the cut instead of dying with it.
  This is the "Volume (post-chain)" every recipe's Controllers table assigns to EXP 2 (the onboard pedal's
  auto-assignment).
- **Front of chain (before drives) — the exception.**
  There it behaves like the guitar's volume knob: rolling back *cleans up* the drives/amp, changing tone as it goes.
  Use it only when a recipe specifically wants that knob-riding behavior; on this rig,
  snapshots usually do the gain-cleanup job better,
  and a compressor placed after a front-position volume fights the swell by bringing the level back up.
- Volume at the **very end** (after reverb) mutes trails too — useful only as a hard kill;
  prefer the pre-delay position for anything musical.

### Delay Time: ms vs note values

Recipes default to a **fixed ms** delay Time.
Note values (1/4, dotted 1/8, …) resolve against the preset's stored tempo or the global BPM —
a value nobody dialed deliberately — so the same recipe can produce different delays on different days,
and a multi-song preset has no single correct BPM anyway.
Slapback especially must never tempo-sync.
Use note values only when a song-specific preset wants tempo-locked repeats,
and then set or tap the tempo deliberately (press the Time knob to toggle ms ↔ note values).

## Pre-amp vs "in the loop" (the key idea)

A real amp's effects loop sits **after the preamp** (where the gain/distortion is generated) and feeds the power amp,
so time-based effects there stay clean and defined instead of being smeared by distortion.

On Helix Stadium the modeled **Amp block already includes the power amp**,
so you reproduce that loop placement purely by **ordering blocks** — no external loop hardware required:

- **Before the Amp block** (the "preamp input" position): wah, compressor, noise gate, drives, boosts, pre-amp EQ.
  These hit the front of the amp like pedals into the input.
- **After the Amp + Cab blocks** (the "effects-loop" position): volume (swells), modulation, delay, reverb.
  These sit post-distortion, so repeats and washes stay articulate — exactly what an amp's FX loop achieves.
  (Volume placement details above.)

This is what "send/return loops simulated in the pedal" means here: it is achieved **entirely internally** by placement,
and is the default for every preset.

## Send / Return and FX Loop blocks

This rig is **all-internal** — no external pedals today.
Treat `FX Loop` / `Send` / `Return` blocks as **optional placeholders**, not part of the standard chain.

**The one anticipated exception** is a possible future **ISP Decimator II** (a 2-stage noise gate / the "G String" style
setup).
A 2-stage gate works in two positions at once:

- **Stage 1** at the very front of the chain, keyed off the dry guitar signal, gates the input.
- **Stage 2** in the effects loop (post-preamp / after the Amp),
  gating the amplified/effected signal so decay tails cut cleanly.

When that hardware is in play, a recipe reserves an `FX Loop` block (with its Send pre-drive and Return post-amp) for
it.
Until then, achieve the same two-position gating with Helix's **built-in Noise Gate blocks** placed in those two spots.

## Expression pedals & external controllers

The XL's **onboard pedal** drives **EXP 1 / EXP 2**, with its toe switch toggling between them.
Two **Line 6 EX2** pedals connect to **Control A/B** and **Control C/D** via TRS:
each EX2's pedal is an expression source on **Control A** / **Control C**,
and each EX2 toe switch is an extra footswitch on **Control B** / **Control D** (Global Settings > Switches/Pedals:
Tip = **EXP In**, Ring = **Footswitch In**).
Assign per preset and document the assignment:

- **EXP 1 (onboard)** — Wah / Pitch Wham: those models' Position **auto-assigns** to EXP 1,
  with bypass on the onboard toe switch.
- **EXP 2 (onboard)** — Volume: a Volume block's Position **auto-assigns** to EXP 2.
- **Control A (EX2 #1 pedal)** — the preset's primary **morph** (e.g. a lead lift:
  amp Level + delay Mix swept together).
- **Control B (EX2 #1 toe switch)** — an extra stomp toggle that stays available in any footswitch mode (handy when all
  onboard switches show snapshots).
- **Control C (EX2 #2 pedal)** — a secondary sweep (trem Speed, phaser Rate, an amp-Drive morph).
- **Control D (EX2 #2 toe switch)** — a second extra stomp toggle.

Prefer assigning expression pedals to musically useful, real-time-swept parameters;
static tone shaping belongs in snapshots, not on a pedal.

## Snapshots before new presets

A single preset holds multiple **snapshots** —
full state variations (block bypass + assigned parameter values + routing).
Use them for clean / rhythm / lead / ambient variations of one sound before creating a separate preset.
Reserve new presets for genuinely different rigs (different amp, radically different chain).

## Clean → distortion within one preset

**Snapshots are the switch.**
One preset holds clean / rhythm / lead as snapshots recalled by a footswitch;
you don't need separate presets to move from clean to dirty.
The question is *how the distortion is generated*.
Three architectures — pick per artist:

### A. One amp + drive/fuzz blocks (pedal platform) — default

One Amp block set near its sweet spot; snapshots toggle overdrive/distortion/fuzz blocks in front and/or nudge the amp's
Drive.
Clean = drives off (and/or guitar volume rolled back); dirty = fuzz/OD on.

- Most dynamic and touch/volume-responsive; lightest on DSP.
- Authentic for players whose "channels" were really pedals plus the guitar-volume knob.
- **This is the Billy Corgan method:** a Big Muff-style fuzz into a relatively clean,
  loud amp *is* the Siamese Dream wall of sound.
  Bypass the fuzz (snapshot) or roll the guitar volume back and you're clean.
- **It's the EVH method too:** one cranked Plexi, cleaned up with the guitar volume;
  a snapshot can drop the amp Drive slightly for a tighter rhythm.

### B. Two amps (clean + dirty), switched by snapshot

Two Amp blocks, each with its own Cab/IR, with only one active per snapshot —
the clean snapshot bypasses the dirty amp and vice versa.
Run them in series (one always bypassed) or on the two parallel paths.

- Use when the clean and dirty voicings are genuinely **different amps** —
  e.g. a sparkly Fender-style clean the high-gain amp can't produce,
  plus a separate Marshall/Soldano for the heavy parts.
- Costs more DSP (two amps + two cabs); spread them across Path 1 / Path 2.
  Level-match so the switch is seamless.
- A good fit for the broad Mellon Collie palette (pristine cleans **and** brutal distortion across a set).

### Clarifying "amps in the loop"

You do **not** place amp blocks inside an FX loop.
Channel switching is done by **switching between Amp blocks** (option B) or **toggling drive blocks in front of one
amp** (option A), driven by snapshots — not by loop routing.
The effects-loop idea here is only about *where time-based effects sit* (post-Amp), per the section above.

### Practical tips

- Level-match snapshots (Channel Volume, or a Gain/Volume block per snapshot) so clean isn't quieter than dirty —
  a common live problem.
- Assign **Volume → EXP 2** (the onboard pedal's auto-assignment) for swells and fine clean-up between the snapshot
  steps.
- A light compressor flatters cleans; a tight noise gate tames high-gain — both can be snapshot-controlled.
- The Powercab speaker model is shared across all snapshots in a preset (it's set on the cab, not in the preset),
  so pick one speaker model that flatters both the clean and the dirty snapshots.

## Output-level normalization (Powercab headroom)

The Powercab's **Signal LEDs are the meter**: green = healthy, amber = the speaker-emulation sweet spot,
**red = clipping** — and per the Pilot's Guide the fix for red is turning down **the source** (the Helix preset),
not the Powercab VOLUME knob (see [`powercab-212-plus.md`](powercab-212-plus.md)).

- **Normalize with the amp block's Level** — it's a tone-neutral output trim.
  Never level-match with **Master** (power-amp saturation is tone) or with the Powercab knob (global).
- **Procedure:** set the Powercab to gig volume; dial the reference — the VH4 preset's "Grace Rhythm" snapshot —
  so peaks stay green/amber; then A/B every other amp lane and every preset's core rhythm snapshot against it,
  trimming each amp's Level until perceived loudness matches.
- **Leave boost headroom:** lead/boost snapshots ride +2–5 dB above rhythm,
  so the rhythm level must sit far enough below red that a boost doesn't clip.
- **Starting trims** (adjust by ear from here): hot-Master Agoura amps need big cuts —
  `Solid 100` (Master 6.5) ≈ **-12.0 dB**, `Who Watt 103` (Master 8.0) ≈ **-10.0 dB**;
  moderate-Master Agoura amps ≈ **-4.0 dB**;
  HX-era amps trim on their 0–10 Level knob by ear (`Das Benzin Mega` ≈ **4.5**).
- Observed data point (2026-07): `Solid 100` at Master 6.5 / Level 0.0 dB **clips the Powercab 212 Plus** —
  hence the -12 dB starting trim.

## Output / monitoring (Powercab 212 Plus)

Every recipe declares how it is monitored, because it changes the Helix Cab block:

- **Powercab in FRFR / flat mode** → the Powercab is transparent,
  so the **Helix Cab/IR block stays ON** (Helix supplies the full amp+cab voicing).
- **Powercab in speaker-model / IR mode** → the Powercab supplies the cabinet voicing,
  so the **Helix Cab/IR block is turned OFF**.
  Never stack a Helix cab on top of a Powercab speaker model ("double-cab" — it smears and comb-filters the tone).

There is **no L6 LINK** between Helix Stadium and the Powercab yet —
it needs the **unreleased Expand D10** box (Helix → Cat6 → D10 → AES/EBU → Powercab).
So the Powercab speaker model is **selected by hand on the cab** and is **not** stored in the Helix preset.
Each recipe must name the exact speaker model to select,
and you switch it manually when moving to a preset that needs a different one.
See [`powercab-212-plus.md`](powercab-212-plus.md) for details and the future upgrade path.
