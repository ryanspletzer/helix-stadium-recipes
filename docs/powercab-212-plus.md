# Powercab 212 Plus — monitoring reference

How the Powercab 212 Plus pairs with the Helix Stadium, and the one rule that changes every recipe.
Sourced from the Line 6 Powercab Plus product page and Pilot's Guide, and the Line 6 Knowledge Base.

## What it is

A powered **2×12" coaxial** guitar speaker system (stereo-capable).
It can act as a transparent full-range monitor **or** apply its own cabinet voicing, depending on mode.

## What is an impulse response (IR)?

An **impulse response** is a digital fingerprint of a *specific mic'd speaker cabinet in a room* —
captured by sending a test signal through a real cab + microphone and reducing the result to a short audio file.
Played back (convolved) with your guitar signal, it sounds as if you played through that exact cab + mic + placement.
It's how modelers produce realistic "miked cab" tones.

Two things follow for this rig:

- The Helix's **Cab blocks are essentially dynamic IRs** (pick cab + mic + distance and it computes the response);
  the Helix also has a separate **IR block** for loading third-party WAV IRs.
- The **Powercab can also load IRs** (its IR mode, via Powercab Edit).
  So *both ends of the rig can do cab modeling and IRs* — the only question is **which one** does it (never both).

## Three modes

- **Flat (FRFR)** — full-range flat response; a neutral reference monitor.
- **Speaker Modeling** — applies one of **12 onboard speaker models** (cabinet/speaker emulations).
- **IR** — plays a user impulse response loaded via the **Powercab Edit** desktop app.

The **12 onboard speaker models** are: VINTAGE, GREEN, CREAM, JARVIS, BAYOU, ESSEX, DINO, LECTO, HERALD, BROWN, SHADE,
JETSON (plus an **HF OFF** option that bypasses the compression driver for a rawer cone sound).
The base Powercab 112 has only 6; the **Plus** units have all 12.

## Presets and IRs

- **128 user preset locations.**
  Each preset stores a complete speaker tone: the mode (Flat / Speaker / IR) and its settings.
  IRs live **inside** presets — there isn't a separate IR-slot pool.
- IRs are loaded and managed with **Powercab Edit** over USB.

## Connecting to the Helix Stadium (no L6 LINK today)

- **Input:** a combo **XLR / 1/4" TRS** jack (balanced, line level).
  Run the Helix output to it with a balanced cable.
- **The cable doesn't limit your tone.**
  Cab/IR modeling is DSP done *inside* the Helix or the Powercab, before the signal reaches the cable;
  a plain analog 1/4"/XLR cable carries it at full quality.
  Without the Expand D10 you lose only digital *recall* (auto speaker-model switching) — **not** audio quality,
  and **not** access to IRs or cab modeling.
- **The cab-block coupling rule (critical):**
  - **Powercab in Speaker Modeling or IR mode → turn the Helix Cab/IR block OFF.**
    The Powercab supplies the cabinet; stacking a Helix cab on top ("double-cab") smears and comb-filters the tone.
    Line 6: *"Bypassing the cabinet models in your presets and switching to Speaker Modeling mode enables you to take
    advantage of proprietary onboard speaker models."*
  - **Powercab in Flat (FRFR) mode → keep the Helix Cab/IR block ON.**
    The Powercab is transparent, so the Helix provides the full amp+cab voicing.
    Line 6: *"select Flat (FRFR) mode, and play."*

Every recipe records its `powercab_mode`, the exact `powercab_preset` to select, and the resulting `helix_cab` state.

## Reading the front-panel Signal LEDs (green / yellow / red)

The **Signal LEDs** show the overall level as it's processed through the system.
They are **separate** from the MODE button's LED ring (which shows the selected Speaker Mode) and from the VOLUME knob.
The **212 Plus has two** Signal LEDs; the 112 / 112 Plus has one.

- **Green** — an input signal is present (healthy level).
- **Yellow** — approaching the upper limit.
  This is **the sweet spot, not a warning**: per the Pilot's Guide,
  at yellow the Powercab speaker system has "the most realistic non-linear natural breakup characteristics."
  Aim to ride yellow on peaks.
- **Red** — **clipping.**
  Too hot; back it off.

**Fixing red:** the Pilot's Guide says to turn down **the source device** (your Helix output / preset level),
not the Powercab VOLUME knob.
For this repo's deliberately hot-output presets — the EVH solo boost's amp **Level +4–5 dB**,
or a cranked fuzz/boost **Level** — trim the amp block **Level (dB)** on the offending snapshot if it drives the LED
red.
Occasional red flicker on the loudest transients is usually fine; steady red means trim the source.

## Where to do the cabinet modeling — two valid options

Both ends of the rig can model the cab; pick **one** (never both — see the double-cab rule above).
This is **not** a quality difference — it's a recall / feel / workflow trade-off.

### Option A — model cabs on the board (Powercab in Flat/FRFR)

Helix Cab/IR block **ON**; Powercab in **Flat (FRFR)** as a transparent monitor.

- **Recalls automatically** — the cab is stored in the Helix preset, so it switches with the preset.
  This is the big win while there's no L6 LINK.
- Full Helix cab library + mic positions + your own loaded IRs.
- The signal you send to **FOH / recording already has the cab on it** — what you hear is what they get.
- Trade-off: a full-range monitor voicing is slightly "hi-fi" vs. a real guitar cab moving air in the room.

### Option B — model the speaker on the Powercab (Helix Cab block OFF)

Helix Cab/IR block **OFF**; Powercab in **Speaker Modeling** or **IR** mode.

- More of an **"amp in the room"** feel — a physical, speaker-voiced response.
- Offloads cab DSP from the Helix.
- Trade-offs: the speaker model is **not** stored in the Helix preset (no L6 LINK),
  so you set it by hand and it's effectively fixed across presets;
  and the Helix **direct out to FOH/recording has no cab on it** — you'd need a separate cab/IR on that feed,
  or mic the Powercab.

### Recommendation

For a **multi-preset** setup, and anytime you might record or run to FOH, **default to Option A** (FRFR + Helix cabs).
Reach for **Option B** when you want maximum in-the-room feel for one committed sound and you're monitoring only (or
you'll mic the cab).
Two-cab / parallel presets **must** be FRFR regardless — the Powercab applies only one speaker model at a time.
Each recipe in this repo states which option it assumes (via `powercab_mode` / `helix_cab`) and, for Option B,
names the exact speaker model to select by hand.

## L6 LINK — not available yet (needs the Expand D10)

> [!IMPORTANT]
> Digital control of the Powercab from the Helix Stadium is **not available yet.**
> It requires Line 6's unreleased **Expand D10** box.
> The planned path is **Helix Stadium → Cat6 (Ethernet) → Expand D10 → AES/EBU → Powercab 212 Plus**.
> There is no firmware-only path and no announced release date.

Until the D10 ships, **you select the Powercab speaker model / preset by hand on the cab.**
A Helix preset **cannot** recall a Powercab speaker preset,
so within a set you stay on whatever speaker model you dialed unless you walk over and change it.

**Implication for recipes — especially artist presets:**
the Powercab speaker model is part of the tone but lives **outside** the Helix preset and is **set manually**.
Every recipe must name the exact speaker model to select,
and you switch it on the cab whenever you move to a preset that needs a different one.
Group presets that share a speaker model so you change the cab as little as possible during a set.

Once the D10 ships, L6 LINK will enable automatic speaker-model/preset recall per Helix preset and stereo pairing of two
Powercabs — at which point the `powercab_mode` / `powercab_preset` fields in each recipe become directly actionable
rather than a manual checklist.
