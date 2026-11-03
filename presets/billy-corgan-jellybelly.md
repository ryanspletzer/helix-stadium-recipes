---
name: Corgan Jellybelly
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Jellybelly
  - "Mellon Collie and the Infinite Sadness (1995)"
genre: alt rock
amp: Brit 2203MV
cab: 4x12 1960 T75 (Helix Cab block ON; Powercab in Flat/FRFR)
based_on: Marshall JMP-1 rack preamp (OD1) → Alesis 3630 compressor → Mesa/Boogie Strategy 500 power amp at half power → Marshall 1960A 4x12; 1984 JCM800 2203 for lead overdubs
dsp_paths: 1
snapshots:
  - Jelly Rhythm
  - Army Boost
  - Ruby Lead
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - billy-corgan
  - smashing-pumpkins
  - song-specific
  - single-amp
unit_slot: 3B
unit_name: BC-JELLY
---

# Corgan Jellybelly

The "fat rhythm sound" of *Mellon Collie*, built for one song.
Corgan named "Jellybelly" as the clearest example of his 1995 rack rig:
**Marshall JMP-1 preamp → Alesis 3630 compressor → Mesa/Boogie power amp at half power → Marshall 4x12**.
There is **no fuzz pedal** in the documented chain.
The distortion is preamp gain, squashed by the compressor and then thickened by a sagging power amp,
and the record stacks it into the "Pumpkin guitar overdub army".
Modulation, delay and reverb are not documented on the track, so the core snapshot stays dry.

> [!NOTE]
> `status: draft` — verified model names, starting-point values.
> Built on the unit on 2026-11-03 as **3B BC-JELLY** (blocks, values, gate, snapshots, Stomp bypasses,
> Control A); not yet played and level-matched by ear.
> No JMP-1 preamp or Mesa Strategy power amp is modeled, so the stand-in is a cranked, mid-scooped
> `Brit 2203MV` (the JMP-1 is a JCM800-derived rack preamp) with `Deluxe Comp` in front as the Alesis 3630.
> The `Top Secret OD` / `Triangle Fuzz` lead stack is the *Siamese Dream* overdub recipe,
> included only as an option for the lead snapshot.
> Param labels not yet confirmed on the unit are flagged "confirm on unit".

## Signal chain

One path (1A), mono. Pre-amp dynamics and drives first; the amp's "effects loop" position holds the
volume pedal and the optional plate.
See `../docs/signal-chain-conventions.md`.

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 0 | Input 1 | Input 1 block gate | Inst 1 Gate ON, Threshold -54 dB, Decay 120 ms (ms, 0–1000) | 1A | the Boss NS-2 job without spending a chain slot |
| 1 | Compressor | `Deluxe Comp` | Sidechain Off, Threshold -24.0 dB, Ratio 4:1, Attack 20 ms, Release 200 ms, Mix 100%, Level +3.0 dB, Knee +5.3 dB (default); all labels confirmed on unit | 1A | **Alesis 3630 stand-in — always on**; squashes the pick attack *into* the amp like the rack |
| 2 | Drive | `Top Secret OD` | Gain 3.0, Level 7.0 (two knobs only, 0.0–10.0, confirmed); **off** by default | 1A | DOD 250 ≈ MXR Distortion+; lead push for "Ruby Lead" |
| 3 | Fuzz | `Triangle Fuzz` | Sustain 7.0, Tone 4.5, Level 5.0 (all 0–10, confirmed); **off** by default | 1A | optional Big Muff overdub layer, Control B toggle |
| 4 | Amp | `Brit 2203MV` | **Jack High**, Drive 7.5, Bass 6.5, Mid 3.5, Treble 6.5, Presence 5.5, Master 8.0, Level -8.0 dB (range -40.0 to +10.0), Sag Stock, Ripple Stock, Z PrePost 3.0 (default), Hype 0.0 | 1A | JMP-1 OD1 + half-power Mesa: high input, scooped mids, Master high for power-amp sag |
| 5 | Cab | `4x12 1960 T75` | Mic 57 Dynamic, Position 4.0 (default; a 0–10 slider, not a named spot), Angle 0 degrees, Distance 2.00 in, Low Cut 85 Hz, High Cut 10.0 kHz, Level 0.0 dB, Cab 2 No Cab, Pan Center, Delay 0.0 ms | 1A | the 1960A with G12T-75s; Helix cab ON (FRFR) |
| 6 | Volume | `Volume` | Position 100% → EXP 2 (auto-assign), Curve Linear (the model's only two controls; shown on the unit as "Volume Pedal") | 1A | post-cab master ride for the stop/start hits |
| 7 | Reverb | `Dynamic Plate` | Decay 1.4 sec, Predelay 20 ms, Damping 6.0 kHz, Motion Rate 0.0, Motion Range 0.0, Mix 8%, Low Freq 100 Hz, Low Gain 0.0 dB, Low Cut 120 Hz, High Cut 8.0 kHz, Level 0.0 dB, Trails Off; **off** by default | 1A | lead-only air; the record's rhythm guitars are dry |

### Units (so they match the Helix UI)

- Gate **Decay** is ms; reverb **Decay** is seconds; **Mix** is %; amp and effect **Level** are dB.
- `Brit 2203MV` (confirmed on unit): **Jack** Low/High; Drive / Bass / Mid / Treble / Presence / Master
  0.0–10.0; Level dB (-40.0 to +10.0); Sag and Ripple read **Stock** at midpoint (±10.0); Z PrePost; Hype.
- `Deluxe Comp` (confirmed on unit): Sidechain; Threshold dB; Ratio as buttons 2:1 / 3:1 / 4:1 / 6:1 / 10:1 / 20:1;
  Attack ms; Release ms; Mix %; Level dB; Knee dB.
- The app lists the cab as "4x12 1960A T75" and the volume block as "Volume Pedal";
  the catalog names are `4x12 1960 T75` and `Volume`.

## Snapshots

> [!TIP]
> Enable **Snapshot Control** on the amp **Level** and the reverb **Mix** before dialing
> (press-and-turn the knob, or tap the parameter → Snapshot Ctrl ON),
> otherwise a value edited in one snapshot changes in all of them.

| Snapshot | What changes |
|----------|--------------|
| Jelly Rhythm | `Deluxe Comp` on; `Top Secret OD`, `Triangle Fuzz`, `Dynamic Plate` off; amp Level -8.0 dB. The verse/chorus riff tone |
| Army Boost | Same blocks; amp Level **-6.0 dB** (+2 dB) for the stacked-chorus "overdub army" sections |
| Ruby Lead | `Top Secret OD` on into the amp; `Dynamic Plate` on (Mix 8%); amp Level **-5.0 dB**. `Triangle Fuzz` available on Control B for the Muff-layer overdub voice |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free (no wah or Whammy on this song) |
| EXP 2 (onboard) | `Volume` Position (auto-assign) — swells and stop/start cleanup |
| Control A (EX2 #1 pedal) | `Dynamic Plate` Mix (assigned as Exp Pedal A; Min/Max left at the default full range — drag the Max marker on the Mix slider to ~20% for a subtler sweep) |
| Control B (EX2 #1 toe switch) | `Triangle Fuzz` bypass toggle (planned; not yet assigned on the unit) |
| Control C (EX2 #2 pedal) | Free |
| Control D (EX2 #2 toe switch) | `Top Secret OD` bypass toggle (planned; not yet assigned on the unit) |
| FX Loop slot | Not used (all-internal rig) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

| Assign to | Block | Label (real pedal) | Scribble / short | LED color |
|-----------|-------|--------------------|------------------|-----------|
| Stomp 1 | `Top Secret OD` | MXR Distortion+ | DIST+ | **Yellow** |
| Stomp 2 | `Triangle Fuzz` | EHX Big Muff Pi | BIG MUFF | **Red** |
| Stomp 3 | `Dynamic Plate` | Studio plate | PLATE | **Turquoise** |

`Deluxe Comp` stays always-on and gets no Stomp.
The three bypass assignments (Stomp A1/A2/A3, Latching) are done on the unit;
labels and LED colors still need setting in Command Center.

## Dial-in notes

- **Tuning:** the album is a half step down (Eb standard).
  For "the chunka-chunka thrash numbers like Jellybelly" Corgan cited the "grunge tuning",
  which Iha described as dropping only the low string;
  fan tabs read that as Db Ab Db Gb Bb Eb. Treat the dropped low string as likely but unconfirmed.
- **Guitar:** Corgan's main *Mellon Collie* guitar was a '57 reissue Strat;
  start on the bridge single-coil and pick hard. A humbucker gets closer to Iha's doubled parts.
- **The gain is the amp, not a pedal.** If the riff sounds fizzy, lower Drive toward 6.5 and raise Master,
  not the other way round: the half-power Mesa's sag is the "fat" in the fat rhythm sound.
- **The compressor is doing the 3630's job.** The real unit sat between the JMP-1 and the power amp.
  Helix's amp block bundles preamp and power amp,
  so the comp goes in front and drives the amp harder.
  If it feels too spongy on palm mutes, raise its Threshold (less compression) before touching the amp.
- **Mids:** keep the amp Mid scooped (3.5) and let Bass/Treble carry the width; the record's wall is many
  tracks of this, so one live guitar wants a touch more Mid (4.0) to not vanish in a band mix.
- **Level normalization:** -8.0 dB is the starting trim per `../docs/signal-chain-conventions.md`;
  A/B against the VH4 preset's "Grace Rhythm" snapshot and keep peaks green/amber on the Powercab.

## Build order in the Helix Stadium app

Done on 2026-11-03 via the desktop app; kept here so the preset can be rebuilt from scratch.

1. Select preset **3B**, name it **BC-JELLY**.
2. Add blocks in order on Path 1A: Dynamics → `Deluxe Comp`; Distortion → `Top Secret OD`;
   Distortion → `Triangle Fuzz`; Amp → `Brit 2203MV`; Cab → `4x12 1960 T75`; Volume/Pan → `Volume` ("Volume Pedal");
   Reverb → `Dynamic Plate`.
3. Set every parameter per the table; bypass `Top Secret OD`, `Triangle Fuzz`, `Dynamic Plate`.
4. Input 1 block: Inst 1 Gate ON, Threshold -54 dB, Decay 120 ms.
5. Snapshot Control on amp Level and plate Mix; set snapshots 1–3 per the table and name them.
6. Save.

## Powercab setup

- **Mode:** **Flat (FRFR)**, Helix Cab block **ON** (`4x12 1960 T75`).
- **Powercab preset to select:** Flat (FRFR), by hand — no L6 LINK yet.
- **Speaker-model alternative:** Powercab **Vintage** (Celestion Vintage 30 voicing, closest stock model to a
  Marshall 4x12) with the Helix Cab block **OFF** — never both.

## References / sources

- [Billy Corgan, "Orange Crunch", Guitar School 1996 (JMP-1 / Alesis / Mesa rig; "Jellybelly" quote) — Starla.org](https://www.starla.org/articles/crsh4_96.htm)
- [Smashing Pumpkins, Mellon Collie 1995 interview ("grunge tuning" for Jellybelly) — Guitar World](https://www.guitarworld.com/features/smashing-pumpkins-mellon-collie-1995-interview)
- [The Gear of The Smashing Pumpkins — Reverb](https://reverb.com/news/the-gear-of-the-smashing-pumpkins)
- [Rig Rundown: The Smashing Pumpkins — Mixdown](https://mixdownmag.com.au/features/rig-rundown-the-smashing-pumpkins/)
- [Jellybelly tab — Starla.org](https://www.starla.org/history/sadmachines2/tabs/jellybelly.txt)
- Era-wide context: `billy-corgan-mellon-collie.md` and `billy-corgan-siamese-dream.md` in this folder.
