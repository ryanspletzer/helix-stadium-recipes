---
name: Corgan Modern VH4
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Solara (2018)
  - Wyttch (Cyr, 2020)
  - Beguiled (ATUM, 2023)
genre: alt rock
amp: Das Benzin Mega
cab: 4x12 1960 T75
based_on: Diezel VH4 (Mega channel) rack module — his documented modern-rig high-gain workhorse, doubling
  as the closest Stadium stand-in for the Carstens Grace signature head
dsp_paths: 1
snapshots:
  - Grace Rhythm
  - Beano Cut
  - Fuzz Wall
  - Phase Lead
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - billy-corgan
  - smashing-pumpkins
  - modern-era
  - high-gain
---

# Corgan Modern VH4

The high-gain core of the modern-era set.
Corgan's 2022 rack rundown documents a **Diezel VH4** module (Mega channel), used live since *Machina*,
where it was blended in an isolated cabinet.
It's also the closest Stadium stand-in for his current core high-gain amp, the **Carstens Grace** (a
100W EL34 signature head with unusual note clarity for its gain level, launched to pedal form as the
2026 **Laney Supergrace**) — no VH4-vs-Grace A/B exists, so treat the Mega channel here as covering both.
Songs listed are **representative modern-era heavies**, not documented per-song rig notes.

> [!NOTE]
> `status: draft` — the amp/cab/pedal model names are verified against the local allowlist, but every
> numeric value below is a starting-point estimate.
> No knob settings for the rack VH4 or the Carstens Grace are published anywhere; dial to taste on the
> unit and update this file with what you land on.

## Signal chain

Single path (1A).

Pre-amp boosts sit in front of the amp; time-based effects sit after Amp+Cab to simulate effects-loop
placement entirely inside the unit (`../docs/signal-chain-conventions.md`).
The noise gate lives in the **Input 1 block** (Threshold ~-54 dB, Decay ~120 ms) rather than a chain
block, so it doesn't spend a slot — same approach as `billy-corgan-mellon-collie.md`.

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Boost | `Deranged Master` | Drive 3.5, Bass 3.0, Treble 6.5, Level +2.0 dB; off by default | 1A | Beano Boost stand-in — upper-mid cut for riffs; keep Bass low for the Rangemaster voice |
| 2 | Fuzz | `Jumbo Fuzz` | Drive 65%, Bass 50%, Mid 55%, Treble 55%, Output 55% (set for unity); off by default | 1A | Evil Eye MkIII stand-in; Legacy by necessity — the platform's only Tone Bender; `Arbitrator Fuzz` (Fuzz Face, current) is the fallback if it doesn't sit right |
| 3 | Amp | `Das Benzin Mega` | Drive 5.5, Bass 5.0, Mid 6.5, Treble 6.0, Presence 6.5, Master 7.0, Level ~4.5 (0–10 knob, not dB — ear-match against the other presets per `../docs/signal-chain-conventions.md` → Output-level normalization), Deep 5.0, Sag 5.0, Ripple 5.0, Bias 5.0, Bias X 5.0 | 1A | mid-forward, not scooped — modern Corgan is mid-present, not *Siamese*-scooped; Deep toward 7 for more low-end heft, Sag down for tighter chugs |
| 4 | Cab | `4x12 1960 T75` | Mic `57 Dynamic`, Position Cap Edge, Angle 0°, Distance ~2.0 in, Low Cut 85 Hz, High Cut 10.0 kHz, Level 0.0 dB, Cab 2 No Cab (Pan Center / Delay 0.0 ms — unused) | 1A | his actual live cab — Marshall 1960A, Celestion G12T-75; Helix Cab ON (FRFR); flip Angle to 45° before lowering High Cut if the high gain reads fizzy |
| 5 | Phaser | `Script Mod Phase` | Rate ~2.5 (0–10), Mix 100%, Level 0.0 dB; off by default | 1A | MXR Phase 90 stand-in; confirmed set — Rate/Mix/Level only, no Headroom |
| 6 | Delay | `Transistor Tape` | Time 350 ms, Feedback 18%, Wow/Flutter 3.0, Mix 12%, Level 0.0 dB, Headroom +4.0 dB, Trails Off | 1A | post-amp = "in the loop"; fixed ms so repeats don't depend on preset/global BPM — flip to 1/4 + tap for tempo-synced songs |
| 7 | Reverb | `Dynamic Plate` | Decay 1.8 sec, Predelay 15 ms, Damping 8.0 kHz, Motion Rate 0.0, Motion Range 0.0, Mix 10%, Low Freq 100 Hz, Low Gain 0.0 dB, Low Cut 100 Hz, High Cut 10.0 kHz, Level 0.0 dB, Trails Off | 1A | reverb is **not documented** in his rig — treat as an unconfirmed estimate, not a real signal-path fact |

### A note on units (so they match the Helix UI)

- `Das Benzin Mega` (HX-era, **confirmed** — `../docs/model-parameters.md`): **Drive/Bass/Mid/Treble/
  Presence/Master** plus **Level, Deep, Sag, Ripple, Bias, Bias X** are all **0.0–10.0** knobs — unlike
  the Agoura amps, **Level is not dB** and Sag/Ripple are knobs, not Stock selectors. The 5.0 values above
  are neutral starting points — confirm the model's actual defaults on the unit.
- The **Input-block gate**'s **Threshold** is **dB** and **Decay** is **ms (0–1000)** — a different scale
  from the reverb's Decay.
- Delay **Time** is **ms** (or note values via the tap-tempo icon); **Feedback** and **Mix** are **%**;
  **Headroom** is **dB**.
- Reverb **Decay** is **seconds**; **Predelay** is **ms**; **Mix** is **%**.
- Mod **Rate/Speed** knobs read on a **0–10** scale unless the model's manual entry says otherwise.
- `Script Mod Phase` is **confirmed** (`../docs/model-parameters.md`): **Rate** (0–10), **Mix** (%),
  **Level** (dB, -60.0 to +6.0) — no Headroom param.
- `Deranged Master` is **confirmed** (`../docs/model-parameters.md`): **Drive/Bass/Treble** 0–10,
  **Level** dB (-60.0 to +6.0).
- `Jumbo Fuzz` is **confirmed** (`../docs/model-parameters.md`): **Drive/Bass/Mid/Treble/Output**, all
  **0–100%** — percent knobs and an **Output** control, not the 0–10/dB pattern of current models.

## Snapshots

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.** Block on/off is
> snapshot-controlled automatically, but **parameter values are not** — a value edited in one snapshot
> changes in all of them by default. Before dialing, enable **Snapshot Control** on the amp **Level** and
> the delay/reverb **Mix** (both differ per snapshot below). Enable it by **press-and-turning** the
> parameter's knob, or tap the parameter → **Snapshot Ctrl** ON; a controlled value shows **white / in
> brackets** `[ ]`. Keep **Discard Edits OFF** and **save the preset once** when done.

| Snapshot | What changes |
|----------|--------------|
| Grace Rhythm | Amp only — `Deranged Master`, `Jumbo Fuzz`, `Script Mod Phase` all OFF; delay/reverb Mix at base |
| Beano Cut | `Deranged Master` ON — upper-mid bite for riffs that must cut through a dense mix |
| Fuzz Wall | `Jumbo Fuzz` ON; delay **Mix** up to ~18% for a wash under the fuzz |
| Phase Lead | `Script Mod Phase` ON; amp **Level** up ~+1.0 on its 0–10 knob (snapshot value) and delay/reverb **Mix** up — a lead-lift snapshot with no separate boost block spent |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free — a Wah or `Pitch Wham` Position would auto-assign here |
| EXP 2 (onboard) | Volume (post-chain) for swells and cleanup between snapshots (a `Volume` block's Position auto-assigns to EXP 2) |
| Control A (EX2 #1 pedal) | Continuous amp-Level or delay-Mix morph into the Phase Lead snapshot, ridden by foot instead of by snapshot |
| Control B (EX2 #1 toe switch) | `Jumbo Fuzz` toggle |
| Control C (EX2 #2 pedal) | `Script Mod Phase` Rate sweep |
| Control D (EX2 #2 toe switch) | `Deranged Master` toggle |
| FX Loop slot | Not used (all-internal rig) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

LED colors approximate each real pedal's enclosure — they are not exact enclosure-color matches, just the
closest swatch in the Helix palette (White, Red, Dark Red, Amber, Yellow, Green, Turquoise, Blue, Dark
Blue, Purple, Pink, Off).

| Assign to | Block | Label (real pedal) | Scribble / short | LED color (approximate) |
|-----------|-------|---------------------|-------------------|--------------------------|
| Stomp 1 | `Deranged Master` | Analog Man Beano Boost | BEANO | **Amber** |
| Stomp 2 | `Jumbo Fuzz` | Minotaur Sonic Terrors Evil Eye MkIII | EVIL EYE | **Red** |
| Stomp 3 | `Script Mod Phase` | MXR Phase 90 | PHASE 90 | **Amber/Orange** |
| Stomp 4 | `Transistor Tape` | Skreddy / Strymon El Capistan tape delay | TAPE ECHO | **Green** |

- `Dynamic Plate` stays always-on — no Stomp.

## Dial-in notes

- **Guitar / gain-staging:** Corgan's modern guitars are humbucker-output but bright/clear — the Fender BC
  signature Strat with DiMarzio BC humbuckers, or the Reverend Z-One with Railhammer "Humcutter" pickups.
  With true single-coils instead, add ~1.0 to amp **Drive** or lean harder on `Deranged Master`'s treble
  boost to get back into this amp's intended voicing.
- For the VH4's **Lead** channel voice (rather than Mega), swap the amp block to `Das Benzin Lead` — a
  separate model in the catalog. This preset doesn't add a second amp block for it; swap it in when you
  want that channel's voicing instead of stacking a lead lane on top.
- Mega channel is dense and high-gain with unusual note clarity for the gain on tap — keep Mid above 6.0 so
  it reads mid-forward rather than scooped; this is deliberately **not** the *Siamese Dream* Muff-wall
  sound.
- The gate is set lighter than a full-mute noise gate — enough to tighten the high-gain front end without
  choking sustain on long lead notes.

## Powercab setup

- **Mode:** **Flat (FRFR)**.
- **Powercab preset to select:** Flat (FRFR).
- **Helix Cab block:** **ON** — required for FRFR; never double-cab.

## References / sources

- [Rig Rundown: Smashing Pumpkins / Billy Corgan — Premier Guitar](https://www.premierguitar.com/gear/rig-rundown-smashing-pumpkins-billy-corgan)
- [Rig Rundown: The Smashing Pumpkins — Mixdown Magazine](https://mixdownmag.com.au/features/rig-rundown-the-smashing-pumpkins/)
- [Smashing Pumpkins' Billy Corgan Teams Up with Carstens Amplification — Guitar World](https://www.guitarworld.com/news/smashing-pumpkins-billy-corgan-teams-up-with-carstens-amplification-for-game-changer-signature-amp)
- [Brian Carstens on the Billy Corgan Signature Amp — Guitar World](https://www.guitarworld.com/gear/amps/brian-carstens-billy-corgan-interview)
- [Laney's Billy Corgan Supergrace Pedal — Guitar.com](https://guitar.com/news/gear-news/laney-billy-corgan-supergrace-pedal/)
- [Laney Billy Corgan Supergrace — Guitar World](https://www.guitarworld.com/gear/amps/laney-billy-corgan-supergrace)
- [The Story of Billy Corgan's Laney Supergrace LoudPedal — Laney](https://www.laney.co.uk/blog/the-story-of-billy-corgans-laney-supergrace-loudpedal/)
- [Reverend Billy Corgan Z-One — Premier Guitar](https://www.premierguitar.com/news/reverend-billy-corgan-z-one)
- [Railhammer Humcutter — Billy Corgan Signature Z-One Bridge](https://railhammer.com/products/humcutter/billy-corgan-signature-z-one-bridge/)
