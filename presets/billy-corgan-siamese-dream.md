---
name: Corgan Siamese Dream
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Cherub Rock
  - Today
  - Mayonaise
  - Soma
  - "Siamese Dream (1993)"
genre: alt rock
amp: Brit 2203MV
cab: 4x12 1960 T75 (FRFR) — or OFF with a Powercab GREEN speaker model
based_on: Op-Amp Big Muff into a near-clean KT88 JCM800 (low input, master cranked); Boss CE-1 cleans
dsp_paths: 1
snapshots:
  - Today Clean
  - Wall Rhythm
  - Siamese Lead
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

# Corgan Siamese Dream

The signature Pumpkins tone. The amp runs nearly clean (low input, master cranked) and **the Big Muff makes
all the distortion** — bypass it and you get the chimey, chorus-y clean of "Today" / "Mayonaise". This is the
purest example of the single-amp + fuzz architecture: clean↔dirt is simply the fuzz on or off.

> [!NOTE]
> `status: draft` — verified model names, starting-point values. Corgan's **Op-Amp** Big Muff isn't modeled;
> `Triangle Fuzz` is the closest real Big Muff (set sustain/tone ~1 o'clock, level high to push the amp).
> MXR Distortion+ (his lead-stack pedal) and the MXR Phase 100 aren't modeled — `Script Mod Phase` (Phase 90)
> with the speed near minimum gets the "Siamese lead" swirl Corgan described.

## Signal chain

Keep the amp clean and let the fuzz do the work. Modulation in front (as he ran it); minimal delay/reverb —
this record is dry by design. See `../docs/signal-chain-conventions.md`.

| # | Block | Model | Key params (starting point) | Path | Notes |
|---|-------|-------|-----------------------------|------|-------|
| 1 | Noise Gate | `Noise Gate` | thr -54 dB, decay 30% | 1A | essential with the Muff |
| 2 | Chorus | `70s Chorus` | rate slow, depth med, mix 40% | 1A | Boss CE-1; ON for clean snapshot |
| 3 | Phaser | `Script Mod Phase` | speed near min, off by default | 1A | "Siamese lead" swirl; pre-amp |
| 4 | Flanger | `Courtesan Flange` | rate slow, off by default | 1A | EHX Electric Mistress; pre-amp |
| 5 | Fuzz | `Triangle Fuzz` | sustain 1 o'clock, tone 1 o'clock, level 3 o'clock | 1A | the wall; off by default |
| 6 | Amp | `Brit 2203MV` | drive 2.5, bass 5, mid 4.5, treble 6, presence 5, master 9 | 1A | near-clean platform; master high |
| 7 | Cab / IR | `4x12 1960 T75` | mic 57 Dyn, distance 2", low cut 85 Hz, high cut 10 kHz | 1A | **OFF** if Powercab in speaker mode |
| 8 | Reverb | `Dynamic Plate` | decay 1.6 s, mix 8%, tone med | 1A | subtle; this tone is mostly dry |

## Snapshots

| Snapshot | What changes |
|----------|--------------|
| Today Clean | Fuzz OFF, `70s Chorus` ON — the wide chimey clean intro of "Today" / "Mayonaise" |
| Wall Rhythm | `Triangle Fuzz` ON (sustain ~1 o'clock), chorus OFF, dry — the layered wall of fuzz |
| Siamese Lead | Fuzz ON + `Script Mod Phase` ON (speed min), reverb +, amp master +0.5 for level |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 | Volume (post-chain) for swells and clean-up |
| EXP 2 | Unassigned — reserve (or a `Pitch Wham` for divebombs) |
| FX Loop slot | Not used (all-internal rig) |

## Dial-in notes

- The magic is amp **Drive low, Master high** — a loud, clean-ish power-amp push that the fuzz slams into.
  If the dirty tone sounds fizzy/thin, lower the amp Drive further, not the fuzz.
- Lace-Sensor-style brightness suits this; a Strat neck/middle position flatters the clean snapshot.
- Layering is the studio secret — for a recorded wall, double/quad-track rather than adding gain.

## Powercab setup

- **Mode:** Flat (FRFR), Helix Cab block **ON** (`4x12 1960 T75`) — recommended so the cab recalls with the
  preset (no L6 LINK).
- **Speaker-model alternative:** Powercab **GREEN** (Greenback) with the Helix Cab block **OFF**; select it by
  hand on the cab.

## References / sources

- Guitar World — "The guitar that changed Billy Corgan's life" (EC Strat / Lace Sensors).
- Loudersound — Corgan's guide to the classic Pumpkins sound (Big Muff into low-gain JCM800; Phase 100 lead tip).
- guitar.com — Butch Vig on the Siamese Dream distortion; Reverb / Vieuphoria — Mu-Tron Bi-Phase.
