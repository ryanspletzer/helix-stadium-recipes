---
name: EVH Brown Sound
artist: Eddie Van Halen
songs:
  - Van Halen (1978) — Runnin' with the Devil / Ain't Talkin' 'bout Love
  - Unchained (Fair Warning, 1981)
genre: hard rock
amp: Brit Plexi
cab: 4x12 Greenback 25 (Helix Cab block ON; Powercab in Flat/FRFR)
based_on: Variac'd Marshall Super Lead 100 "Plexi" (dimed), MXR Phase 90 (script), MXR M-117 Flanger, Echoplex EP-3, EMT 140 plate (studio reverb)
dsp_paths: 1
snapshots:
  - Brown Rhythm
  - Phase Lead
  - Unchained
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - example
  - eddie-van-halen
  - plexi
---

# EVH Brown Sound

Early-Van-Halen "brown sound": a cranked, Variac'd Super Lead 100 "Plexi" into Greenback-loaded 4x12s, with
EVH's modulation **in front** of the amp and a clean slapback echo sitting **post-amp (in the loop)** so
repeats stay articulate. Built as one preset with three snapshots covering rhythm and two lead flavors.

> [!NOTE]
> `status: draft` — model names and **units** are verified against the Stadium manual + models list, but the
> numeric values are starting points. Dial to taste on the unit and update this file with what you land on.

## Amp model — Agoura `Brit Plexi` (not the legacy `Brit Plexi Brt`)

This preset uses the **Agoura** `Brit Plexi` (Marshall Super Lead 100), which bakes the **Normal, Bright, and
Jumped** channels into one model selectable with the **Channel** parameter. Per the manual, **Channel** "can be
freely changed with the knob, from an assigned Stomp switch, or **via snapshots**" — so the three snapshots
below each set their own channel.

> The earlier draft used `Brit Plexi Brt`, which is the **legacy** (HX) model of the Super Lead's *Bright*
> channel only. "Bright" is **not** a clean channel — a Super Lead has no clean channel; it is simply the
> brighter of the amp's two cranked inputs. The Agoura model supersedes it and adds Jumped.

## Signal chain

Deliberate deviation from the house convention (`../docs/signal-chain-conventions.md`): EVH ran his
**flanger and phaser in front of the amp** (live-rig order was Flanger → Phase 90), so they're pre-amp here.
The **echo and reverb stay post-Amp+Cab** to simulate effects-loop placement and keep the slapback clean —
which also matches EVH's studio "slave" rig, where the Echoplex processed the already-saturated signal.

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Noise Gate | `Noise Gate` | Threshold -58 dB, Decay ~100 ms (range 0–1000 ms) | 1A | tame the high-gain front end; EVH used no gate — practical add |
| 2 | Flanger | `Gray Flanger` | Rate ~0.45 Hz, Width 50%, Manual 40%, Regen 95%, Mix 100%, Level 0.0 dB, Headroom 0.0 dB | 1A | pre-amp; first in chain; off by default (Unchained snapshot) |
| 3 | Phaser | `Script Mod Phase` | Speed ~0.4 Hz, Mix 100%, Headroom 0.0 dB | 1A | pre-amp; after flanger; off by default |
| 4 | Amp | `Brit Plexi` | Channel **Jumped**; Drive 8.0, Bass 6.0, Mid 6.0, Treble 7.0, Presence 6.0, Master 9.0, Sag 8.0, Bias 6.0, Level 5.0 | 1A | the brown sound lives in Master + Sag; **Channel** is snapshot-controlled |
| 5 | Cab / IR | `4x12 Greenback 25` | Mic 57 Dynamic, Distance ~2 in, Low Cut 80 Hz, High Cut 9.0 kHz, Level 0.0 dB | 1A | Helix Cab **ON** (Powercab is Flat/FRFR); see dual-cab option below |
| 6 | Delay | `Transistor Tape` | Time ~150 ms, Feedback 15%, Mix 18%, Wow/Flutter ~3.0, Headroom 0.0 dB | 1A | post-amp = "in the loop"; clean EP-3-style slap |
| 7 | Reverb | `Plate` | Decay ~3.5, Predelay 15 ms, Mix 12%, High Cut 6.0 kHz | 1A | EMT-140-style studio plate (see note); subtle glue, not a wash |

### A note on units (so they match the Helix UI)

- **Rate / Speed** (flanger, phaser) and **Time** (delay) show in **Hz** and **ms** respectively; press the
  knob to toggle to note values. The flanger Rate is intentionally left in **Hz** so the Unchained sweep
  stays tempo-independent.
- **Mix**, **Width**, **Manual**, **Regen**, **Feedback** are **percentages**; **Level** and **Headroom** are
  in **dB**; **Low/High Cut** are in **Hz**.
- **Heads-up on the two Decay knobs:** the Noise Gate **Decay** displays in **ms (range 0–1000 ms)** — so the
  earlier draft's "75 ms" had the right units; it's set to ~100 ms here for a snug-but-natural close. The
  `Plate` reverb **Decay** readout still needs confirming on the unit (the local manual describes it only
  qualitatively, and it is *not* the same ms scale as the gate).
- Amp knobs (Drive, Bass, Mid, Treble, Presence, Master, Sag, Bias, Level) are the familiar **0.0–10.0**
  scale. The Agoura model also exposes **Hype**, **Bias X**, **Hum**, **Ripple**, and **Z PrePost** if you want to
  fine-tune feel — all 0–10.

## Snapshots

The amp **Channel** is wired to snapshots so you can A/B the Super Lead's three voicings without re-patching.

| Snapshot | What changes |
|----------|--------------|
| Brown Rhythm | Amp **Channel** = Jumped; Flanger OFF, Phaser OFF; delay Mix 12%; gate snug — tight chugging rhythm |
| Phase Lead | Amp **Channel** = Bright; `Script Mod Phase` ON; delay Mix 22%; amp Level +1 for a small bump |
| Unchained | Amp **Channel** = Jumped; `Gray Flanger` ON (phaser OFF); delay Mix 18% — the Unchained intro swirl |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 | Volume (post-chain) for swells and overall level |
| EXP 2 | Unassigned — reserve for a delay-mix or amp-gain morph if wanted |
| Snapshots | Amp **Channel** (Jumped/Bright), plus the per-snapshot block bypasses above |
| FX Loop slot | Not used (all-internal rig; no ISP Decimator II present) |

## Footswitch labels (Stomp mode)

Label the Stomp switches with the **real pedals** EVH used, so the live layout reads like his board. Set these
in the macOS **Helix Stadium Edit** app: right-click the switch in **Command Center → Stomp A/B → Label/Color**
(or tap-hold the switch → **Label/Color**). Labels and LED colors store **per preset**. Only Stomp A/B
switches can be custom-labeled.

LED ring colors are set to **mirror each real pedal's enclosure** (overriding the Helix **Auto** default, which
would make all three blue/green by block type).

| Assign to | Block | Label (real pedal) | Scribble / short | LED color (mirrors pedal) |
|-----------|-------|--------------------|------------------|---------------------------|
| Stomp 1 | `Script Mod Phase` | MXR Phase 90 | PHASE 90 | **Amber** — the Phase 90's orange box |
| Stomp 2 | `Gray Flanger` | MXR Flanger (M-117) | FLANGER | **White** — closest to the M-117's gray/silver |
| Stomp 3 | `Transistor Tape` | Echoplex EP-3 | ECHOPLEX | **Off** (mirrors its black chassis) — or **Amber** if you want a visible indicator |

- Color names are from the standard Helix LED palette (White, Red, Dark Red, Amber, Yellow, Green, Turquoise,
  Blue, Dark Blue, Purple, Pink, Off). The local manual confirms the **Label/Color** picker and the **Auto**/**Off**
  options but doesn't list the swatches — pick the closest on the unit.
- Exact matches don't all exist: the Phase 90's **orange → Amber** is spot-on; the M-117's **gray → White** is
  the nearest the palette offers; the EP-3 is **black**, so **Off** mirrors it literally but leaves no lit ring —
  use **Amber** (warm/tape feel) if you'd rather see the switch.
- Assign each switch to the block's **Bypass** (tap-hold the Stomp → Quick Stomp Assign, or Learn Bypass).
- `Noise Gate` and `Plate` aren't EVH pedals (practical gate; studio plate), so leave them off the Stomp
  row or label them generically — they're handled per snapshot, not as live stomps.
- Scribble strips (Stadium XL) show the short form; non-XL Stadium shows these on the **Home → Play** screen.

## Dial-in notes

- **The documented EVH approach is to dime everything.** Period interviews and tech accounts have the Super
  Lead's Volume I, Volume II, Bass, Mid, Treble, and Presence all near max; the **Variac** (≈89–90 V) is what
  "browned" it — starving the power supply for early breakup and sag at lower volume, *not* extreme preamp
  gain. Emulate that with **high Master + high Sag** on the model rather than maxing Drive. The values above
  are a tamer starting point; push them toward dimed and lean on Sag/Bias for the feel.
- Bridge humbucker, guitar volume up; back the guitar volume off to clean up — the Plexi model should clean
  up with the knob, which is core to the EVH touch.
- Slapback should be felt, not heard as a distinct repeat — keep **Mix** low and **Feedback** low. Research puts
  the EP-3 slapback near **~150 ms**, used for thickening rather than a prominent echo.
- **Reverb is an EMT 140 plate, not a spring.** EVH's board had no reverb — the album ambience came from an
  EMT 140 plate added at the console by the engineers (Templeman/Landee). The `Plate` model is the closest
  period-correct voicing; keep it subtle (low Mix, short Predelay) so it reads as studio glue, not effect. The
  Helix `Plate` is a Line 6 Original voicing — there's no literal EMT capture in the catalog — but it's a plate,
  which is what matters here. For a strict live-rig sound, bypass it entirely.
- **Dual-cab option (studio authenticity):** the VH I studio tone blended Greenback 4x12s with a brighter
  **JBL D-120F**-loaded cab. A Helix Cab block holds two cab models, so you can pair `4x12 Greenback 25` with
  a brighter `4x12 Brit V30` (or `4x12 1960 T75`) in the **same** block to approximate that spread. (There is
  no JBL cab in the Stadium catalog — V30/T75 is the closest bright partner.) Still one cab block, so no
  double-cab rule violation.

## Powercab setup

Default until the **Expand D10** ships (Helix can't recall a Powercab speaker model without it):

- **Mode:** **Flat (FRFR)** — select a Flat/FRFR Powercab preset by hand.
- **Helix Cab block:** **ON** (block #5, `4x12 Greenback 25`) — the Helix supplies the cab. Never double-cab.
- **Alternative (Powercab speaker modeling):** if you prefer the Powercab to supply the cab, set it to the
  **BROWN** speaker model and turn the Helix Cab block **OFF**. This becomes more attractive once the D10
  lands and the Helix can switch the Powercab model per preset.

## References / sources

- [The Gear Used by Eddie Van Halen on Van Halen I — Guitar.com](https://guitar.com/features/artist-rigs/the-gear-used-by-eddie-van-halen-on-van-halen-i/)
- [Edward Van Halen's "Brown Sound" — Legendary Tones](https://legendarytones.com/edward-van-halen-brown-sound/)
- [Signal to Noise: The Brown Sound — Premier Guitar](https://www.premierguitar.com/signal-to-noise-the-brown-sound)
- [The Final Word on EVH's VH I Setup (Rudy Leiren tech account) — Van Halen News Desk](https://www.vhnd.com/2010/07/30/the-final-word-on-evh%E2%80%99s-vhi-setup/)
- [How He Created His Signature Sound Using MXR's Phase 90 and Flanger — Van Halen News Desk](https://www.vhnd.com/2014/09/29/eddie-van-halen-signature-sound-mxrs-phase-90-flanger-pedals/)
- [40 Years Ago: How Van Halen's "Unchained" Used Two Secret Weapons — Ultimate Classic Rock](https://ultimateclassicrock.com/van-halen-unchained/)
- [Eddie Van Halen's 1967/68 Marshall 1959 Super Lead — Ground Guitar](https://www.groundguitar.com/eddie-van-halen-guitars-and-gear/eddie-van-halens-1967-68-marshall-1959-super-lead/)
- [Eddie Van Halen's Echoplex EP-3 — Ground Guitar](https://www.groundguitar.com/eddie-van-halen-guitars-and-gear/eddie-van-halens-echoplex-ep-3/)
