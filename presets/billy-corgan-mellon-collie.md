---
name: Corgan Mellon Collie
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Bullet with Butterfly Wings
  - Jellybelly
  - Zero
  - Tonight, Tonight
  - "1979"
  - "Mellon Collie and the Infinite Sadness (1995)"
genre: alt rock
amp: Brit 2203MV (dirty, JMP-1/Mesa-style) + Essex TB30CC (clean, AC30 Top Boost)
cab: 4x12 1960 T75 (dirty) + 2x12 Silver Bell (clean) — FRFR, both Helix cabs ON
based_on: Marshall JMP-1 (OD1) → Alesis 3630 comp → Mesa Strategy 500 ½-power ("Jellybelly"/"Bullet" rhythm); KT88 JCM800 2203 (leads); 1964 Vox AC30 Top Boost / Fender Twin (cleans); Fender Blender (Bullet bridge); DigiTech Whammy; Op-Amp Big Muff + MXR Distortion+ (lead overdubs)
dsp_paths: 2
snapshots:
  - Bullet Heavy
  - Tonight Clean
  - Zero Lead
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - example
  - billy-corgan
  - smashing-pumpkins
  - dual-amp
---

# Corgan Mellon Collie

The widest-ranging Corgan era — pristine cleans ("Tonight, Tonight", "1979") **and** brutal distortion
("Jellybelly", "Bullet", "Zero") that one amp can't cover. This is the repo's **dual-amp example**: a dirty
Marshall path and a clean Vox path in parallel, switched by snapshot.

**The heavy tone is preamp/power-amp distortion, not fuzz.** Corgan's documented rhythm core (April 1996
interview) was the **Marshall JMP-1 rack preamp (OD1) → Alesis 3630 compressor → Mesa/Boogie Strategy 500 run
at half power → Marshall 4x12** — he named *"Jellybelly is a good example of the Marshall rack and Alesis
compressor sound, the basic fat rhythm sound."* The Big Muff that defined *Siamese Dream* was **not** the MCIS
rhythm engine; it carried forward only as a **lead/overdub** color into the JCM800. So the dirty path here is
amp gain + a power-squashing compressor, with the Muff/Distortion+ available as an optional lead stack.

> [!NOTE]
> `status: draft` — verified model names, starting-point values. No JMP-1 preamp or Mesa power amp is modeled,
> so a **cranked, mid-scooped `Brit 2203MV`** with a **`Deluxe Comp` in front (the Alesis 3630 stand-in)**
> reproduces that squashed "rack into a cabinet" character. `Tycoctavia Fuzz` covers the **Fender Blender**
> octave splat on "Bullet" (Corgan, 1995). Because two amps + two cabs run in parallel, this preset **must** be
> FRFR — both Helix cabs stay ON. Param labels not yet confirmed on the unit are flagged "confirm on unit."

## Routing

Two parallel amp paths summed to a **mono** output (Corgan disliked stereo guitar), switched per snapshot.
Spread them across both DSPs:

- **Path 1 (dirty):** `Pitch Wham` → `Deluxe Comp` (3630) → `Tycoctavia Fuzz` (opt) → `Brit 2203MV`
  (cranked, scooped) → `4x12 1960 T75`
- **Path 2 (clean):** `Essex TB30CC` (AC30 Top Boost) → `2x12 Silver Bell`
- **Shared post (after Merge → Mixer):** clean digital delay → `Dynamic Plate` → Output

Set Path 2's input to the guitar in parallel with Path 1 so both amps see the dry signal; snapshots mute the
path you're not using at the Mixer. The noise gate lives in the **Input 1 block** (Inst 1 Gate ON, Threshold
~-54 dB, Decay ~120 ms — Decay is **ms, 0–1000**), tightening the high-gain path without spending a chain
slot. (Corgan ran a Boss NS-2 live for exactly this.)

## Signal chain

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Pitch | `Pitch Wham` | Position → EXP 1 (auto-assign; heel = unity), Mix 100%; off by default | 1A | DigiTech Whammy — "Zero" octave-up, "Bodies" breakdown; bypass lands on the onboard toe switch |
| 2 | Compressor | `Deluxe Comp` | moderate ratio/sustain, makeup to unity (confirm labels on unit) | 1A | **Alesis 3630 stand-in — always on**; squashes the path to "drive" the amp like the rack |
| 3 | Octave Fuzz | `Tycoctavia Fuzz` | Fuzz 7.5, Level 5.5 (both 0–10, confirmed — the model's only two knobs); off by default | 1A | Fender Blender splat for the "Bullet" ~2:30 key change |
| 4 | Amp (dirty) | `Brit 2203MV` | Drive 7.5, Bass 6.5, Mid 3.5, Treble 6.5, Presence 5.5, Master 8.0, Level to unity; Sag/Ripple Stock | 1A | JMP-1/Mesa "rack" character — scooped, square-ish, KT88 grip |
| 5 | Cab (dirty) | `4x12 1960 T75` | Mic 57 Dynamic, Position Cap Edge, Distance ~2.0 in, Low Cut 85 Hz, High Cut 10.0 kHz | 1A | the "Mars" 4x12, Celestion 75s; Helix cab ON (FRFR) |
| 6 | Amp (clean) | `Essex TB30CC` | Drive ~3.5, Bass 5.0, Treble 6.0, Cut 4.0, Master 7.0 (confirm labels on unit) | 2A | 1964 Vox AC30 **Top Boost** — "Tonight, Tonight" / "By Starlight" |
| 7 | Cab (clean) | `2x12 Silver Bell` | Mic 121 Ribbon, Distance ~3.0 in, Low Cut 90 Hz, High Cut 9.0 kHz | 2A | AC30 Top Boost Silver Bell cab — period-correct Vox clean |
| 8 | Delay | `Transistor Tape` | Time 400 ms, Feedback 18%, Wow/Flutter 3.0, Mix 14%, Level 0.0 dB, Headroom +4.0 dB, Trails Off | Mix | shared, post-merge; lush on the ballad snapshot; fixed ms — era preset spans songs, so repeats must not depend on preset/global BPM |
| 9 | Reverb | `Dynamic Plate` | Decay 2.4 sec, Predelay 15 ms, Damping 9.0 kHz, Motion Rate 0.0, Motion Range 0.0, Mix 14%, Low Freq 100 Hz, Low Gain 0.0 dB, Low Cut 100 Hz, High Cut 10.0 kHz, Level 0.0 dB, Trails Off | Mix | shared; bigger for "Tonight, Tonight" / "1979" |

### A note on units (so they match the Helix UI)

- **Gate Decay** is **ms (0–1000)**; **Reverb Decay** is **seconds**; **Delay Time** is **ms** (press the knob
  to toggle note values) — three different scales, so don't carry one over to another.
- **Mix / Feedback** are **%**; **Headroom** is **dB** (positive cleans up the grit a delay picks up after a
  high-gain amp; set +4.0 since this delay sits post-merge after the dirty amp).
- `Brit 2203MV` EQ knobs are **0.0–10.0**; **Level** is **dB**; **Sag/Ripple** are selectors defaulting to
  **Stock**. `Essex TB30CC` (Top Boost) labels (Drive/Bass/Treble/**Cut**/Master) and the comp/fuzz param sets
  aren't yet confirmed on the unit — dial by ear and record what you keep.
- `Pitch Wham` is swept by **EXP 1 (onboard)** — its Position parameter auto-assigns there: heel = unity
  pitch, toe = +1 octave (or set a dive); **Mix** 100%. The onboard toe switch toggles bypass.

## Snapshots

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.** Block on/off is
> snapshot-controlled automatically, but **parameter values are not** — by default a value edited in one
> snapshot changes in all of them. Before dialing, enable **Snapshot Control** on every value that differs per
> snapshot — here the **Mixer channel levels** (the heart of muting/balancing the two paths), the delay/reverb
> **Mix**, and any amp **Level**. Enable by **press-and-turning** the knob, or tap the parameter → **Snapshot
> Ctrl** ON; a controlled value shows **white / in brackets** `[ ]`. Keep **Discard Edits OFF** and **Save the
> preset once** when done.

| Snapshot | What changes |
|----------|--------------|
| Bullet Heavy | Path 1 (dirty) full at the Mixer, Path 2 muted; `Deluxe Comp` on; `Tycoctavia Fuzz` available for the "Bullet" key-change splat; delay/reverb low |
| Tonight Clean | Path 2 (clean) full, Path 1 muted; reverb Mix up, delay up — "Tonight, Tonight" / "1979" |
| Zero Lead | Path 1 full; `Pitch Wham` armed on EXP 1 (onboard); delay + reverb up; +level. Optional lead overdub stack: add `Top Secret OD` (Distortion+) → `Triangle Fuzz` (Big Muff) in front of the dirty amp |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | `Pitch Wham` (DigiTech Whammy) — octave-up for "Zero", dive for "Bodies"; auto-assign, bypass on the onboard toe switch |
| EXP 2 (onboard) | Volume (post-mix) for swells and level-matching the two snapshots (a `Volume` block's Position auto-assigns here) |
| Control A (EX2 #1 pedal) | Lead-lift morph into "Zero Lead" (delay + reverb Mix) |
| Control B (EX2 #1 toe switch) | `Tycoctavia Fuzz` toggle, so it stays reachable while the onboard switches show snapshots |
| Control C (EX2 #2 pedal) | Free |
| Control D (EX2 #2 toe switch) | Free |
| Snapshots | Mixer path mute/balance + delay/reverb Mix per the table above |
| FX Loop slot | Not used (all-internal rig) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

Set in **Helix Stadium Edit**: tap-hold a switch → **Label/Color**. Labels and LED colors store **per
preset**; colors **mirror each real pedal's enclosure**. Most channel changes here are **snapshots**, so only
the spot-color pedals need Stomp switches.

| Assign to | Block | Label (real pedal) | Scribble / short | LED color (mirrors pedal) |
|-----------|-------|--------------------|------------------|---------------------------|
| Stomp 1 | `Tycoctavia Fuzz` | Fender Blender | BLENDER | **White** — the Blender's chrome box |
| Stomp 2 (opt) | `Top Secret OD` | MXR Distortion+ | DIST+ | **Yellow** — for the lead overdub stack |
| Stomp 3 (opt) | `Triangle Fuzz` | EHX Big Muff Pi | BIG MUFF | **Red** — lead/overdub color |
| EXP 1 (onboard) | `Pitch Wham` | DigiTech Whammy | WHAMMY | **Red** — the Whammy's red chassis |

- Palette (standard Helix): White, Red, Dark Red, Amber, Yellow, Green, Turquoise, Blue, Dark Blue, Purple,
  Pink, Off. `Deluxe Comp` (3630 stand-in) and `Dynamic Plate` stay always-on — no Stomp.

## Dial-in notes

- **The heavy tone is amp gain + power-squash, mids scooped** (think *Ride the Lightning*) — not fuzz. The
  `Deluxe Comp` in front is doing the Alesis 3630's job: it compresses *into* the amp to drive the
  power-section saturation. If it sounds boxy, scoop the dirty amp's Mid further (toward 3.0) and lift
  Bass/Treble; don't reach for a fuzz to fix it.
- **Level-match the two paths** so "Tonight Clean" isn't quieter than "Bullet Heavy" — use the Mixer channel
  levels per snapshot. This is the single most important step in a dual-amp preset.
- **Cleans want headroom:** keep the AC30 Top Boost below breakup and let the **Cut** control tame the top end;
  "1979"/"Thirty-Three" jangle leaned on a **Fender Twin** clean (James Iha's) — for that, swap Path 2 to
  `US Double Black` (Vibrato channel) + `2x12 Double C12N`. "To Forgive" was a *malfunctioning* silver-face
  Bassman Corgan kicked — not reproducible, but `US Tweedman` (the Agoura tweed Bassman, Bright/Jumped channel)
  gets the ballpark if you want it.
- **For "Bullet"'s bridge**, kick in `Tycoctavia Fuzz` on top of the dirty amp for the broken-speaker splat.
- **"Zero"'s filter sweep was a studio effect, not a pedal:** it's a *kick-drum-triggered envelope filter*
  applied at the desk (sidechain), so a live rig can't reproduce it faithfully. Closest live substitute is a
  `Mutant Filter` (Mu-Tron III) set to a slow envelope — but treat it as an impression, not the record.
- **Mic trick (studio):** Strat parts used an **SM57** on the bottom-right speaker; Les Paul / humbucker parts
  a **Sennheiser MD421** — the dirty cab's mic is `57 Dynamic` to match the Strat-heavy rhythm.

## Powercab setup

- **Mode:** **Flat (FRFR)**, **both** Helix Cab blocks **ON**. Required — two parallel cabs can't be served by
  one Powercab speaker model, and FRFR lets both cabs recall with the preset (no L6 LINK).
- **No speaker-model alternative** for this preset (it's inherently two-cab).

## References / sources

- [Billy Corgan, April 1996 Guitar interview (JMP-1/Alesis/Mesa rig; song-by-song) — Starla.org](https://www.starla.org/articles/crsh4_96.htm)
- [Smashing Pumpkins, Mellon Collie 1995 interview (Marshall rack / pedal quotes) — Guitar World](https://www.guitarworld.com/features/smashing-pumpkins-mellon-collie-1995-interview)
- [Rig Rundown: Smashing Pumpkins / Billy Corgan — Premier Guitar](https://www.premierguitar.com/gear/rig-rundown-smashing-pumpkins-billy-corgan)
- [Billy Corgan's guide to the classic Pumpkins sound (Distortion+ → Muff) — Loudersound](https://www.loudersound.com/features/billy-corgans-guide-to-getting-the-classic-pumpkins-guitar-sound)
- [Engineering the Sound: Mellon Collie (Flood / Alan Moulder) — Happy Mag](https://happymag.tv/engineering-the-sound-the-smashing-pumpkins-mellon-collie-and-the-infinite-sadness/)
