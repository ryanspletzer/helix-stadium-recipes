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

### Practical default until L6 LINK: prefer FRFR + Helix cabs

For a setup with **multiple presets** you switch between, **Flat (FRFR) with the Helix Cab block ON is the
more practical default.** The reason is the no-L6-LINK reality: a **Helix cab block is stored in the preset**
and recalls automatically when you change presets, whereas a **Powercab speaker model is not** — you'd have
to walk over and re-dial the cab every time you change to a preset that wants a different speaker.

Use a Powercab **speaker model** when you're committed to one voicing for a whole set (or for a single
showcase tone), or once the Expand D10 / L6 LINK lands and speaker recall becomes automatic. Two-cab presets
(parallel rigs) **must** be FRFR regardless, since the Powercab can only apply one speaker model at a time.

## L6 LINK — not available yet (needs the Expand D10)

> [!IMPORTANT]
> Digital control of the Powercab from the Helix Stadium is **not available yet.** It requires Line 6's
> unreleased **Expand D10** box. The planned path is
> **Helix Stadium → Cat6 (Ethernet) → Expand D10 → AES/EBU → Powercab 212 Plus**. There is no
> firmware-only path and no announced release date.

Until the D10 ships, **you select the Powercab speaker model / preset by hand on the cab.** A Helix preset
**cannot** recall a Powercab speaker preset, so within a set you stay on whatever speaker model you dialed
unless you walk over and change it.

**Implication for recipes — especially artist presets:** the Powercab speaker model is part of the tone but
lives **outside** the Helix preset and is **set manually**. Every recipe must name the exact speaker model
to select, and you switch it on the cab whenever you move to a preset that needs a different one. Group
presets that share a speaker model so you change the cab as little as possible during a set.

Once the D10 ships, L6 LINK will enable automatic speaker-model/preset recall per Helix preset and stereo
pairing of two Powercabs — at which point the `powercab_mode` / `powercab_preset` fields in each recipe
become directly actionable rather than a manual checklist.
