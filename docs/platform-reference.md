# Helix Stadium XL Floor — platform reference

Verified facts for authoring recipes.
Sourced from the official manual (<https://manuals.line6.com/en/helix-stadium/live>) and models list
(<https://line6.com/helix-stadium-models/>); see `## Provenance` for what's confirmed vs. approximate.

> [!TIP]
> The full official manual is mirrored locally as Markdown under
> [`../reference/helix-stadium-manual/`](../reference/helix-stadium-manual/README.md) —
> **read it first** before guessing any platform fact.
> The mirror is git-ignored (it is Line 6's copyrighted text), so a fresh clone has none:
> create or refresh it (e.g. after a firmware revision) with `uv run --script tools/fetch-line6-manual.py`.
> Parameter meanings (`Headroom`, `Regeneration`, etc.) are defined in `effect-blocks.md`;
> exact per-model knob sets are confirmed on the unit.

## Preset format

- Presets are a **proprietary, non-text** format: **`.hsp`** (preset), **`.hss`** (setlist), **`.hsf`** (favorite).
  They cannot be authored as text — hence this repo's recipe approach.
- There is **no public tooling to generate `.hsp` files.**
  The Stadium *editor* communicates with the hardware over Wi-Fi (OSC-like protocol,
  `_stadiumserver._tcp` Bonjour service); third parties have read/written parameters programmatically,
  but no released library exists.

## Signal routing

- **Dual DSP:** Path 1 and Path 2 each run on independent DSP.
  Spread blocks across both paths for full processing headroom.
- **4 paths:** 1A / 1B (Path 1) and 2A / 2B (Path 2).
  **Up to 12 blocks per path.**
- **Parallel routing:** a **Split** block (types: **Y, A/B, Crossover, Dynamic**) splits A→B;
  a **Merge > Mixer** block rejoins B into A. Splits/merges can be chained.

## Snapshots, footswitches, controllers

- **8 snapshots per preset** — full state variations (block bypass + assigned parameters + routing).
  Use them for clean/rhythm/lead variants within one preset.
- **12 footswitches (FS1–FS12)** on the XL Floor.
- **Onboard expression pedal** (XL Floor) — drives **EXP 1 / EXP 2**; its toe switch toggles between them.
  **Wah and Pitch Wham** Position auto-assigns to **EXP 1** (bypass on the toe switch);
  **Volume/Pan** auto-assigns to **EXP 2**.
- **Two external Control jacks** (TRS): **Control A/B** and **Control C/D** — up to four external controllers (pedals,
  switches, or triggers, any combination).
- **This rig:** a **Line 6 EX2** (expression pedal + toe switch) on each jack via a TRS cable.
  The pedals arrive as **Control A** and **Control C** (Global Settings > Switches/Pedals: Tip = **EXP In**);
  the toe switches arrive as **Control B** and **Control D** (Ring = **Footswitch In**).
  Net: **three** expression pedals and **two** extra footswitches on top of the 12 onboard switches.
  Setup details: `../reference/helix-stadium-manual/external-pedal-and-switch-controller-configuration.md`.

## Model catalog

Counts below are as scraped from the models page (firmware 1.3) into
[`../reference/helix-stadium-models.md`](../reference/helix-stadium-models.md) — the authoritative, regenerable source.
Don't hand-maintain these numbers; rerun `tools/fetch-line6-models.py`.

- **Amp models: 139 listed** (135 distinct names) — 115 guitar + 23 bass + 1 mic preamp.
  Four amps (EV Panama Red/Blue, German Xtra Red/Blue) appear **twice**:
  once via **Agoura** (Line 6's newer high-fidelity modeling) and once via **Legacy/HX** (the previous-generation
  method), under the same name.
  So a name alone can be ambiguous between the two engines — note which list when it matters.
  Line 6 deliberately keeps the Agoura/HX boundary fuzzy,
  so any exact "Agoura count" is soft (~21 Agoura guitar + 6 Agoura bass).
  Growth: 134 at launch (1.0), +3 in 1.2, +2 in 1.3.
- **Cab models: 70 listed.**
- **User IR loader: yes.**
  Helix Stadium imports user **WAV** IRs via the desktop app (processed internally as 2048-sample, 48 kHz, 32-bit float,
  mono).
  IRs compatible with Helix/HX/POD Go also work — so third-party cab IRs are usable.
- **Effects** span the usual categories: dynamics, EQ, distortion/drive, modulation, delay, reverb, pitch/synth, filter,
  wah, volume/pan, looper.
  (Exact per-category counts not re-verified here — check the models page when a precise number matters.)

### Useful verified model names (for recipes)

> [!TIP]
> The **complete** model allowlist (every amp/cab/effect,
> with the real gear each is "Based on") is generated locally at
> [`../reference/helix-stadium-models.md`](../reference/helix-stadium-models.md) by `tools/fetch-line6-models.py`.
> `tools/check-preset.py` validates recipes against it.
> The short table below is just a quick-reference for the most-used names.

| Need | Model name (as shown on the models page) |
|------|------------------------------------------|
| Plexi / Super Lead amp | `Brit Plexi Nrm`, `Brit Plexi Brt` (Agoura + legacy) |
| 4x12 Greenback cab | `4x12 Greenback 25` |
| 4x12 V30 cab | `4x12 Brit V30` |
| Script Phase 90 | `Script Mod Phase` |
| MXR-style flanger | `Gray Flanger` |
| Tape echo | `Transistor Tape` |
| Analog (BBD) delay | `Bucket Brigade` |
| Spring reverb | `Hot Springs` |
| Plate reverb | `Dynamic Plate` |
| Noise gate | `Noise Gate` |

Always confirm a model exists in the allowlist (`reference/helix-stadium-models.md`) before committing it to a recipe;
never invent model names.
Run `tools/check-preset.py` to verify automatically.

### Verified block parameters

Use the **exact** control labels the block shows on the unit — not generic synonyms like "rate/depth/regen".
The running per-model index (confirmed sets, unit rules,
and the unverified queue) lives in [`model-parameters.md`](model-parameters.md) —
check it before flagging "confirm on unit", and record new discoveries there.

## Output / monitoring

This rig monitors through a **Powercab 212 Plus** —
see [`powercab-212-plus.md`](powercab-212-plus.md) for modes and the critical Helix-Cab-block coupling rule.

## Provenance

- **Confirmed in the manual/models page:** `.hsp`/`.hss`/`.hsf`; dual DSP; 4 paths; 12 blocks/path; split types;
  8 snapshots; 12 footswitches; 4 EXP inputs; WAV IR loader; the model names above.
- **Model counts** are machine-scraped into `reference/helix-stadium-models.json` (139 amps listed / 135 distinct,
  70 cabs at firmware 1.3) — regenerate rather than hand-edit.
  An earlier draft of this doc said "127 amps / 68 cabs";
  those were loose scaffold figures and matched neither the launch count (134 amps) nor the current page.
- **Note:** the manual shows a minor internal discrepancy on the favorite extension (`.hsf` on the export page vs.
  `.hls` in an import context).
  Effect per-category totals: see the scraped catalog.
