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
| 1 | Compressor | `LA Studio Comp` | Type Compress, Peak Reduction 4.0 (→ ~5.0 on Phase Lead), Gain ~6.0 (makeup to unity — by ear), Emphasis 3.0, Mix 70% (parallel), Level 0.0 dB, Sidechain Off | 1A | sustain/bloom in front; Mix 70% = parallel comp, keeps pick attack while adding sustain; not a drive — always on; **Peak Reduction snapshot-controlled** (more sustain for solos) |
| 2 | Flanger | `Gray Flanger` | Rate ~4.0, Width 5.0, Manual 4.0, Regen 9.5 (all 0.0–10.0), Mix 100%, Level 0.0 dB, Headroom 0.0 dB | 1A | pre-amp; off by default (Unchained snapshot) |
| 3 | Phaser | `Script Mod Phase` | Rate ~2.5 (0.0–10.0), Mix 100%, Level 0.0 dB (range -60.0 to +6.0) | 1A | pre-amp; after flanger; off by default |
| 4 | Overdrive / boost | `Minotaur` | Gain 4.0, Tone 5.3, Level 6.0 (all 0.0–10.0 — confirmed on unit; only three knobs, no Mix) | 1A | **solo boost** — a non-EVH practical add (like the comp/gate); pushes the dimed Plexi into thicker saturation + sustain for leads; **ON only in Phase Lead** snapshot; low Gain / mid-forward Tone / Level up = a mids-and-level push, not a distortion. Raise **Level toward 7–8** if you want the pedal itself to push the amp harder |
| 5 | Amp | `Brit Plexi` | Channel **Jumped**; Normal Drive 9.5, Bright Drive 9.5, Bass 6.5, Mid 7.5, Treble 6.5, Presence 5.5, Master 10.0, Level ~-12.0 dB (trim to unity; +4–5 dB on Phase Lead), Sag Stock (push above Stock for lead bloom), Ripple Stock, Z PrePost default, Hype Off | 1A | volumes cranked, mid-forward EQ; Master dimed for power-tube sag; all-on-10 is the legend (see note); **Channel + Level snapshot-controlled** |
| 6 | Cab / IR | `4x12 Greenback 25` | Mic 57 Dynamic, Position Cap Edge, Distance ~2 in, Angle 0°, Low Cut 80 Hz, High Cut 9.0 kHz, Level 0.0 dB | 1A | single cab in slot 1; slot 2 empty (No Cab); Helix Cab **ON** (Powercab Flat/FRFR); see dual-cab option |
| 7 | Delay | `Transistor Tape` | Time 150 ms, Feedback 15%, Wow/Flutter ~3.0, Mix 18% (→ ~25% on Phase Lead), Level 0.0 dB, Headroom +4.0 dB, Trails Off | 1A | post-amp = "in the loop"; clean EP-3-style slap (Headroom + cleans post-amp grit) |
| 8 | Reverb | `Dynamic Plate` | Decay 3.5 sec, Predelay 15 ms, Damping 6.0 kHz, Motion Rate 0.0, Motion Range 0.0, Mix 12%, Low Freq 204 Hz, Low Gain 0.0 dB, Low Cut 200 Hz, High Cut 6.0 kHz, Level 0.0 dB, Trails Off | 1A | EMT-140-style studio plate: Motion **0** (real plate has none), low shelf flat; subtle glue, not a wash |

**Noise gate:** handled by the **Input 1 block's built-in gate** (Inst 1 Gate ON, Threshold ~-58 dB, Decay
~100 ms) rather than a dedicated `Noise Gate` chain block — that saves a block and avoids spending a footswitch
on it. EVH ran no gate; this is a practical add for the high-gain front end, so leaving it in the always-on
Input block (not the chain) is the tidiest home for it.

### A note on units (so they match the Helix UI)

- **Time** (delay) shows in **ms** (press the knob to toggle to note values).
- The vintage one-knob mod models read their sweep knob on a **0.0–10.0 scale**, not Hz: both the `Gray Flanger`
  **Rate** and the `Script Mod Phase` **Rate** mirror the original pedal's knob rather than exposing a
  frequency. (The generic manual table lists Rate/Speed as Hz-or-note, but per-model behavior wins.)
- `Script Mod Phase` exposes only **Rate** (0–10), **Mix** (%), and **Level** (dB, range -60.0 to +6.0) — no
  Headroom param.
- **Mix** and **Feedback** are **percentages**; the `Gray Flanger`'s **Width**, **Manual**, and **Regen** read
  on the **0.0–10.0 scale** (like its Rate); **Level** and **Headroom** are in **dB**; **Low/High Cut** are in
  **Hz**.
- `LA Studio Comp` params (confirmed on the unit): **Peak Reduction** (0–10, compression amount), **Gain**
  (0–10, makeup), **Emphasis** (0–10, sidechain high-freq tilt), **Mix** (%), **Level** (dB), a **Type**
  Compress/Limit toggle, and **Sidechain** (Off or an input). **Mix < 100%** is parallel compression — it
  blends the dry signal back in to keep pick attack while the compressed layer adds sustain.
- `Minotaur` (Klon Centaur) params (confirmed on the unit): exactly three knobs — **Gain**, **Tone**, and
  **Level** — all on the **0.0–10.0** scale. There is **no Mix** and no separate dB output; **Level** is the
  0–10 output knob. Used here as a clean-ish boost: **low Gain, mid-forward Tone, Level up** so it lifts
  mids/level and pushes the amp rather than adding its own distortion. **Gain** carries the teal
  snapshot-control marker on the unit, so it can differ per snapshot if wanted.
- `Transistor Tape` params (confirmed on the unit): **Time** (ms; tap the clock icon to toggle note values),
  **Feedback** (%), **Wow/Flutter** on a **0–10** scale, **Mix** (%), **Level** (dB), **Headroom** (dB), and
  **Trails** (Off/On). **Headroom** matters here: positive values clean up the grit a delay picks up **after a
  high-gain amp**, negative adds grit — since this slap sits post-amp, it's set **+4.0 dB** to keep the repeats
  clean (0.0 would behave like the original pedal and let some grit through).
- **The two Decay knobs use different units:** the **Input 1 gate's Decay** is in **ms (range 0–1000 ms)** — set
  to ~100 ms here for a snug-but-natural close — while the `Dynamic Plate` reverb **Decay** is in **seconds**
  (e.g., 3.5 sec). The earlier draft's "2.0 s" had the right unit after all.
- `Dynamic Plate` params (confirmed on the unit): **Decay** (sec), **Predelay** (ms), **Damping** (kHz),
  **Motion Rate** and **Motion Range** on a **0–10** scale (plate modulation — the "dynamic" part; a real EMT
  plate has none, so both are set to **0** here), **Mix** (%), a low shelf via **Low Freq** (Hz) + **Low Gain**
  (dB, left **flat at 0.0**), **Low Cut** and **High Cut** (Hz/kHz), **Level** (dB), and **Trails** (Off/On).
- Cab block params (confirmed on the unit): **Mic** (e.g., 57 Dynamic), **Position** (e.g., Cap Edge),
  **Distance** in **inches** (e.g., 1.00"), **Angle** is a **0° / 45°** toggle, **Low Cut** and **High Cut** in
  **Hz** (or **Off**), **Level** in **dB**. The block has **two cab slots** (slot 2 is **No Cab** here), with
  **Pan** and **Delay** (ms) for blending and phase-aligning a second cab.
- Agoura `Brit Plexi` params (confirmed on the unit): **Drive, Bass, Mid, Treble, Presence, Master** are
  **0.0–10.0**. In **Jumped**, the drive splits into **Normal Drive** + **Bright Drive** (Normal/Bright channels
  show a single **Drive**). **Level** is in **dB** (e.g., -10.0). **Sag** and **Ripple** are selectors whose
  default value reads **Stock** (not a plain 0–10 slider). **Z PrePost** is 0–10; **Hype** is **Off** or a value.
  This model exposes **no Bias / Bias X / Hum** param.

## Snapshots

The amp **Channel** is wired to snapshots so you can A/B the Super Lead's three voicings without re-patching.

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.** Block on/off is
> snapshot-controlled automatically, but **parameter values are not** — by default they're global, so editing a
> value in one snapshot changes it in *all* of them. Before dialing the snapshots, enable **Snapshot Control**
> on every value that differs per snapshot — here that's the amp **Channel**, the **Drive/gain**, the amp
> **Level**, the comp **Peak Reduction**, and the delay **Mix** (block on/off — including the `Minotaur`
> boost — is snapshot-controlled automatically). Enable it by **press-and-turning** the parameter's knob, or tapping the
> parameter → **Snapshot Ctrl** toggle ON. A snapshot-controlled value shows **white / in brackets** `[ ]`. Keep
> **Discard Edits OFF** (white snapshot-camera outline) and **Save the preset once** when finished; you don't
> save snapshots individually.

| Snapshot | What changes |
|----------|--------------|
| Brown Rhythm | Amp **Channel** = Jumped; `Minotaur` boost **OFF**, Flanger OFF, Phaser OFF; amp Level base (trim), comp Peak Reduction 4.0; delay Mix 12%; gate snug — tight chugging rhythm |
| Phase Lead | **The solo "ride."** Amp **Channel** = Jumped; `Minotaur` boost **ON** (the oomph); amp **Level +4–5 dB** (the loudness ride — sits on top of the band); comp **Peak Reduction ~5.0** + push amp **Sag above Stock** (sustain); `Script Mod Phase` ON; delay Mix ~25%. Optional alt: Bright channel if a solo needs more treble cut in a dense mix |
| Unchained | Amp **Channel** = Jumped; `Minotaur` boost **OFF**; `Gray Flanger` ON (phaser OFF); delay Mix 18% — the Unchained intro swirl |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free — a Wah or `Pitch Wham` Position would auto-assign here |
| EXP 2 (onboard) | Volume (post-chain) for swells and overall level (a `Volume` block's Position auto-assigns to EXP 2) |
| Control A (EX2 #1 pedal) | Continuous solo-volume morph (`Minotaur` Level or amp Level) to ride the lead boost by foot instead of by snapshot |
| Control B (EX2 #1 toe switch) | `Minotaur` toggle |
| Control C (EX2 #2 pedal) | Free |
| Control D (EX2 #2 toe switch) | Free |
| Snapshots | Amp **Channel** (Jumped/Bright), plus the per-snapshot block bypasses above |
| FX Loop slot | Not used (all-internal rig; no ISP Decimator II present) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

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
| Stomp 4 | `Minotaur` | Solo Boost (Klon) | SOLO / BOOST | **Yellow** — mirrors the Klon Centaur's gold enclosure (use **Amber** if Yellow reads too green) |

- Color names are from the standard Helix LED palette (White, Red, Dark Red, Amber, Yellow, Green, Turquoise,
  Blue, Dark Blue, Purple, Pink, Off). The local manual confirms the **Label/Color** picker and the **Auto**/**Off**
  options but doesn't list the swatches — pick the closest on the unit.
- Exact matches don't all exist: the Phase 90's **orange → Amber** is spot-on; the M-117's **gray → White** is
  the nearest the palette offers; the EP-3 is **black**, so **Off** mirrors it literally but leaves no lit ring —
  use **Amber** (warm/tape feel) if you'd rather see the switch.
- Assign each switch to the block's **Bypass** (tap-hold the Stomp → Quick Stomp Assign, or Learn Bypass).
- `LA Studio Comp` (sustain bed) and `Dynamic Plate` (studio plate) aren't EVH pedals and stay **always-on** —
  no Stomp switch. The noise gate lives in the Input block, not the chain. The `Minotaur` is *also* not an EVH
  pedal, but unlike those it **does** get a Stomp (Stomp 4) because it's a footswitchable solo boost — handy if
  you want to kick the lead boost without changing snapshots. So four Stomp switches: the three real EVH pedals
  plus the solo boost.
- Scribble strips (Stadium XL) show the short form; non-XL Stadium shows these on the **Home → Play** screen.

## Dial-in notes

- **Crank the volumes, dial the EQ — don't nail everything to 10.** The Super Lead is a non-master amp, so the
  authentic move is **cranked channel volumes** (Normal/Bright Drive ~9.5) plus a **dimed Master** (10.0) for
  power-tube sag; **Level** (dB) trims the hot output to unity. The EQ is set **mid-forward** (Mid 7.5, Bass/
  Treble ~6.5, Presence 5.5) because the brown sound is midrange-rich, not scooped or bright.
- **"Everything on 10" is the legend, not the target.** It's the most-repeated claim and EVH said it, but he was
  a documented misdirector (the Variac "melt the tubes" story was deliberate misinformation), the exact EQ was
  never verified, and a digital model has **no Variac** — so literal all-10 (especially Treble + Presence) turns
  ice-picky without the power-supply sag that tamed it on the real rig. Use all-10 as a reference point to push
  toward, then back off by ear. **Sag/Ripple** stay at **Stock** and this model has no Bias, so the droop comes
  from the dimed power stage. (A separate secondhand account claims Presence/Mid near 0 with only Bass high —
  also unverified.)
- Bridge humbucker, guitar volume up; back the guitar volume off to clean up — the Plexi model should clean
  up with the knob, which is core to the EVH touch.
- **The solo "ride" — two separate levers (this is the important one).** A lead that *kicks up and rides over
  the band* is really two things, and on this rig they live in different places:
  1. **Oomph — saturation, sustain, thickness:** the front `Minotaur` boost (Gain 4.0, Tone 5.3, Level 6.0)
     pushes the dimed Plexi into thicker, more saturated, more sustaining territory. This is what makes the
     solo *fat*. Push its **Level toward 7–8** for more front-end drive.
  2. **Loudness — sitting on top of the mix:** a **dimed non-master Plexi is already clipping flat-out**, so
     pushing the front harder makes it *thicker but not louder*. The actual volume lift has to come **after the
     amp** — bump the amp **Level +4–5 dB** in the Phase Lead snapshot (it's snapshot-controlled). This is what
     makes the solo *step forward*. Don't try to get "louder" by adding amp Drive — that just adds mush at the
     same volume.
  Stack a little more **comp Peak Reduction (~5.0)** and **Sag above Stock** on top for sustain that hangs.
- **Boost swap:** `Minotaur` (Klon) is the fat, smooth default. For a tighter low end and a harder mid-bump,
  swap in `Scream 808` (TS808) — both are in the catalog. Keep Gain low and Level up either way; the goal is
  to push the amp, not to hear the pedal distort. (The `Scream 808`'s own knobs — Drive/Tone/Level — differ
  from the Minotaur's; confirm on the unit if you swap.)
- **Sustain / the "loud-room" bloom:** the held-note bloom comes from *compression + Sag*, not added gain — the
  front `LA Studio Comp` plus a higher amp **Sag** emulate how a cranked, loud Marshall holds every note. Keep
  the comp gentle (a few dB of reduction; too much pumps). For the held-note *feedback* trick, add a
  `Feedbacker` (Dynamics, Poly) on a footswitch — a model can't reproduce real loud-cab feedback, so that's the
  closest substitute.
- Slapback should be felt, not heard as a distinct repeat — keep **Mix** low and **Feedback** low. Research puts
  the EP-3 slapback near **~150 ms**, used for thickening rather than a prominent echo.
- **Reverb is an EMT 140 plate, not a spring.** EVH's board had no reverb — the album ambience came from an
  EMT 140 plate added at the console by the engineers (Templeman/Landee). The `Dynamic Plate` model is the closest
  period-correct voicing; keep it subtle (low Mix, short Predelay) so it reads as studio glue, not effect. The
  Helix `Dynamic Plate` is a Line 6 Original voicing — there's no literal EMT capture in the catalog — but it's a plate,
  which is what matters here. For a strict live-rig sound, bypass it entirely.
- **Dual-cab option (studio authenticity):** the VH I studio tone blended Greenback 4x12s with a brighter
  **JBL D-120F**-loaded cab. A Helix Cab block holds two cab models, so you can pair `4x12 Greenback 25` with
  a brighter `4x12 Brit V30` (or `4x12 1960 T75`) in the **same** block to approximate that spread. Load the
  bright cab into the block's **second slot** (currently No Cab), then use **Pan** and the per-cab **Delay** (ms)
  to blend the two and phase-align them. (There is no JBL cab in the Stadium catalog — V30/T75 is the closest
  bright partner.) Still one cab block, so no double-cab rule violation.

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
