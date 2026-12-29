# Model parameter index

Helix Stadium **per-model parameter sets are not documented online** —
Line 6 publishes model *names* but not each block's control labels, units, or ranges,
and the manual's generic common-parameter table does **not** match every model.
So this file is the running index of parameter sets **as we discover them on the unit** (via HX Edit screenshots —
there is no USB readout), to avoid re-learning them per preset.

**Statuses:**

- ✅ **Confirmed** — verified on the unit / from an HX Edit screenshot; safe to state without hedging.
- 🟡 **Partial** — some labels/units verified, others inferred; confirm the rest before asserting.
- ⚪ **Unverified** — used in recipes with "(confirm labels on unit)"; promote once dialed in.

**Workflow:** when a recipe gets dialed in on the unit, record the actual label set here,
move the model out of the Unverified queue, and remove the "(confirm labels on unit)" flag from recipes that used it.
Recipes cite this file; `docs/platform-reference.md` points here.

## General unit rules (confirmed)

- **Gate Decay is ms (0–1000); reverb Decay is seconds** — same word, different scales.
  Delay **Time** is **ms** (press/tap the clock icon to toggle note values).
- **Mix / Feedback / Depth** are **%**; **Level** and **Headroom** are **dB** (effect Level range is typically **-60.0
  to +6.0**); **Low/High Cut** are **Hz/kHz**.
- **Vintage one-knob mod models** (Phase 90, MXR Flanger,
  etc.) read their sweep knob on a **0.0–10.0** scale mirroring the original pedal — *not* Hz —
  despite the manual's generic Rate=Hz-or-note table.
  Exception found so far: the Legacy `Dual Phaser`'s **Speed** *is* in Hz (0.0–15.0).
- **HX-era power-supply params (Sag/Hum/Ripple/Bias/Bias X):
  keep the model's factory defaults** rather than guessing "neutral" values — Line 6 tunes defaults per model,
  and wrong Bias/Bias X in particular can make an amp sound cold or spitty.
  Insert a fresh block, note the defaults, record them here.
- **Amp param sets vary per model — and by modeling era.**
  EQ knobs are 0.0–10.0 everywhere, but the Agoura pattern (`Brit Plexi`: **Level in dB**,
  **Sag/Ripple as Stock selectors**, no Bias) differs from the HX-era pattern (`Das Benzin Mega`:
  **Level as a 0–10 knob**, **Sag/Ripple/Bias/Bias X as 0–10 knobs**).
  Verify per amp; don't carry one pattern to the other.
- Delay **Headroom** (dB): positive cleans up the grit a delay picks up after a high-gain amp; negative adds grit.

## Amps

| Model | Parameters (units) | Status |
|-------|--------------------|--------|
| `Brit Plexi` (Agoura) | **Channel** Normal/Bright/Jumped; **Drive** 0–10 (Jumped splits into **Normal Drive** + **Bright Drive**; Normal/Bright show one Drive); **Bass/Mid/Treble/Presence/Master** 0–10; **Level** dB; **Sag**, **Ripple** selectors (default **Stock**); **Z PrePost** 0–10; **Hype** Off/value. No Bias / Bias X / Hum. | ✅ |
| `Das Benzin Mega` (HX-era) | **Drive / Bass / Mid / Treble / Presence / Master** 0–10; **Level** 0.0–10.0 (a knob — **not dB**, unlike Agoura amps); **Deep**, **Sag**, **Ripple**, **Bias**, **Bias X** all 0.0–10.0 knobs (no Stock selectors). Hum not observed — confirm whether present. | ✅ |
| `Brit Trem Nrm` (HX-era "Guitar" tier) | **Drive / Bass / Mid / Treble / Presence / Level / Master / Sag / Hum / Bias / Bias X**, all **0.0–10.0** knobs (Level is not dB — HX-era pattern). Note: has **Hum** but no Ripple. **Ear-note (2026-07):** the Normal channel alone reads dark/woolly — for clean/crunch use `Brit Trem Jump` instead. | ✅ |
| `Brit Trem Jump` (HX-era "Guitar" tier) | **Brt Drive**, **Nrm Drive** (abbreviated labels, unlike `Who Watt 103`'s spelled-out ones), **Bass / Mid / Treble / Level / Presence / Master / Sag / Hum / Ripple / Bias / Bias X**, all **0.0–10.0**. Has **both Hum and Ripple** — the Nrm variant has Hum only; power-supply sets vary even within one amp family. | ✅ |
| `Solid 100` (Agoura) | **Channel** Normal/Overdrive; **Normal Mode** Clean/Crunch (the SLO's Normal-channel clean/crunch switch); **Normal Bright** Off/On; **Drive / Bass / Mid / Treble / Presence / Master** 0–10; **Level** dB (-60.0 to +6.0); **Sag**, **Ripple** — **Stock ±10.0** (clarifies the "Stock selector" pattern: Stock is the center of an adjustable range); **Z PrePost** 0–10 (default **3.0**); **Hype** 0–10. | ✅ |
| `Brit 2203MV` (Agoura) | **Jack** Low/High; **Drive / Bass / Mid / Treble / Presence / Master** 0–10; **Level** dB (-40.0 to +10.0); **Sag**, **Ripple** Stock ±10.0; **Z PrePost** 0–10 (default **3.0**); **Hype** Off/0–10. Factory defaults: Jack High, Drive 7.6, Bass 7.1, Mid 6.4, Treble 4.4, Presence 3.7, Master 4.5, Level -10.0 dB. Choosing this amp auto-adds a `4x12 1960 T75` cab block (app label "4x12 1960A T75"). | ✅ |
| `Who Watt 103` (Agoura) | **Channel** Normal/Bright/Jumped; **Normal Drive** and **Bright Drive** 0–10 (both listed on Jumped; confirm whether Normal/Bright channels collapse to one Drive as on `Brit Plexi`); **Bass / Mid / Treble / Presence / Master** 0–10; **Level** dB — **-40.0 to +10.0** (a different range than `Solid 100`'s -60/+6: dB-Level ranges vary per amp); **Sag** Stock ±10.0; **Ripple** ±10.0 (presumably Stock-centered like Sag); **Z PrePost** 0–10 (default **3.0** — same default as `Solid 100`); **Hype** 0–10. | ✅ |
| Input 1 block gate | **Inst 1 Gate** On/Off; **Threshold** dB; **Decay** ms (0–1000) | ✅ |

## Cab block

| Model | Parameters (units) | Status |
|-------|--------------------|--------|
| Cab block (any model) | **Mic** selector (order on unit: 57 Dynamic, 421 Dynamic, 7 Dynamic, 906 Dynamic, 30 Dynamic, 121 Ribbon, 160 Ribbon, 4038 Ribbon, 84 Ribbon, 414 Cond, 47 Cond FET, 67 Cond; default 67 Cond); **Position** a **0.0–10.0 slider** (default 4.0), *not* named spots like "Cap Edge"; **Distance** inches; **Angle** 0°/45° toggle; **Low Cut** / **High Cut** Hz (or Off); **Level** dB. Two cab slots per block, with **Pan** and **Delay** (ms) for blending/phase-aligning a second cab. Single-cab recipe defaults: **Cab 2 = No Cab**, **Pan** Center, **Delay** 0.0 ms — Pan/Delay do nothing until a second cab model is loaded; nudge Delay by fractions of a ms to phase-align a blend. | ✅ |

## Dynamics

| Model | Parameters (units) | Status |
|-------|--------------------|--------|
| `Deluxe Comp` | **Sidechain** Off/input; **Threshold** dB (default -31.9); **Ratio** buttons **2:1 / 3:1 / 4:1 / 6:1 / 10:1 / 20:1** (default 3:1); **Attack** ms (default 27); **Release** ms (default 636); **Mix** % (default 86); **Level** dB (default +6.9); **Knee** dB (default +5.3) | ✅ |
| `LA Studio Comp` | **Peak Reduction** 0–10; **Gain** 0–10 (makeup); **Emphasis** 0–10 (sidechain HF tilt); **Mix** % (<100% = parallel compression); **Level** dB; **Type** Compress/Limit; **Sidechain** Off/input | ✅ |

## Distortion / fuzz

| Model | Parameters (units) | Status |
|-------|--------------------|--------|
| `Top Secret OD` | Exactly two knobs, both 0.0–10.0: **Gain** (default 3.5), **Level** (default 8.1). No Tone. | ✅ |
| `Deranged Master` | **Drive** 0–10; **Bass** 0–10; **Treble** 0–10; **Level** dB (-60.0 to +6.0). Treble-booster voicing — keep Bass low for the classic Rangemaster upper-mid push. | ✅ |
| `Kinky Boost` | **Drive** 0.0–10.0; **Boost** Off/On; **Bright** Off/On. **No Level param** — the output push comes from Drive, and the toggles mirror the real EP Booster's internal DIP switches. | ✅ |
| `Minotaur` | Exactly three knobs, all 0–10: **Gain**, **Tone**, **Level**. No Mix, no dB output — Level is the 0–10 output. | ✅ |
| `Triangle Fuzz` | **Sustain / Tone / Level**, all 0–10 (Tone is a scoop control — lower = darker/thicker) | ✅ |
| `Jumbo Fuzz` (Legacy) | **Drive / Bass / Mid / Treble / Output**, all **0–100%** — note **Output**, not Level, and percent, not 0–10. The Mid knob is a Line 6 addition (real Tone Benders have none). Legacy models aren't uniform: `Dual Phaser` (also Legacy) has Level in dB. | ✅ |
| `Tycoctavia Fuzz` | Exactly two knobs, both 0.0–10.0: **Fuzz**, **Level** — mirrors the real Octavia's two-knob panel. No Tone/Filter (an earlier guess), no Mix, no dB output. | ✅ |
| Other Big Muff models (`Bighorn Fuzz`, `Dark Dove Fuzz`) | Expect Sustain/Tone/Level like `Triangle Fuzz`, but not yet verified per model | 🟡 |

## Volume / Pan

| Model | Parameters (units) | Status |
|-------|--------------------|--------|
| `Volume` (app label "Volume Pedal") | **Position** % (default 100, auto-assigns to EXP 2); **Curve** Linear/Logarithmic. Nothing else. | ✅ |

## Modulation

| Model | Parameters (units) | Status |
|-------|--------------------|--------|
| `Script Mod Phase` | **Rate** 0–10; **Mix** %; **Level** dB (-60.0 to +6.0). **No Headroom param.** | ✅ |
| `60s Bias Trem` | **Speed** 0.0–10.0; **Intensity** 0.0–10.0 (not "Depth"); **Mode** selector — reported as "Tremolog"/Vibrato, confirm exact spelling of the first option (likely Tremolo; mirrors the AC-15's vib/trem switch); **Level** dB (-60.0 to +6.0). | ✅ |
| `Gray Flanger` | **Rate / Width / Manual / Regen** 0–10; **Mix** %; **Level**, **Headroom** dB; **Low/High Cut** Hz | ✅ |
| `Courtesan Flange` | **Rate / Range / Color** 0–10 (Color = Filter-Matrix intensity); **Freeze LFO** Off/On (On = static cocked-flange); **Mix** % (deepest flange ≈ 50%; → 100% thins toward vibrato); **Level** dB (-60.0 to +6.0); **Headroom** dB | ✅ |
| `Dual Phaser` (Legacy) | **Speed** Hz (0.0–15.0 — *not* 0–10); **Depth / Feedback / Mix** %; **LFO Shape** Sine/Square; **Level** dB (-60.0 to +6.0) | ✅ |

## Delay

| Model | Parameters (units) | Status |
|-------|--------------------|--------|
| `Transistor Tape` | **Time** ms, or note values from **1/1 to 1/64 including dotted and triplet variants** (toggle via the knob/clock icon); **Feedback** 0–100%; **Wow/Flutter** 0.0–10.0; **Mix** 0–100%; **Level** dB (-60.0 to +6.0); **Headroom** dB (**-12.0 to +12.0** — its own range, not the effect-Level one); **Trails** Off/On | ✅ |

## Reverb

| Model | Parameters (units) | Status |
|-------|--------------------|--------|
| `Dynamic Plate` | **Decay** 0.0–45.0 sec / Infinity; **Predelay** 0–100 ms; **Damping** 500 Hz–20.0 kHz; **Motion Rate** and **Motion Range** 0.0–10.0 (plate modulation — set both 0 for a real-EMT-style plate); **Mix** 0–100%; **Low Freq** 20–500 Hz + **Low Gain** -15.0 to +3.0 dB (low shelf — note the asymmetric range); **Low Cut** Off / 20 Hz–1.0 kHz; **High Cut** 1.0–20.0 kHz / Off; **Level** dB (-60.0 to +6.0); **Trails** Off/On | ✅ |
| `Dynamic Room` | Used with **Decay** sec, **Predelay** ms, **Mix** %, **Level** dB, **Trails** — likely mirrors `Dynamic Plate`'s fuller set; verify Damping/Motion params | 🟡 |

## Unverified queue

Models currently used in recipes with "(confirm labels on unit)" — promote each to a table above once dialed in:

- **Amps:** `Das Benzin Lead` (likely mirrors the confirmed `Das Benzin Mega` set — verify), `Essex TB30CC`,
  `US Tweedman`.
- **Drives:** `Pocket Fuzz`.
- **Modulation:** `Optical Trem`.
- **Pitch:** `Pitch Wham` (Position + Mix assumed).
