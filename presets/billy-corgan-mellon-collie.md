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
amp: Brit 2203MV (dirty) + A30 Fawn Brt (clean)
cab: 4x12 1960 T75 (dirty) + 4x12 Greenback 25 (clean) — FRFR, both Helix cabs ON
based_on: JMP-1/JCM800 + Big Muff for heavy; Vox AC30 / Fender Twin for cleans; Fender Blender; DigiTech Whammy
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
("Bullet", "Zero") that one amp can't cover. This is the repo's **dual-amp example**: a dirty Marshall+Muff
path and a clean Vox path running in parallel, switched by snapshot. (Per the research, the heavy tone is
still fuzz-into-Marshall, not a high-gain channel; the clean is a genuinely different amp — hence two amps.)

> [!NOTE]
> `status: draft` — verified model names, starting-point values. As elsewhere, the **Op-Amp** Big Muff isn't
> modeled (`Triangle Fuzz` stands in); `Tycoctavia Fuzz` covers the Fender Blender octave splat on "Bullet".
> Because two amps + two cabs run in parallel, this preset **must** be FRFR (you can't run two Powercab
> speaker models at once) — both Helix cabs stay ON.

## Routing

Two parallel amp paths summed to the output, switched per snapshot. Spread them across both DSPs:

- **Path 1 (dirty):** `Pitch Wham` → `Noise Gate` → `Tycoctavia Fuzz` (opt) → `Triangle Fuzz` → `Brit 2203MV`
  → `4x12 1960 T75`
- **Path 2 (clean):** `A30 Fawn Brt` → `4x12 Greenback 25` → `70s Chorus`
- **Shared post (after Merge > Mixer):** clean digital delay → `Dynamic Plate` → Output

Set Path 2's input to the guitar in parallel with Path 1 so both amps see the dry signal; snapshots mute the
path you're not using at the Mixer.

## Signal chain

| # | Block | Model | Key params (starting point) | Path | Notes |
|---|-------|-------|-----------------------------|------|-------|
| 1 | Pitch | `Pitch Wham` | EXP 2, heel = unity, off by default | 1A | DigiTech Whammy — "Zero" / "Bodies" |
| 2 | Noise Gate | `Noise Gate` | thr -54 dB, decay 30% | 1A | tames the Muff |
| 3 | Octave Fuzz | `Tycoctavia Fuzz` | off by default | 1A | Fender Blender splat for "Bullet" bridge |
| 4 | Fuzz | `Triangle Fuzz` | sustain 1 o'clock, tone 1 o'clock, level 3 o'clock | 1A | the heavy chorus tone |
| 5 | Amp (dirty) | `Brit 2203MV` | drive 4, bass 5, mid 4, treble 6.5, presence 6, master 8.5 | 1A | scooped, square-ish JMP-1 character |
| 6 | Cab (dirty) | `4x12 1960 T75` | mic 57 Dyn, distance 2", low cut 85 Hz, high cut 10 kHz | 1A | Helix cab ON (FRFR) |
| 7 | Amp (clean) | `A30 Fawn Brt` | drive 3.5, bass 5, mid 6, treble 6, cut 4, master 7 | 2A | Vox AC30 — "Tonight, Tonight" |
| 8 | Cab (clean) | `4x12 Greenback 25` | mic 121 Rbn, distance 3", low cut 90 Hz, high cut 9 kHz | 2A | warmer clean cab |
| 9 | Chorus | `70s Chorus` | rate slow, depth med, mix 45% | 2A | Boss CE-1 shimmer on cleans |
| 10 | Delay | clean digital delay (pick from the unit's Digital/Vintage Digital list) | time 1/4, feedback 18%, mix 14% | Mix | shared, post-merge |
| 11 | Reverb | `Dynamic Plate` | decay 2.4 s, mix 14%, tone med | Mix | shared; bigger for ballads |

## Snapshots

| Snapshot | What changes |
|----------|--------------|
| Bullet Heavy | Path 1 (dirty) full, Path 2 muted; `Triangle Fuzz` ON; delay/reverb low — "Bullet" / "Jellybelly" |
| Tonight Clean | Path 2 (clean) full, Path 1 muted; `70s Chorus` ON; reverb up — "Tonight, Tonight" / "1979" |
| Zero Lead | Path 1 full; `Triangle Fuzz` ON; `Pitch Wham` available on EXP 2; delay + reverb up; +level |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 | Volume (post-mix) for swells and level matching between snapshots |
| EXP 2 | `Pitch Wham` (DigiTech Whammy) — octave-up for "Zero", divebombs for "Bodies" |
| FX Loop slot | Not used (all-internal rig) |

## Dial-in notes

- **Level-match the two paths** so "Tonight Clean" isn't quieter than "Bullet Heavy" — use the Mixer channel
  levels (or amp Channel Volume) per snapshot. This is the most important step in a dual-amp preset.
- Heavy tone is fuzz-into-Marshall with a scooped EQ; if it's muddy, cut mids on the dirty amp, not the fuzz.
- For "Bullet"'s broken-speaker bridge, kick in `Tycoctavia Fuzz` on top of (or instead of) the Big Muff.
- Cleans want headroom — keep the AC30 below breakup and let the chorus do the width.

## Powercab setup

- **Mode:** Flat (FRFR), **both** Helix Cab blocks **ON**. Required here — two parallel cabs can't be served
  by Powercab speaker models, and FRFR also lets both cabs recall with the preset (no L6 LINK).
- No speaker-model alternative for this preset (it's inherently two-cab).

## References / sources

- Guitar Player / Guitar World — Mellon Collie interviews (JMP-1 + Mesa rig; JCM800 for leads; Vox AC30 on
  "Tonight, Tonight"; Fender Bassman on "To Forgive").
- Starla.org — April 1996 Guitar School interview (song-by-song amps/guitars).
- Premier Guitar / Reverb — JMP-1 and rig provenance; Whammy used on "Zero" (Iha) / "Bodies" (Corgan).
