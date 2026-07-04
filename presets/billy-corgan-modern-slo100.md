---
name: Corgan Modern SLO
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Representative modern-era lead work (no documented per-song SLO-100 use)
genre: alt rock
amp: Solid 100
cab: 4x12 1960 T75
based_on: Soldano SLO-100 (Agoura Normal/Overdrive channels) — a speculative "what if" lead voice, not a
  documented rack module
dsp_paths: 1
snapshots:
  - SLO Crunch
  - SLO Rhythm+
  - SLO Lead
  - Octavia Solo
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - billy-corgan
  - smashing-pumpkins
  - modern-era
  - speculative
---

# Corgan Modern SLO

The **speculative "what if" lead voice** of the modern-era set.

> [!NOTE]
> **Provenance callout — read this before dialing.**
> The Soldano SLO-100 is **not confirmed** in any documented modern-era Corgan rig.
> The 2022 Premier Guitar Rig Rundown's eight rack preamp modules (Diezel VH4, Reeves Custom Jimmy, '69
> Marshall Super Tremolo, '60s Selmer, "Soul" Marshall 2203, Marshall 1959RR Super Lead, VamPower w/ fuzz
> mod) **don't include an SLO-100** in any form.
> This preset surfaced from the tone-research conversation behind this recipe set, not from a rig
> rundown, and fits the rack's "hot-rodded Marshall lead lane" archetype by inference only.
> Treat it as the set's imagined lead voice, not a reproduction of anything Corgan is documented playing.

## Signal chain

Single path (1A).

Pre-amp boosts/fuzz sit in front of the amp; time-based effects sit after Amp+Cab to simulate
effects-loop placement entirely inside the unit (`../docs/signal-chain-conventions.md`).
The noise gate lives in the **Input 1 block** (Threshold ~-54 dB, Decay ~120 ms), not a chain block.

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Boost | `Deranged Master` | Drive 3.5, Bass 3.0, Treble 6.5, Level +2.0 dB; off by default | 1A | Beano Boost stand-in; keep Bass low for the Rangemaster voice |
| 2 | Octave fuzz | `Tycoctavia Fuzz` | Fuzz 7.0, Level 5.5 (both 0–10 — the model's only two knobs); off by default | 1A | Octavian stand-in — lead octave splat |
| 3 | Boost | `Kinky Boost` | Drive 4.0, Boost On, Bright Off; off by default | 1A | Bloody Finger lead-boost stand-in; no Level param — the push is all Drive; Bright On only with darker guitars |
| 4 | Amp | `Solid 100` | **Channel** Normal (crunch) or Overdrive (lead) — snapshot-switched; **Normal Mode** Crunch, **Normal Bright** Off; Normal Drive 4.5 / Overdrive Drive 6.0; Bass 5.5, Mid 5.0, Treble 6.0, Presence 6.0, Master 6.5, Level **-12.0 dB** (starting trim — 0.0 dB confirmed to clip the Powercab; see `../docs/signal-chain-conventions.md` → Output-level normalization); Sag Stock, Ripple Stock; Z PrePost 3.0 (default), Hype at factory default (note the value on the unit) | 1A | Agoura SLO-100; **Normal Mode Clean** is the SLO's famous clean — worth a snapshot variant |
| 5 | Cab | `4x12 1960 T75` | Mic `57 Dynamic`, Position Cap Edge, Angle 0°, Distance ~2.0 in, Low Cut 85 Hz, High Cut 10.0 kHz, Level 0.0 dB, Cab 2 No Cab (Pan Center / Delay 0.0 ms — unused) | 1A | same mic/settings as `billy-corgan-modern-vh4.md` for rig consistency; see cab alternative below; Angle 45° if the Overdrive channel reads fizzy |
| 6 | Phaser | `Script Mod Phase` | Rate ~2.5 (0–10), Mix 100%, Level 0.0 dB; off by default | 1A | MXR Phase 90 stand-in; confirmed set — Rate/Mix/Level only, no Headroom |
| 7 | Delay | `Transistor Tape` | Time 350 ms, Feedback 20%, Wow/Flutter 3.0, Mix 14%, Level 0.0 dB, Headroom +4.0 dB, Trails Off | 1A | post-amp = "in the loop"; fixed ms so repeats don't depend on preset/global BPM — flip to 1/4 + tap for tempo-synced songs |
| 8 | Reverb | `Dynamic Plate` | Decay 2.2 sec, Predelay 15 ms, Damping 8.0 kHz, Motion Rate 0.0, Motion Range 0.0, Mix 12%, Low Freq 100 Hz, Low Gain 0.0 dB, Low Cut 100 Hz, High Cut 10.0 kHz, Level 0.0 dB, Trails Off | 1A | unconfirmed estimate — reverb isn't documented in his rig |

**Cab alternative:** `4x12 SoloLead EM` (the matching Soldano cab, Eminence 12-5875) is the period-correct
partner for the SLO-100 if you'd rather voice this preset on its own terms instead of matching the rest of
the rack's Celestion-loaded 4x12s.

### A note on units (so they match the Helix UI)

- `Solid 100` is **confirmed** (`../docs/model-parameters.md`): Channel Normal/Overdrive, **Normal Mode**
  Clean/Crunch, **Normal Bright** Off/On, EQ/Drive/Master 0–10, **Level** dB (-60.0 to +6.0), Sag/Ripple
  **Stock ±10.0**, Z PrePost and Hype 0–10. Channel and Normal Mode are snapshot-controllable.
- The **Input-block gate**'s **Threshold** is **dB**, **Decay** is **ms (0–1000)**.
- Delay **Time** is **ms** (or note values); **Feedback**/**Mix** are **%**; **Headroom** is **dB**.
- Reverb **Decay** is **seconds**; **Predelay** is **ms**; **Mix** is **%**.
- Mod **Rate/Speed** read on a **0–10** scale unless noted otherwise.
- `Script Mod Phase` is **confirmed** (`../docs/model-parameters.md`): **Rate** (0–10), **Mix** (%),
  **Level** (dB) — no Headroom param.
- `Deranged Master` is **confirmed** (`../docs/model-parameters.md`): **Drive/Bass/Treble** 0–10,
  **Level** dB (-60.0 to +6.0).
- `Tycoctavia Fuzz` is **confirmed** (`../docs/model-parameters.md`): **Fuzz** and **Level** only, both
  **0.0–10.0** — no Tone/Filter.
- `Kinky Boost` is **confirmed** (`../docs/model-parameters.md`): **Drive** 0.0–10.0 plus **Boost** and
  **Bright** Off/On toggles — no Level param; the output push comes from Drive.

## Snapshots

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.** Block on/off is
> snapshot-controlled automatically, but **parameter values are not**.
> Enable **Snapshot Control** on the amp **Channel** and **Drive**, and on the delay/reverb **Mix** — all
> three differ per snapshot below. Enable it by **press-and-turning** the parameter's knob, or tap the
> parameter → **Snapshot Ctrl** ON; a controlled value shows **white / in brackets** `[ ]`. Keep **Discard
> Edits OFF** and save the preset once when done.

| Snapshot | What changes |
|----------|--------------|
| SLO Crunch | **Channel** Normal; all pedals OFF — SLO-100 clean/crunch edge |
| SLO Rhythm+ | **Channel** Normal; `Deranged Master` ON — pushed rhythm |
| SLO Lead | **Channel** Overdrive; `Kinky Boost` ON; delay/reverb **Mix** up — the lead lane |
| Octavia Solo | **Channel** Overdrive; `Tycoctavia Fuzz` ON; `Script Mod Phase` ON — octave-splat solo color |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free — a Wah or `Pitch Wham` Position would auto-assign here |
| EXP 2 (onboard) | Volume (post-chain) for swells and cleanup between snapshots (a `Volume` block's Position auto-assigns to EXP 2) |
| Control A (EX2 #1 pedal) | `Kinky Boost` **Drive** morph into the SLO Lead snapshot (it has no Level param), preferred over a hard on/off |
| Control B (EX2 #1 toe switch) | `Tycoctavia Fuzz` toggle |
| Control C (EX2 #2 pedal) | Free |
| Control D (EX2 #2 toe switch) | `Deranged Master` toggle |
| FX Loop slot | Not used (all-internal rig) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

LED colors approximate each real pedal's enclosure — the closest swatch in the Helix palette, not a claim
of exact enclosure color.

| Assign to | Block | Label (real pedal) | Scribble / short | LED color (approximate) |
|-----------|-------|---------------------|-------------------|--------------------------|
| Stomp 1 | `Deranged Master` | Analog Man Beano Boost | BEANO | **Amber** |
| Stomp 2 | `Tycoctavia Fuzz` | Chicago Iron Octavian | OCTAVIAN | **Turquoise** |
| Stomp 3 | `Kinky Boost` | Guitar Tone Company Bloody Finger | BLDY FNGR | **Red** |
| Stomp 4 | `Script Mod Phase` | MXR Phase 90 | PHASE 90 | **Amber** |

- `Dynamic Plate` stays always-on — no Stomp.

## Dial-in notes

- **Guitar / gain-staging:** Corgan's modern guitars are humbucker-output but bright/clear — the Fender BC
  signature Strat with DiMarzio BC humbuckers, or the Reverend Z-One with Railhammer "Humcutter" pickups.
  With true single-coils instead, add ~1.0 to amp **Drive** or lean harder on `Deranged Master`'s treble
  boost.
- Because the SLO-100 isn't documented in his modern rig, dial this one **by ear against the SLO-Lead
  archetype** (tight low end, aggressive upper-mid presence, singing sustain on Overdrive) rather than
  trying to match a specific recording — there isn't one to match.
- `Tycoctavia Fuzz` before the amp is deliberately extreme — it's a "break glass in case of solo" splat
  color, not a rhythm tone; keep it off outside the Octavia Solo snapshot.

## Powercab setup

- **Mode:** **Flat (FRFR)**.
- **Powercab preset to select:** Flat (FRFR).
- **Helix Cab block:** **ON** — required for FRFR; never double-cab.

## References / sources

- [Rig Rundown: Smashing Pumpkins / Billy Corgan — Premier Guitar](https://www.premierguitar.com/gear/rig-rundown-smashing-pumpkins-billy-corgan)
- [Rig Rundown: The Smashing Pumpkins — Mixdown Magazine](https://mixdownmag.com.au/features/rig-rundown-the-smashing-pumpkins/)
- [Reverend Billy Corgan Z-One — Premier Guitar](https://www.premierguitar.com/news/reverend-billy-corgan-z-one)
- [Railhammer Humcutter — Billy Corgan Signature Z-One Bridge](https://railhammer.com/products/humcutter/billy-corgan-signature-z-one-bridge/)
