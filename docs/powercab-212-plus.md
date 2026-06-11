# Powercab 212 Plus — monitoring reference

How the Powercab 212 Plus pairs with the Helix Stadium, and the one rule that changes every recipe.
Sourced from the Line 6 Powercab Plus product page and Pilot's Guide, and the Line 6 Knowledge Base.

## What it is

A powered **2×12" coaxial** guitar speaker system (stereo-capable). It can act as a transparent
full-range monitor **or** apply its own cabinet voicing, depending on mode.

## Three modes

- **Flat (FRFR)** — full-range flat response; a neutral reference monitor.
- **Speaker Modeling** — applies one of **12 onboard speaker models** (cabinet/speaker emulations).
- **IR** — plays a user impulse response loaded via the **Powercab Edit** desktop app.

The **12 onboard speaker models** are: VINTAGE, GREEN, CREAM, JARVIS, BAYOU, ESSEX, DINO, LECTO, HERALD,
BROWN, SHADE, JETSON (plus an **HF OFF** option that bypasses the compression driver for a rawer cone
sound). The base Powercab 112 has only 6; the **Plus** units have all 12.

## Presets and IRs

- **128 user preset locations.** Each preset stores a complete speaker tone: the mode (Flat / Speaker /
  IR) and its settings. IRs live **inside** presets — there isn't a separate IR-slot pool.
- IRs are loaded and managed with **Powercab Edit** over USB.

## Connecting to the Helix Stadium (no L6 LINK today)

- **Input:** a combo **XLR / 1/4" TRS** jack (balanced, line level). Run the Helix output to it with a
  balanced cable.
- **The cab-block coupling rule (critical):**
  - **Powercab in Speaker Modeling or IR mode → turn the Helix Cab/IR block OFF.** The Powercab supplies
    the cabinet; stacking a Helix cab on top ("double-cab") smears and comb-filters the tone.
    Line 6: *"Bypassing the cabinet models in your presets and switching to Speaker Modeling mode enables
    you to take advantage of proprietary onboard speaker models."*
  - **Powercab in Flat (FRFR) mode → keep the Helix Cab/IR block ON.** The Powercab is transparent, so the
    Helix provides the full amp+cab voicing. Line 6: *"select Flat (FRFR) mode, and play."*

Every recipe records its `powercab_mode`, the exact `powercab_preset` to select, and the resulting
`helix_cab` state.

## L6 LINK — not available yet (needs the Expand D10)

> [!IMPORTANT]
> L6 LINK between the **Helix Stadium and Powercab is not available yet.** Per the Line 6 Knowledge Base,
> it **requires a separate "Expand D10" hardware box that has not been released** — there is no
> firmware-only path and no announced release date.

Until the D10 ships, **you select the Powercab preset by hand** on the unit, and a single Helix preset
effectively stays on one Powercab speaker preset for a set. Once L6 LINK is available it will enable
automatic speaker-model/preset recall per Helix preset and stereo pairing of two Powercabs — at which
point the `powercab_mode` / `powercab_preset` fields in each recipe become directly actionable.
