---
name: Corgan Modern Clean & Trem
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Knights of Malta (2018)
  - Ramona (Cyr, 2020)
genre: alt rock
amp: Brit Plexi (dirty-clean, '69 Marshall Super Tremolo 1959T stand-in) + Essex TB30CC (clean, '60s
  Selmer stand-in)
cab: 4x12 Greenback 25 (Plexi path) + 2x12 Silver Bell (Selmer path) — FRFR, both Helix cabs ON
based_on: "Marshall '69 Super Tremolo (1959T, a Super Lead 100 with a tremolo channel) and '60s Selmer
  (undocumented model, likely Zodiac/Truvoice family, EL84 British \"between a Vox and a Marshall\") — two
  rack modules from the 2022 rig, neither of which exists as a modeled amp on Stadium"
dsp_paths: 2
snapshots:
  - Super Trem
  - Plexi Clean
  - Selmer Clean
  - Selmer Crunch
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - billy-corgan
  - smashing-pumpkins
  - modern-era
  - dual-amp
---

# Corgan Modern Clean & Trem

The clean/crunch lane of the modern-era set, covering **two** rack modules from the 2022 Rig Rundown that
have no direct Stadium equivalent: the **'69 Marshall Super Tremolo** (a Super Lead 100 with a built-in
tremolo channel) and the **'60s Selmer** (exact model undocumented, likely Zodiac/Truvoice family —
described as "between a Vox and a Marshall"). Both are approximated below with the closest available
amps, stated honestly rather than claimed as exact matches. Songs listed are **representative** modern-era
clean/crunch material, not documented per-song rig notes.

> [!NOTE]
> `status: draft` — model names verified against the local allowlist; numeric values are starting-point
> estimates. Neither the Super Tremolo's tremolo circuit nor the Selmer's exact amp exists on Stadium as a
> literal model — see the honest substitutions in the Signal chain and Dial-in notes below.

## Routing

Two parallel amp paths, summed to a **mono** output (Corgan dislikes stereo guitar), switched per snapshot
— the dual-amp architecture from `billy-corgan-mellon-collie.md`, applied here to the modern-era clean
lane. Spread the two amps across both DSPs:

- **Pre-split (shared):** `Deranged Master` (off by default) — available to push either path into a
  pushed-crunch snapshot without adding a second boost block.
- **Path 1 (Super Tremolo stand-in):** `Brit Plexi` → `4x12 Greenback 25` → `60s Bias Trem` (post-cab —
  the tremolo the Plexi model itself doesn't have).
- **Path 2 (Selmer stand-in):** `Essex TB30CC` → `2x12 Silver Bell`.
- **Shared post (after Merge → Mixer):** `Transistor Tape` → `Dynamic Plate` → Output.

Feed both paths the guitar signal in parallel; snapshots mute the path you're not using at the **Mixer**,
same technique as the Mellon Collie dual-amp preset. Because two amps + two cabs run in parallel, this
preset **must** be FRFR — both Helix Cab blocks stay ON.

## Signal chain

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Boost | `Deranged Master` | Drive 3.0, Bass 3.5, Treble 6.0, Level +2.0 dB; off by default | pre-split | Beano Boost stand-in; shared by both paths for the crunch snapshots — gentler than the high-gain presets' setting |
| 2 | Amp | `Brit Plexi` | **Channel** Normal, Drive 4.0, Bass 5.5, Mid 5.5, Treble 5.0, Presence 4.5, Master 6.0, Level -4.0 dB (starting trim; see `../docs/signal-chain-conventions.md` → Output-level normalization), Sag Stock, Ripple Stock, Z PrePost/Hype at factory default | 1A | Agoura Super Lead 100 — the closest real thing the Super Tremolo's non-trem side clones |
| 3 | Cab | `4x12 Greenback 25` | Mic `121 Ribbon`, Position Cap Edge, Angle 0°, Distance ~3.0 in, Low Cut 90 Hz, High Cut 9.0 kHz, Level 0.0 dB, Cab 2 No Cab (Pan Center / Delay 0.0 ms — unused) | 1A | period-correct '69 basketweave G12M-25; see cab alternative below |
| 4 | Tremolo | `60s Bias Trem` | Speed 3.0, Intensity 5.5, Mode Tremolo (confirm spelling — may read "Tremolog"), Level 0.0 dB | 1A | post-cab — supplies the tremolo channel the `Brit Plexi` model itself doesn't have; Vox AC-15-style valve-bias throb is the closest available circuit; `Optical Trem` is the smoother alternative |
| 5 | Amp | `Essex TB30CC` | **Channel** Normal, Drive 3.5, Bass 5.0, Treble 5.5, Master 7.0, Level -4.0 dB assumed (labels unverified — confirm on unit) | 2A | Agoura Vox AC-30CC — closest British-EL84-family voice to the undocumented Selmer |
| 6 | Cab | `2x12 Silver Bell` | Mic `121 Ribbon`, Position Cap Edge, Angle 0°, Distance ~3.0 in, Low Cut 90 Hz, High Cut 10.0 kHz, Level 0.0 dB, Cab 2 No Cab (Pan Center / Delay 0.0 ms — unused) | 2A | AC30-family Silver Bell cab |
| 7 | Delay | `Transistor Tape` | Time 380 ms, Feedback 16%, Wow/Flutter 3.0, Mix 12%, Level 0.0 dB, Headroom +2.0 dB, Trails Off | Mix | shared, post-merge; fixed ms so repeats don't depend on preset/global BPM — flip to note values + tap for tempo-synced songs |
| 8 | Reverb | `Dynamic Plate` | Decay 2.4 sec, Predelay 15 ms, Damping 9.0 kHz, Motion Rate 0.0, Motion Range 0.0, Mix 14%, Low Freq 100 Hz, Low Gain 0.0 dB, Low Cut 100 Hz, High Cut 10.0 kHz, Level 0.0 dB, Trails Off | Mix | shared, post-merge; unconfirmed estimate — reverb isn't documented in his rig |

**Important — the `Brit Plexi` model has no tremolo of its own.** Its channels are Normal/Bright/Jumped,
none of which modulate; the `60s Bias Trem` block after the cab is what supplies the Super Tremolo's
signature circuit, not the amp model.

**Cab alternative:** `4x12 1960 T75` in place of `4x12 Greenback 25` on Path 1, for rig-wide consistency
with the other three modern-era presets in this set, at the cost of period accuracy.

### A note on units (so they match the Helix UI)

- Amp **EQ knobs** are **0.0–10.0**; amp **Level** is **dB**; **Sag/Ripple** default to **Stock** (not
  swept here).
- Both amps' **Channel** selectors are snapshot-controllable.
- Tremolo **Speed**/**Depth** read on a **0–10** scale, same convention as other mod blocks in this set.
- Delay **Time** is **ms** (or note values); **Feedback**/**Mix** are **%**; **Headroom** is **dB**.
- Reverb **Decay** is **seconds**; **Predelay** is **ms**; **Mix** is **%**.
- `Deranged Master` is **confirmed** (`../docs/model-parameters.md`): **Drive/Bass/Treble** 0–10,
  **Level** dB (-60.0 to +6.0).
- `60s Bias Trem` is **confirmed** (`../docs/model-parameters.md`): **Speed** and **Intensity** 0–10,
  **Mode** Tremolo/Vibrato selector, **Level** dB (-60.0 to +6.0).
- `Essex TB30CC` labels are **not yet verified on this unit** — confirm before treating those values as
  final.

## Snapshots

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.** Block on/off is
> snapshot-controlled automatically, but **parameter values are not** — by default a value edited in one
> snapshot changes in all of them. Before dialing, enable **Snapshot Control** on the **Mixer channel
> levels** (the heart of muting/balancing the two paths), the delay/reverb **Mix**, and either amp's
> **Level**. Enable it by **press-and-turning** the knob, or tap the parameter → **Snapshot Ctrl** ON; a
> controlled value shows **white / in brackets** `[ ]`. Keep **Discard Edits OFF** and save the preset once
> when done.

| Snapshot | What changes |
|----------|--------------|
| Super Trem | Path 1 up at the Mixer, Path 2 muted; `60s Bias Trem` **ON** |
| Plexi Clean | Path 1 up, Path 2 muted; `60s Bias Trem` **OFF** — the Super Tremolo's non-modulated side |
| Selmer Clean | Path 2 up at the Mixer, Path 1 muted; `Deranged Master` OFF |
| Selmer Crunch | Path 2 up, Path 1 muted; `Deranged Master` **ON** — pushes the AC-30CC-family voice into crunch |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free — a Wah or `Pitch Wham` Position would auto-assign here |
| EXP 2 (onboard) | Volume (post-mix) for swells and level-matching between snapshots (a `Volume` block's Position auto-assigns to EXP 2) |
| Control A (EX2 #1 pedal) | Free — or a gentle delay-Mix swell morph |
| Control B (EX2 #1 toe switch) | `Deranged Master` toggle |
| Control C (EX2 #2 pedal) | `60s Bias Trem` **Speed** morph for a ramping tremolo effect |
| Control D (EX2 #2 toe switch) | Free |
| Snapshots | Mixer path mute/balance + tremolo/boost bypass per the table above |
| FX Loop slot | Not used (all-internal rig) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

LED colors approximate each real pedal/circuit's character — the closest swatch in the Helix palette, not
a claim of exact enclosure color (a rack tremolo circuit has no enclosure to match in the first place).

| Assign to | Block | Label | Scribble / short | LED color (approximate) |
|-----------|-------|-------|-------------------|--------------------------|
| Stomp 1 | `60s Bias Trem` | Super Tremolo circuit | TREM | **Blue** |
| Stomp 2 | `Deranged Master` | Analog Man Beano Boost | BEANO | **Amber** |
| Stomp 3 | `Transistor Tape` | Skreddy / Strymon El Capistan tape delay | TAPE ECHO | **Green** |

- `Essex TB30CC` and `Dynamic Plate` are controlled by snapshot/Mixer routing rather than a Stomp switch.

## Dial-in notes

- **Guitar / gain-staging:** Corgan's modern guitars are humbucker-output but bright/clear — the Fender BC
  signature Strat with DiMarzio BC humbuckers, or the Reverend Z-One with Railhammer "Humcutter" pickups.
  With true single-coils instead, add ~1.0 to amp **Drive** or lean harder on `Deranged Master`'s treble
  boost.
- **Level-match the two paths** at the Mixer so Selmer Clean isn't quieter than Super Trem — this is the
  single most important step in a dual-amp preset.
- **The Selmer is the least-certain amp in this whole set.** No source documents its exact model — it's
  described only as "'60s Selmer" and "between a Vox and a Marshall," which points to the Zodiac/Truvoice
  family. The `Essex TB30CC` (Vox AC-30CC) Normal channel is used here as the closest **British EL84**
  family voice on Stadium. If further research pins the Selmer down as closer to a **Treble'N'Bass** head,
  `Brit J45 Brt` (a JTM-45-style voicing) is the better substitute — try both and keep whichever reads
  closer to "between a Vox and a Marshall" on your ear.
- **Alternative Super Tremolo stand-in:** `Brit Trem Nrm` / `Brit Trem Jump` (Marshall JTM-50 — the
  tremolo-equipped plexi-era head, the Super Tremolo's closest catalog relative, and non-Agoura so it's
  cheaper on DSP). The rack preset uses it for exactly that reason; here the Agoura `Brit Plexi` stays the
  default while DSP allows.
- **The Super Tremolo's non-trem side is just a Super Lead 100** — the `Brit Plexi` Normal channel here
  intentionally sits lower-gain (Drive 4.0) than the full-crank Plexi used in other presets in this repo,
  since this lane is meant to cover clean/crunch rhythm, not the amp's dimed lead voicing.
- `60s Bias Trem`'s valve-bias throb is a **closer match in character than in circuit** — a real Super
  Tremolo's channel-2 tremolo isn't a bias-trem AC-15 clone, but it's the nearest available modulation
  depth/feel on Stadium. If it reads too choppy, `Optical Trem` gives a smoother, more even pulse.

## Powercab setup

- **Mode:** **Flat (FRFR)** — required; two parallel cabs can't be served by one Powercab speaker model.
- **Powercab preset to select:** Flat (FRFR).
- **Helix Cab block:** **both** ON — never double-cab, and there's no speaker-model alternative for an
  inherently two-cab preset.

## References / sources

- [Rig Rundown: Smashing Pumpkins / Billy Corgan — Premier Guitar](https://www.premierguitar.com/gear/rig-rundown-smashing-pumpkins-billy-corgan)
- [Rig Rundown: The Smashing Pumpkins — Mixdown Magazine](https://mixdownmag.com.au/features/rig-rundown-the-smashing-pumpkins/)
- [Reverend Billy Corgan Z-One — Premier Guitar](https://www.premierguitar.com/news/reverend-billy-corgan-z-one)
- [Railhammer Humcutter — Billy Corgan Signature Z-One Bridge](https://railhammer.com/products/humcutter/billy-corgan-signature-z-one-bridge/)
