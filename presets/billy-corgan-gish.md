---
name: Corgan Gish
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Siva
  - I Am One
  - Rhinoceros
  - "Gish (1991)"
genre: alt rock
amp: Brit 2203MV
cab: 4x12 1960 T75 (FRFR) — or OFF with a Powercab GREEN speaker model
based_on: ADA MP-1 into a KT88 Marshall JCM800 2203, Op-Amp Big Muff, EHX Electric Mistress
dsp_paths: 1
snapshots:
  - Crunch Rhythm
  - Big Muff
  - Mistress Lead
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - example
  - billy-corgan
  - smashing-pumpkins
  - big-muff
---

# Corgan Gish

Gish-era Pumpkins: a KT88-tubed Marshall JCM800 pushed by an ADA MP-1 preamp for an articulate, slightly
rounded crunch, with an Op-Amp Big Muff kicked in for the heavy/fuzz sections ("Siva"). Brighter and less
layered than Siamese Dream. Single amp; clean→dirt is amp crunch plus a footswitched fuzz.

> [!NOTE]
> `status: draft` — model names are verified against the Stadium models list; parameter values are starting
> points. Two honest substitutions: Corgan's **Op-Amp** Big Muff isn't modeled, so this uses `Triangle Fuzz`
> (the closest real Big Muff — dial tone/sustain to taste); and there is no ADA MP-1 model, so the amp's own
> Drive carries the crunch (add a clean boost in front if you want more of the MP-1 push).

## Signal chain

Modulation sits **in front of the amp** (as Corgan ran it); delay sits **post-Amp+Cab** per the house
effects-loop convention. See `../docs/signal-chain-conventions.md`.

| # | Block | Model | Key params (starting point) | Path | Notes |
|---|-------|-------|-----------------------------|------|-------|
| 1 | Noise Gate | `Noise Gate` | thr -56 dB, decay 35% | 1A | tames the Muff |
| 2 | Phaser | `Pebble Phaser` | rate slow, off by default | 1A | EHX Small Stone; pre-amp |
| 3 | Flanger | `Courtesan Flange` | rate slow, depth med, off by default | 1A | EHX Electric Mistress; pre-amp |
| 4 | Fuzz | `Triangle Fuzz` | sustain 3 o'clock, tone 12, level to unity | 1A | Big Muff; off by default (snapshot) |
| 5 | Amp | `Brit 2203MV` | drive 5.5, bass 5, mid 6, treble 6.5, presence 5, master 8.5 | 1A | KT88 JCM800 crunch |
| 6 | Cab / IR | `4x12 1960 T75` | mic 57 Dyn, distance 2", low cut 80 Hz, high cut 10 kHz | 1A | **OFF** if Powercab in speaker mode |
| 7 | Delay | clean digital delay (pick from the unit's Digital/Vintage Digital list) | time 1/8, feedback 12%, mix 12% | 1A | post-amp; Korg SDD-2000 character |

## Snapshots

| Snapshot | What changes |
|----------|--------------|
| Crunch Rhythm | Fuzz OFF, mod OFF — amp crunch carries it; tight and bright |
| Big Muff | `Triangle Fuzz` ON (sustain up) — the "Siva" heavy sound |
| Mistress Lead | Fuzz ON + `Courtesan Flange` ON, delay mix +, amp master +1 for level |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 | Volume (post-chain) for swells and level |
| EXP 2 | Unassigned — reserve |
| FX Loop slot | Not used (all-internal rig) |

## Dial-in notes

- Bright 70s-style single-coils are the voicing here; keep the amp Treble/Presence up and let it chime.
- The Big Muff is for sections, not the whole song — Gish is more amp-crunch than wall-of-fuzz.
- If it sounds too modern/tight, lower the amp Drive and lean on pick attack.

## Powercab setup

- **Mode:** Flat (FRFR), Helix Cab block **ON** (`4x12 1960 T75`). Recommended here so the cab travels with
  the preset (no L6 LINK, so a Helix cab is the only cab that recalls automatically).
- **Speaker-model alternative:** set the Powercab to the **GREEN** (Greenback) or **VINTAGE** (V30) model and
  turn the Helix Cab block **OFF** — more "amp in the room," but you must select it by hand on the cab.

## References / sources

- MusicRadar — Smashing Pumpkins recording history; Glitter Cop blog — guitar sounds of Gish & Siamese Dream.
- kitrae.net — Big Muff Op-Amp history (variant identification).
- Reverb — ADA MP-1 pair with Gish/Siamese provenance.
