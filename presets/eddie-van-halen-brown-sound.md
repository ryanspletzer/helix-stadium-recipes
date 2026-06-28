---
name: EVH Brown Sound
artist: Eddie Van Halen
songs:
  - Van Halen (1978) — Runnin' with the Devil / Ain't Talkin' 'bout Love
  - Unchained (Fair Warning, 1981)
genre: hard rock
amp: Brit Plexi Brt
cab: 4x12 Greenback 25 (FRFR) — or OFF when using the Powercab BROWN speaker model
based_on: Variac'd Marshall Super Lead 100 "Plexi", MXR Phase 90 (script), MXR Flanger, Echoplex EP-3
dsp_paths: 1
snapshots:
  - Brown Rhythm
  - Phase Lead
  - Unchained
powercab_mode: speaker-model
powercab_preset: "Speaker Modeling: BROWN (Celestion G12 EVH)"
helix_cab: off
status: draft
tags:
  - example
  - eddie-van-halen
  - plexi
---

# EVH Brown Sound

Early-Van-Halen "brown sound": a cranked, Variac'd Plexi into Greenback-loaded 4x12s, with EVH's modulation
**in front** of the amp and a clean slapback delay sitting **post-amp (in the loop)** so repeats stay
articulate. Built as one preset with three snapshots covering rhythm and two lead flavors.

> [!NOTE]
> `status: draft` — model names are verified against the Stadium models list, but the parameter values are
> starting points. Dial to taste on the unit and update this file with what you land on.

## Signal chain

Note the deliberate deviation from the house convention (`../docs/signal-chain-conventions.md`): EVH ran
his **phaser and flanger in front of the amp**, so they're placed pre-amp here. The **delay and reverb stay
post-Amp+Cab** to simulate effects-loop placement and keep the slapback clean.

| # | Block | Model | Key params (starting point) | Path | Notes |
|---|-------|-------|-----------------------------|------|-------|
| 1 | Noise Gate | `Noise Gate` | thr -58 dB, decay 75 ms | 1A | tame the high-gain front end |
| 2 | Phaser | `Script Mod Phase` | rate ~ 0.4, mix 100% | 1A | pre-amp (EVH ran it in front); off by default |
| 3 | Flanger | `Gray Flanger` | Rate ~0.4 Hz, Width 50%, Manual 40%, Regeneration 95% (near max), Mix 100%, Level 0 dB, Headroom default | 1A | pre-amp; off by default (Unchained snapshot) |
| 4 | Amp | `Brit Plexi Brt` | drive 7.5, bass 5.0, mid 6.0, treble 6.5, presence 5.0, master 9.5, ch vol 6, sag 7, bias hot | 1A | the brown sound lives in master + sag |
| 5 | Cab / IR | `4x12 Greenback 25` | mic 57 Dyn, distance ~2", low cut 80 Hz, high cut 9 kHz | 1A | **OFF** when Powercab is in BROWN speaker mode |
| 6 | Delay | `Transistor Tape` | time ~340 ms (1/8), feedback 15%, mix 18%, wow/flutter low | 1A | post-amp = "in the loop"; clean slap |
| 7 | Reverb | `Hot Springs` | decay 2.0 s, mix 12%, tone med | 1A | light spring; glue, not a wash |

## Snapshots

| Snapshot | What changes |
|----------|--------------|
| Brown Rhythm | Phaser OFF, Flanger OFF, delay mix 12%, gate snug — tight chugging rhythm |
| Phase Lead | `Script Mod Phase` ON, delay mix 22%, amp ch vol +1 for a small level bump |
| Unchained | `Gray Flanger` ON (phaser OFF), delay mix 18% — the Unchained intro swirl |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 | Volume (post-chain) for swells and overall level |
| EXP 2 | Unassigned — reserve for a delay-mix or amp-gain morph if wanted |
| FX Loop slot | Not used (all-internal rig; no ISP Decimator II present) |

## Dial-in notes

- Bridge humbucker, guitar volume up; back the guitar volume off to clean up — the Plexi model should
  clean up with the knob, which is core to the EVH touch.
- The "brown" character is mostly **master volume high + sag**, not extreme drive. Resist over-gaining.
- Slapback should be felt, not heard as a distinct repeat — keep `mix` low and `feedback` low.

## Powercab setup

- **Mode:** Speaker Modeling.
- **Powercab preset to select:** the **BROWN** speaker model (Celestion G12 EVH) — pick a stored Powercab
  preset set to it. Select it by hand (no L6 LINK yet).
- **Helix Cab block:** **OFF** (block #5 bypassed) so the Powercab supplies the cab — never double-cab.
- **FRFR alternative:** set the Powercab to **Flat (FRFR)** and turn the Helix Cab block **ON**
  (`4x12 Greenback 25`) instead.

## References / sources

- Fill in tone-research citations here (interviews / rig breakdowns) when this preset is finalized.
