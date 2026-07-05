---
name: Corgan Modern Hiwatt
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Silvery Sometimes (Ghosts) (2018)
  - Cyr (2020)
genre: alt rock
amp: Who Watt 103
cab: 4x12 Who Watt 100
based_on: Reeves Custom Jimmy (rack module — a Jimmy Page-style Hiwatt DR-103 clone), voiced here as the
  real thing it clones
dsp_paths: 1
snapshots:
  - Power Clean
  - Jimmy Rhythm
  - Beano Grind
  - Fuzz Wall
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - billy-corgan
  - smashing-pumpkins
  - modern-era
---

# Corgan Modern Hiwatt

The mid-heavy rhythm lane of the modern-era set.
Corgan's documented rack includes a **Reeves Custom Jimmy**, a Jimmy Page-style Hiwatt clone (12AX7/EL34,
aggressively midrange-forward).
Rather than model the clone, this recipe uses the real thing it's cloning — the **Agoura `Who Watt 103`**
(Hiwatt DR-103, Normal/Bright/Jumped channels).
Songs listed are **representative** 2018+ rhythm material, not documented per-song rig notes.

> [!NOTE]
> `status: draft` — model names verified against the local allowlist; numeric values are starting-point
> estimates.
> No knob settings for the Custom Jimmy are published anywhere.

## Signal chain

Single path (1A).

Pre-amp boosts sit in front of the amp; time-based effects sit after Amp+Cab (`../docs/signal-chain-conventions.md`).
The noise gate lives in the **Input 1 block**, set **lighter** than the high-gain presets in this set —
Threshold ~-60 dB — since a Hiwatt's clean/crunch range doesn't need aggressive gating.

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Boost | `Deranged Master` | Drive 3.5, Bass 3.0, Treble 6.5, Level +2.0 dB; off by default | 1A | Beano Boost stand-in; keep Bass low for the Rangemaster voice |
| 2 | Fuzz | `Jumbo Fuzz` | Drive 65%, Bass 50%, Mid 55%, Treble 55%, Output 55% (set for unity); off by default | 1A | Evil Eye MkIII stand-in; Legacy by necessity — the platform's only Tone Bender; `Arbitrator Fuzz` (Fuzz Face, current) is the fallback if it doesn't sit right |
| 3 | Amp | `Who Watt 103` | **Channel** Jumped, Normal Drive 6.5, Bright Drive 6.0, Bass 4.5, Mid 6.5, Treble 6.5, Presence 6.0, Master 8.0, Level -10.0 dB (range -40 to +10; starting trim — Master 8.0 runs hot; see `../docs/signal-chain-conventions.md` → Output-level normalization), Sag Stock, Ripple Stock, Z PrePost 3.0 (default), Hype at factory default | 1A | the Custom Jimmy runs hotter than a stock DR-103 — Hiwatts grind loud and late, hence Jumped + high Master |
| 4 | Cab | `4x12 Who Watt 100` | Mic `57 Dynamic`, Position Cap Edge, Angle 0°, Distance ~2.5 in, Low Cut 80 Hz, High Cut 9.5 kHz, Level 0.0 dB, Cab 2 No Cab (Pan Center / Delay 0.0 ms — unused) | 1A | Hiwatt AP Fane — the Fanes are load-bearing for Hiwatt punch; see alternative below |
| 5 | Phaser | `Script Mod Phase` | Rate ~2.5 (0–10), Mix 100%, Level 0.0 dB; off by default | 1A | MXR Phase 90 stand-in; confirmed set — Rate/Mix/Level only, no Headroom |
| 6 | Delay | `Transistor Tape` | Time 300 ms, Feedback 15%, Wow/Flutter 3.0, Mix 10%, Level 0.0 dB, Headroom +3.0 dB, Trails Off | 1A | post-amp = "in the loop"; fixed ms so repeats don't depend on preset/global BPM — flip to note values + tap for tempo-synced songs |
| 7 | Reverb | `Dynamic Plate` | Decay 1.8 sec, Predelay 15 ms, Damping 8.0 kHz, Motion Rate 0.0, Motion Range 0.0, Mix 10%, Low Freq 100 Hz, Low Gain 0.0 dB, Low Cut 100 Hz, High Cut 10.0 kHz, Level 0.0 dB, Trails Off | 1A | unconfirmed estimate — reverb isn't documented in his rig |

**Cab alternative:** `4x12 1960 T75` (the same Celestion 75-loaded cab used in `billy-corgan-modern-vh4.md`)
for rig-wide cab consistency, if you'd rather all four modern-era presets share one cabinet voicing
instead of matching each amp to its period-correct partner.

### A note on units (so they match the Helix UI)

- Amp **EQ knobs** are **0.0–10.0**; amp **Level** is **dB**; **Sag/Ripple** default to **Stock**.
- `Who Watt 103` is **confirmed** (`../docs/model-parameters.md`): Channel Normal/Bright/Jumped
  (snapshot-controllable), **Normal Drive + Bright Drive** on Jumped, EQ/Master 0–10, **Level** dB
  (**-40.0 to +10.0** — a wider range than other Agoura amps), Sag/Ripple Stock ±10.0, Z PrePost 3.0
  default, Hype 0–10.
- The **Input-block gate**'s **Threshold** is **dB**, **Decay** is **ms (0–1000)**.
- Delay **Time** is **ms** (or note values); **Feedback**/**Mix** are **%**; **Headroom** is **dB**.
- Reverb **Decay** is **seconds**; **Predelay** is **ms**; **Mix** is **%**.
- Mod **Rate/Speed** read on a **0–10** scale unless noted otherwise.
- `Script Mod Phase` is **confirmed** (`../docs/model-parameters.md`): **Rate** (0–10), **Mix** (%),
  **Level** (dB) — no Headroom param.
- `Deranged Master` is **confirmed** (`../docs/model-parameters.md`): **Drive/Bass/Treble** 0–10,
  **Level** dB (-60.0 to +6.0).
- `Jumbo Fuzz` is **confirmed** (`../docs/model-parameters.md`): **Drive/Bass/Mid/Treble/Output**, all
  **0–100%** — percent knobs and an **Output** control, not the 0–10/dB pattern of current models.

## Snapshots

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.** Block on/off is
> snapshot-controlled automatically, but **parameter values are not**.
> Enable **Snapshot Control** on the amp's **Normal Drive and Bright Drive** (both differ per snapshot
> below) and on the delay/reverb
> **Mix**. Enable it by **press-and-turning** the parameter's knob, or tap the parameter → **Snapshot
> Ctrl** ON; a controlled value shows **white / in brackets** `[ ]`. Keep **Discard Edits OFF** and save the
> preset once when done.

| Snapshot | What changes |
|----------|--------------|
| Power Clean | Both **Normal/Bright Drive** snapshot-dropped to **4.0** — glassy, loud Hiwatt headroom instead of grind |
| Jimmy Rhythm | **Normal Drive 6.5 / Bright Drive 6.0** (base); all pedals OFF — the core rhythm voice |
| Beano Grind | `Deranged Master` ON — pushes the Jumped channel into a tighter, more aggressive grind |
| Fuzz Wall | `Jumbo Fuzz` ON; delay **Mix** up |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free — a Wah or `Pitch Wham` Position would auto-assign here |
| EXP 2 (onboard) | Volume (post-chain) for swells and cleanup between snapshots (a `Volume` block's Position auto-assigns to EXP 2) |
| Control A (EX2 #1 pedal) | Amp-Drive morph between Power Clean and Jimmy Rhythm, ridden by foot instead of by snapshot |
| Control B (EX2 #1 toe switch) | `Jumbo Fuzz` toggle |
| Control C (EX2 #2 pedal) | Free |
| Control D (EX2 #2 toe switch) | Free |
| FX Loop slot | Not used (all-internal rig) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

LED colors approximate each real pedal's enclosure — the closest swatch in the Helix palette, not a claim
of exact enclosure color.

| Assign to | Block | Label (real pedal) | Scribble / short | LED color (approximate) |
|-----------|-------|---------------------|-------------------|--------------------------|
| Stomp 1 | `Deranged Master` | Analog Man Beano Boost | BEANO | **Amber** |
| Stomp 2 | `Jumbo Fuzz` | Minotaur Sonic Terrors Evil Eye MkIII | EVIL EYE | **Red** |
| Stomp 3 | `Script Mod Phase` | MXR Phase 90 | PHASE 90 | **Amber** |
| Stomp 4 | `Transistor Tape` | Skreddy / Strymon El Capistan tape delay | TAPE ECHO | **Green** |

- `Dynamic Plate` stays always-on — no Stomp.

## Dial-in notes

- **Guitar / gain-staging:** Corgan's modern guitars are humbucker-output but bright/clear — the Fender BC
  signature Strat with DiMarzio BC humbuckers, or the Reverend Z-One with Railhammer "Humcutter" pickups.
  With true single-coils instead, add ~1.0 to amp **Drive** or lean harder on `Deranged Master`'s treble
  boost.
- Hiwatts grind loud and late compared to a Marshall — the Jumped channel plus a high Master (8.0) puts
  the breakup point close to gig volume, which is the character the Custom Jimmy clone is chasing. Don't
  compensate by cranking Drive past ~7; that starts sounding like a different amp.
- Mid stays high (6.5) — a Hiwatt's aggressive midrange is the whole point of choosing this over the
  Plexi-family amps elsewhere in this set.

## Powercab setup

- **Mode:** **Flat (FRFR)**.
- **Powercab preset to select:** Flat (FRFR).
- **Helix Cab block:** **ON** — required for FRFR; never double-cab.

## References / sources

- [Rig Rundown: Smashing Pumpkins / Billy Corgan — Premier Guitar](https://www.premierguitar.com/gear/rig-rundown-smashing-pumpkins-billy-corgan)
- [Rig Rundown: The Smashing Pumpkins — Mixdown Magazine](https://mixdownmag.com.au/features/rig-rundown-the-smashing-pumpkins/)
- [Reverend Billy Corgan Z-One — Premier Guitar](https://www.premierguitar.com/news/reverend-billy-corgan-z-one)
- [Railhammer Humcutter — Billy Corgan Signature Z-One Bridge](https://railhammer.com/products/humcutter/billy-corgan-signature-z-one-bridge/)
