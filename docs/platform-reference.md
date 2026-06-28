# Helix Stadium XL Floor — platform reference

Verified facts for authoring recipes. Sourced from the official manual
(<https://manuals.line6.com/en/helix-stadium/live>) and models list
(<https://line6.com/helix-stadium-models/>); see `## Provenance` for what's confirmed vs. approximate.

> [!TIP]
> The full official manual is mirrored locally as Markdown under
> [`../reference/helix-stadium-manual/`](../reference/helix-stadium-manual/README.md) — **read it
> first** before guessing any platform fact. Refresh it (e.g. after a firmware revision) with
> `python3 tools/fetch-line6-manual.py`. Parameter meanings (`Headroom`, `Regeneration`, etc.) are
> defined in `effect-blocks.md`; exact per-model knob sets are confirmed on the unit.

## Preset format

- Presets are a **proprietary, non-text** format: **`.hsp`** (preset), **`.hss`** (setlist),
  **`.hsf`** (favorite). They cannot be authored as text — hence this repo's recipe approach.
- There is **no public tooling to generate `.hsp` files.** The Stadium *editor* communicates with the
  hardware over Wi-Fi (OSC-like protocol, `_stadiumserver._tcp` Bonjour service); third parties have
  read/written parameters programmatically, but no released library exists.

## Signal routing

- **Dual DSP:** Path 1 and Path 2 each run on independent DSP. Spread blocks across both paths for full
  processing headroom.
- **4 paths:** 1A / 1B (Path 1) and 2A / 2B (Path 2). **Up to 12 blocks per path.**
- **Parallel routing:** a **Split** block (types: **Y, A/B, Crossover, Dynamic**) splits A→B; a
  **Merge > Mixer** block rejoins B into A. Splits/merges can be chained.

## Snapshots, footswitches, controllers

- **8 snapshots per preset** — full state variations (block bypass + assigned parameters + routing).
  Use them for clean/rhythm/lead variants within one preset.
- **12 footswitches (FS1–FS12)** on the XL Floor.
- **4 external expression-pedal inputs** on the XL Floor: two stereo jacks, **Control A/B** and
  **Control C/D**. (This rig currently uses **2** expression pedals — room for 2 more.)

## Model catalog

- **Amp models: 127** — includes **Agoura** Stadium-exclusive amps (22 guitar + 6 bass) plus legacy
  guitar/bass amps. "Agoura" is Line 6's new sub-component behavioral modeling methodology.
- **Cab models: 68** — 41 guitar, 8 bass, 11 guitar+mic, 8 bass+mic.
- **User IR loader: yes.** Helix Stadium imports user **WAV** IRs via the desktop app
  (processed internally as 2048-sample, 48 kHz, 32-bit float, mono). IRs compatible with Helix/HX/POD Go
  also work — so third-party cab IRs are usable.
- **Effects** span the usual categories: dynamics, EQ, distortion/drive, modulation, delay, reverb,
  pitch/synth, filter, wah, volume/pan, looper. (Exact per-category counts not re-verified here — check the
  models page when a precise number matters.)

### Useful verified model names (for recipes)

> [!TIP]
> The **complete** model allowlist (every amp/cab/effect, with the real gear each is "Based on") is
> generated locally at [`../reference/helix-stadium-models.md`](../reference/helix-stadium-models.md)
> by `tools/fetch-line6-models.py`. `tools/check-preset.py` validates recipes against it. The short
> table below is just a quick-reference for the most-used names.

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

Always confirm a model exists in the allowlist (`reference/helix-stadium-models.md`) before committing
it to a recipe; never invent model names. Run `tools/check-preset.py` to verify automatically.

### Verified block parameters

Use the **exact** control labels the block shows on the unit — not generic synonyms like "rate/depth/regen".

- **`Gray Flanger`** (MXR M-117 model): `Rate`, `Width`, `Manual`, `Regeneration`, `Mix`, `Level`, `Headroom`.

## Output / monitoring

This rig monitors through a **Powercab 212 Plus** — see [`powercab-212-plus.md`](powercab-212-plus.md) for
modes and the critical Helix-Cab-block coupling rule.

## Provenance

- **Confirmed in the manual/models page:** `.hsp`/`.hss`/`.hsf`; dual DSP; 4 paths; 12 blocks/path; split
  types; 8 snapshots; 12 footswitches; 4 EXP inputs; 127 amps; 68 cabs; WAV IR loader; the model names above.
- **Note:** the manual shows a minor internal discrepancy on the favorite extension (`.hsf` on the export
  page vs. `.hls` in an import context). Effect per-category totals are approximate and not re-verified.
