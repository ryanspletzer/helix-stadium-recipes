---
name: Corgan Siamese Dream
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Cherub Rock
  - Today
  - Mayonaise
  - Soma
  - Quiet
  - "Siamese Dream (1993)"
genre: alt rock
amp: Brit 2203MV
cab: 4x12 1960 T75 (Helix Cab block ON; Powercab in Flat/FRFR)
based_on: Op-Amp Big Muff Pi into a near-clean KT88-tubed JCM800 2203 (low input, Master cranked); MXR Distortion+ stacked for leads; MSA pedal-steel "Secret Weapon" fuzz; MXR Phase 90/100; EHX Electric Mistress; Mu-Tron Bi-Phase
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

The signature Pumpkins tone and the purest single-amp + fuzz patch in this repo. The JCM800 runs **nearly
clean** — amp **Jack set to Low** (the padded low-gain input), Master cranked, Drive at its sweet spot —
and the **Op-Amp Big Muff makes essentially all the distortion**.
Bypass the Muff and you get the chimey clean of "Today" / "Mayonaise"; kick it in and you get the wall.
Clean↔dirt is just the fuzz on or off.

> [!NOTE]
> `status: draft` — verified model names, starting-point values. Honest substitution: Corgan's **Op-Amp** Big
> Muff (scooped mids, heavy sustain) has no Helix model, so `Triangle Fuzz` is the closest real Big Muff. But
> two pedals long assumed un-modeled actually have near-twins on the Stadium, and are now included:
> **`Top Secret OD` (DOD OD-250) ≈ his MXR Distortion+** (Corgan: *"I used this to play leads… we'd run that
> through a Big Muff"* — so Distortion+ goes **into** the Muff), and **`Pocket Fuzz` (Jordan Boss Tone) ≈ the
> "Secret Weapon"** MSA pedal-steel fuzz Butch Vig used on the "Cherub Rock" solo. Fuzz/mod param labels not
> yet confirmed on the unit are flagged "confirm on unit."

## The architecture (one near-clean amp, fuzz does the work)

The magic is **amp Drive low, Master high** — a loud, clean-ish power-amp push that the fuzz slams into. The
KT88 power tubes add grip and power-stage saturation **without** extra preamp clipping. Corgan stacked gain in
*series* — Distortion+ → Big Muff → cranked power tubes — rather than using one high-gain channel. If the
dirty tone is fizzy or thin, **lower the amp Drive further, not the fuzz.**

## Signal chain

Deliberate deviation from the house order (`../docs/signal-chain-conventions.md`): Corgan's documented chain
ran the drives and **modulation in front of the amp** (Distortion+ → Muff → Phase 90 → Electric Mistress →
amp), so those are pre-amp here. The **Mu-Tron Bi-Phase and reverb sit post-Amp+Cab** — on the record the
Bi-Phase was a studio-side insert ("we run everything through it"), so post-amp is the faithful spot.
Everything is **mono** — Corgan disliked stereo guitar and tracked mono.

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Drive | `Top Secret OD` | Gain ~3.0 (range 2.5–4.0), Level high ~8 (two knobs only — **no Tone**; 0.0–10.0. Param set confirmed on unit) | 1A | DOD 250 ≈ MXR Distortion+; **off** by default; lead boost **into** the fuzz. Set **Level by the volume-jump you want over Wall Rhythm** (high — ~8 is a good start), not a fixed number. **Gain** low-moderate: the Muff already supplies the sustain, so this mostly adds mid-hump + level; go ~2.5 for a cleaner push, ~4.0 if the lead wants its own grit. No tone knob, so shape brightness **downstream** (Muff Tone / amp Treble / cab High Cut) |
| 2 | Fuzz | `Triangle Fuzz` | Sustain ~7.0 (6.5–7.5), Tone ~5.0 (toward 0.0 for the "Quiet" wall), Level ~7.0 — set by ear to drive the near-clean amp (all 0.0–10.0) | 1A | Op-Amp Big Muff stand-in — **the wall**; off by default |
| 3 | Fuzz | `Pocket Fuzz` | Drive ~7.0 (6.5–8.0), Level ~7.0 — set by ear to cut over the wall (both 0.0–10.0, **no Tone**) | 1A | Jordan Boss Tone ≈ "Secret Weapon" MSA fuzz; **off** by default; narrow/bright Cherub Rock solo color — voicing fixed, so tame shrillness downstream |
| 4 | Phaser | `Script Mod Phase` | Rate ~0.5 (near min), Mix 100%, Level 0.0 dB | 1A | MXR Phase 90; "subtle movement / artificial doubling" on leads; off by default |
| 5 | Flanger | `Courtesan Flange` | Rate ~2.0 (slow), Range ~6.5 (deep), Color ~5.0, Freeze LFO Off, Mix ~50%, Level 0.0 dB, Headroom 0.0 dB (confirmed) | 1A | EHX Electric Mistress; slow/deep Cherub Rock-style tape-flange stand-in; off by default — **Freeze LFO On** = static "Filter Matrix" cocked-flange color |
| 6 | Amp | `Brit 2203MV` | **Jack Low**, Drive ~3.0 (2.5–4.0), Bass 5.0, Mid 4.5, Treble 6.0, Presence 5.0, Master 9.0, Level to unity by ear (range -40.0 to +10.0 dB), Sag Stock, Ripple Stock, Z PrePost default, Hype Off | 1A | near-clean platform — **Low input + Master high / Drive low**; the low jack keeps the preamp clean so the fuzz does the distortion |
| 7 | Cab / IR | `4x12 1960 T75` | Mic 57 Dynamic, Position Cap Edge, Distance ~2.0 in, Low Cut 85 Hz, High Cut 10.0 kHz, Level 0.0 dB | 1A | the "Mars" 1960A 4x12; **OFF** if Powercab in speaker mode |
| 8 | Modulation | `Dual Phaser` | Speed ~0.4 Hz (slow), Depth ~60%, Feedback ~35%, LFO Shape Sine, Mix ~50%, Level 0.0 dB (confirmed) | 1A | Mu-Tron Bi-Phase (Legacy — no Agoura twin); post-amp studio swirl ("Soma"); off by default |
| 9 | Reverb | `Dynamic Plate` | Decay ~1.6 sec, Predelay ~12 ms, Damping ~8.0 kHz, Motion Rate 0.0, Motion Range 0.0 (static plate), Mix ~8%, Low Freq 200 Hz, Low Gain 0.0 dB, Low Cut 200 Hz, High Cut ~7.0 kHz, Level 0.0 dB, Trails Off | 1A | subtle plate glue — this record is dry by design; keep Mix low and the tail static/smooth so it sits behind the fuzz |

**Noise gate:** the **Input 1 block's built-in gate** (Inst 1 Gate ON, Threshold ~-54 dB, Decay ~120 ms) —
essential with a high-sustain fuzz. (Gate **Decay is ms, range 0–1000 ms**, not a 0–10 scale.) Kept in the
Input block to save a chain slot and a footswitch.

### A note on units (so they match the Helix UI)

- `Triangle Fuzz` (Big Muff) exposes **Sustain / Tone / Level**, all **0.0–10.0** (confirmed). Tone is a scoop
  control — lower is darker/thicker, higher is brighter/more cut, with the mid-scoop notch near the middle. For
  the darker **"Quiet"** wall, drop Tone toward **0.0**.
- The one-knob mod models read their sweep on **0.0–10.0**, not Hz: `Script Mod Phase` exposes **Rate** (0–10),
  **Mix** (%), **Level** (dB, range -60.0 to +6.0) — no Headroom.
- `Courtesan Flange` (EHX Electric Mistress) params (confirmed on unit): **Rate**, **Range**, and **Color** —
  all **0.0–10.0**, mirroring the Mistress's three knobs (**Color** = Filter-Matrix intensity / metallic
  character) — plus a **Freeze LFO** toggle (Off/On; On holds the sweep for a static cocked-flange), **Mix**
  (0–100%), **Level** (dB, -60.0 to +6.0), and **Headroom** (dB). Deepest flange sits near **Mix ~50%** (both
  signals present for the comb filter); pushed toward 100% it thins toward vibrato.
- `Dual Phaser` (Mu-Tron Bi-Phase, **Legacy**) params (confirmed on unit): **Speed** in **Hz (0.0–15.0)** —
  not a 0–10 knob — **Depth**, **Feedback**, and **Mix** all in **% (0–100)**, an **LFO Shape** toggle
  (**Sine** / Square; Sine is the smooth studio sweep), and **Level** (dB, -60.0 to +6.0). This is the one
  Legacy model in the chain — the Bi-Phase has no Agoura/current equivalent.
- `Dynamic Plate` params (confirmed on unit): **Decay** in **seconds** (0.0–45.0 / Infinite) — the gate's
  Decay is ms, same word, different scale — **Predelay** (0–100 ms), **Damping** (500 Hz–20.0 kHz),
  **Motion Rate** and **Motion Range** (both 0.0–10.0 — the plate-modulation "dynamic" part; keep both **0.0**
  for a static EMT-style plate), **Mix** (%), a low shelf via **Low Freq** (20–500 Hz) + **Low Gain**
  (-15.0 to +3.0 dB), **Low Cut**
  (Off / 20 Hz–1.0 kHz), **High Cut** (1.0 kHz–20.0 kHz / Off), **Level** (dB, -60.0 to +6.0), and **Trails**
  (Off/On).
- `Top Secret OD` (confirmed on unit): **two** knobs only — **Gain** and **Level** (0.0–10.0), **no Tone** —
  matching the real DOD 250 / MXR Distortion+. Its voicing is fixed, so brightness is shaped downstream.
- `Pocket Fuzz` (confirmed on unit): **two** knobs — **Drive** and **Level** (0.0–10.0), no tone control, so
  its narrow/bright voicing is fixed and shaped downstream.
- `Brit 2203MV` (JCM800 2203) params (confirmed on unit): a **Jack** input selector (**Low** / High — Low is
  the padded low-gain input, used here to keep the preamp clean); **Drive / Bass / Mid / Treble / Presence /
  Master** all **0.0–10.0**; **Level** (dB, range **-40.0 to +10.0**); **Sag** (reads **Stock** at midpoint,
  ±10.0 **dB**) and **Ripple** (Stock at midpoint, ±10.0); plus **Z PrePost** and **Hype**. No Bias param.

## Snapshots

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.** Block on/off is
> snapshot-controlled automatically, but **parameter values are not** — a value edited in one snapshot changes
> in all of them by default. Before dialing, enable **Snapshot Control** on the values that differ per snapshot
> (here: the amp **Level**, the reverb **Mix**, and the `Triangle Fuzz` **Tone** if you want the "Quiet"
> tone-off variant on its own snapshot). Enable by **press-and-turning** the knob, or tap the parameter →
> **Snapshot Ctrl** ON; a controlled value shows **white / in brackets** `[ ]`. Keep **Discard Edits OFF** and
> **Save the preset once** when done.

| Snapshot | What changes |
|----------|--------------|
| Today Clean | All fuzz/drive OFF — near-clean amp; optional `Courtesan Flange` low for the wide chimey "Today" / "Mayonaise" intro; dry |
| Wall Rhythm | `Triangle Fuzz` ON (Tone ~5.0), everything else OFF, dry — the layered wall of fuzz |
| Siamese Lead | `Top Secret OD` ON **into** `Triangle Fuzz` ON + `Script Mod Phase` ON (Rate min); `Pocket Fuzz` / `Dual Phaser` optional; reverb Mix up, amp Level +0.5 dB |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free — adding a `Pitch Wham` for divebombs would auto-assign its Position here |
| EXP 2 (onboard) | Volume (post-chain) for swells and clean-up (a `Volume` block's Position auto-assigns to EXP 2) |
| Control A (EX2 #1 pedal) | Lead-lift morph (delay Mix) into "Siamese Lead" |
| Control B (EX2 #1 toe switch) | `Triangle Fuzz` (Big Muff) toggle — the wall |
| Control C (EX2 #2 pedal) | Free |
| Control D (EX2 #2 toe switch) | Free |
| Snapshots | Block bypasses + amp Level + reverb Mix per the table above |
| FX Loop slot | Not used (all-internal rig) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

Set in **Helix Stadium Edit**: tap-hold a switch → **Label/Color**. Labels and LED colors store **per
preset**; colors **mirror each real pedal's enclosure** (overriding the Helix **Auto** default).

| Assign to | Block | Label (real pedal) | Scribble / short | LED color (mirrors pedal) |
|-----------|-------|--------------------|------------------|---------------------------|
| Stomp 1 | `Top Secret OD` | MXR Distortion+ | DIST+ | **Yellow** — the Distortion+'s yellow box |
| Stomp 2 | `Triangle Fuzz` | EHX Big Muff Pi | BIG MUFF | **Red** — the Muff's black/red script |
| Stomp 3 | `Script Mod Phase` | MXR Phase 90 | PHASE 90 | **Amber** — the Phase 90's orange box |
| Stomp 4 | `Courtesan Flange` | EHX Electric Mistress | MISTRESS | **White** — its chrome face |
| Stomp 5 (opt) | `Pocket Fuzz` | MSA "Secret Weapon" | SECRET | **Pink** — distinct marker for the oddball box |
| Stomp 6 (opt) | `Dual Phaser` | Mu-Tron Bi-Phase | BI-PHASE | **Purple** — Mu-Tron purple |

- Palette (standard Helix): White, Red, Dark Red, Amber, Yellow, Green, Turquoise, Blue, Dark Blue, Purple,
  Pink, Off.
- Assign each switch to the block's **Bypass**. `Dynamic Plate` stays always-on (no Stomp); the gate lives in
  the Input block.

## Dial-in notes

- **Lower the amp Drive, not the fuzz, to fix fizz.** The amp is a clean-ish loud platform; all the saturation
  is the Muff. Set the **Jack to Low** — the padded low input is what lets the Master run cranked (9.0, for
  power-tube grip) while the preamp stays clean; keep Drive low (~2.5–3.0).
- **The Op-Amp Muff is mid-scooped** — don't fight that with a mid-forward amp EQ; a slight scoop (Mid ~4.5) is
  correct here, the opposite of the Gish patch's mid-forward crunch.
- **Layering is the studio secret, not gain.** The album is 4–6 (sometimes 40+) overdubs per part, each EQ'd to
  a different frequency window. One live guitar can't literally be that, so lean on the Muff's sustain and
  scoop to *imply* the wall; for a recorded wall, double/quad-track rather than adding gain.
- **"Cherub Rock" sweep is tape flanging**, not a pedal — Butch Vig manipulated two synced reels by hand. The
  `Courtesan Flange` (slow, deep) is the closest live approximation; keep Mix moderate so it reads as movement,
  not a jet.
- **Phase 90 for leads:** *Rate all the way down* gives the "subtle movement / artificial doubling" Corgan
  described — not classic '70s swoosh.
- Lace-Sensor-style brightness (the '57-reissue "Bat Strat", Red bridge pickup for heavy parts) suits this; a
  neck/middle position flatters the clean snapshot. "Soma" is in Eb, "Mayonaise" in open D5 — tune to taste.

## Powercab setup

- **Mode:** **Flat (FRFR)**, Helix Cab block **ON** (`4x12 1960 T75`) — the cab recalls with the preset.
- **Speaker-model alternative:** Powercab **GREEN** (Greenback) with the Helix Cab block **OFF** — select by
  hand on the cab (never double-cab).

## References / sources

- [Billy Corgan's guide to the classic Pumpkins guitar sound — Loudersound](https://www.loudersound.com/features/billy-corgans-guide-to-getting-the-classic-pumpkins-guitar-sound)
- [Butch Vig reveals the "Secret Weapon" box used on Siamese Dream — Guitar.com](https://guitar.com/news/music-news/butch-vig-siamese-dream-butch-vig/)
- [PastFX revives Corgan's "Secret Weapon" (Boss-Tone-variant circuit) — GuitarPedalX](https://www.guitarpedalx.com/news/gpx-blog/pastfx-revives-and-improves-billy-corgans-siamese-dreams-secret-weapon---in-the-guise-of-the-added-features-compact-distortiion-pedal)
- [The guitar that changed Billy Corgan's life: the Bat Strat — Guitar World](https://www.guitarworld.com/artists/guitarists/the-guitar-that-changed-billy-corgans-life)
- [Recording the Smashing Pumpkins — MusicRadar](https://www.musicradar.com/news/recording-the-smashing-pumpkins)
- [Behind the Guitar Sounds of Gish & Siamese Dream — Glittercop](http://glittercop.blogspot.com/2009/10/body-and-soul-behind-guitar-sounds-of.html)
