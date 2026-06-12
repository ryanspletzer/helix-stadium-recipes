---
name: Corgan Mellon Collie
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Bullet with Butterfly Wings
  - Zero
  - Tonight, Tonight
  - "1979"
  - "Mellon Collie and the Infinite Sadness (1995)"
genre: alt rock
amp: Brit 2203MV (dirty, JMP-1/Mesa-style) + A30 Fawn Brt (clean)
cab: 4x12 1960 T75 (dirty) + 4x12 Greenback 25 (clean) — FRFR, both Helix cabs ON
based_on: Marshall JMP-1 preamp + Mesa Strategy 500 power amp (heavy); Vox AC30 / Fender Twin (clean); Fender Blender; DigiTech Whammy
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
("Bullet", "Zero") that one amp can't cover. This is the repo's **dual-amp example**: a dirty Marshall path
and a clean Vox path running in parallel, switched by snapshot.

**Important:** unlike *Siamese Dream*, the MCIS heavy tone is **amp/preamp distortion, not fuzz.** Corgan's
primary heavy-rhythm source was the **Marshall JMP-1 rack preamp → Alesis comp → Mesa/Boogie power amp** — he
described it as *"Marshall preamps cranked to unholy hell… square-wave-ish… basically a rack into a cabinet"*
with scooped, Hetfield-style mids. The Big Muff was the *Siamese Dream* sound and is **not** the MCIS engine
— so there's no Muff here.

> [!NOTE]
> `status: draft` — verified model names, starting-point values. No JMP-1 preamp or Mesa power-amp is
> modeled, so a **cranked, mid-scooped `Brit 2203MV`** stands in for that rack character. `Tycoctavia Fuzz`
> covers the **Fender Blender** octave splat on "Bullet" (confirmed by a 1995 Corgan interview). Because two
> amps + two cabs run in parallel, this preset **must** be FRFR — both Helix cabs stay ON.

## Routing

Two parallel amp paths summed to the output, switched per snapshot. Spread them across both DSPs:

- **Path 1 (dirty):** `Pitch Wham` → `Noise Gate` → `Tycoctavia Fuzz` (opt) → `Brit 2203MV` (cranked,
  scooped) → `4x12 1960 T75`
- **Path 2 (clean):** `A30 Fawn Brt` → `4x12 Greenback 25` → `70s Chorus`
- **Shared post (after Merge > Mixer):** clean digital delay → `Dynamic Plate` → Output

Set Path 2's input to the guitar in parallel with Path 1 so both amps see the dry signal; snapshots mute the
path you're not using at the Mixer.

## Signal chain

| # | Block | Model | Key params (starting point) | Path | Notes |
|---|-------|-------|-----------------------------|------|-------|
| 1 | Pitch | `Pitch Wham` | EXP 2, heel = unity, off by default | 1A | DigiTech Whammy — "Zero" / "Bodies" |
| 2 | Noise Gate | `Noise Gate` | thr -54 dB, decay 30% | 1A | tightens the high-gain amp |
| 3 | Octave Fuzz | `Tycoctavia Fuzz` | off by default | 1A | Fender Blender splat for "Bullet" key change |
| 4 | Amp (dirty) | `Brit 2203MV` | drive 7.5, bass 7, mid 3, treble 7, presence 6.5, master 8 | 1A | JMP-1/Mesa "rack" character — scooped, square-ish |
| 5 | Cab (dirty) | `4x12 1960 T75` | mic 57 Dyn, distance 2", low cut 85 Hz, high cut 10 kHz | 1A | Helix cab ON (FRFR) |
| 6 | Amp (clean) | `A30 Fawn Brt` | drive 3.5, bass 5, mid 6, treble 6, cut 4, master 7 | 2A | Vox AC30 — "Tonight, Tonight" |
| 7 | Cab (clean) | `4x12 Greenback 25` | mic 121 Rbn, distance 3", low cut 90 Hz, high cut 9 kHz | 2A | warmer clean cab |
| 8 | Chorus | `70s Chorus` | rate slow, depth med, mix 45% | 2A | Boss CE-1 shimmer on cleans |
| 9 | Delay | clean digital delay (pick from the unit's Digital/Vintage Digital list) | time 1/4, feedback 18%, mix 14% | Mix | shared, post-merge |
| 10 | Reverb | `Dynamic Plate` | decay 2.4 s, mix 14%, tone med | Mix | shared; bigger for ballads |

## Snapshots

| Snapshot | What changes |
|----------|--------------|
| Bullet Heavy | Path 1 (dirty) full, Path 2 muted; amp carries the distortion; `Tycoctavia Fuzz` available for the "Bullet" key-change splat |
| Tonight Clean | Path 2 (clean) full, Path 1 muted; `70s Chorus` ON; reverb up — "Tonight, Tonight" / "1979" |
| Zero Lead | Path 1 full; `Pitch Wham` available on EXP 2; delay + reverb up; +level |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 | Volume (post-mix) for swells and level matching between snapshots |
| EXP 2 | `Pitch Wham` (DigiTech Whammy) — octave-up for "Zero", divebombs for "Bodies" |
| FX Loop slot | Not used (all-internal rig) |

## Dial-in notes

- The heavy tone is **amp gain, mids scooped** (think *Ride the Lightning*) — not fuzz. If it sounds boxy,
  scoop the dirty amp's mids further and lift bass/treble; don't reach for a fuzz to fix it.
- **Level-match the two paths** so "Tonight Clean" isn't quieter than "Bullet Heavy" — use the Mixer channel
  levels (or amp Channel Volume) per snapshot. This is the most important step in a dual-amp preset.
- For "Bullet"'s broken-speaker bridge, kick in `Tycoctavia Fuzz` on top of the dirty amp.
- Cleans want headroom — keep the AC30 below breakup and let the chorus do the width.

## Powercab setup

- **Mode:** Flat (FRFR), **both** Helix Cab blocks **ON**. Required here — two parallel cabs can't be served
  by Powercab speaker models, and FRFR also lets both cabs recall with the preset (no L6 LINK).
- No speaker-model alternative for this preset (it's inherently two-cab).

## References / sources

- Guitar World (1995) — Corgan names the Fender Blender on "Bullet"; describes the JMP-1/Alesis/Mesa rig.
- Guitar Player (2025, 30th-anniversary) — "Marshall preamps cranked to unholy hell… basically a rack into a
  cabinet"; scooped Hetfield-style mids.
- Starla.org — April 1996 Guitar School interview (JCM800 for overdubs; JMP-1/Mesa rack; song-by-song amps).
- spfc.org — Fender Blender on "Bullet with Butterfly Wings" / "XYU".
