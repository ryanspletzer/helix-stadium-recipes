---
name: Corgan Modern Rack
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - Solara (2018)
  - Beguiled (ATUM, 2023)
  - Silvery Sometimes (Ghosts) (2018)
  - Knights of Malta (2018)
genre: alt rock
amp: Das Benzin Mega (Grace Rhythm / Fuzz Wall) + Solid 100 (SLO Crunch / SLO Lead)
  + Who Watt 103 (Jimmy Rhythm / Power Clean) + Brit Trem Jump (Plexi Clean / Super Trem)
cab: 4x12 1960 T75 (shared across all four amps)
based_on: "The real 2022 rig itself — eight rack preamp modules sharing Mesa Strategy 500 power amps into
  one Marshall 1960 4x12 (Celestion 75s), selected by an RJM Mastermind switcher, with a shared pedalboard
  in front and time-based effects in a shared switched loop. Four of the eight modules are modeled here;
  the Selmer is deliberately omitted (see Overview)."
dsp_paths: 2
snapshots:
  - Grace Rhythm
  - Fuzz Wall
  - SLO Crunch
  - SLO Lead
  - Jimmy Rhythm
  - Power Clean
  - Plexi Clean
  - Super Trem
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - billy-corgan
  - smashing-pumpkins
  - modern-era
  - multi-amp
  - rack
---

# Corgan Modern Rack

The **gig-ready consolidation** of the modern-era set.
Corgan's real 2022 rig **is** this preset's architecture: eight rack preamp modules (Diezel VH4, Reeves Custom Jimmy,
'69 Marshall Super Tremolo, '60s Selmer, "Soul" Marshall 2203, Marshall 1959RR Super Lead, VamPower w/ fuzz mod,
plus one more) feed shared **Mesa Strategy 500** power amps into **one** Marshall 1960 4x12 (Celestion 75s),
with an **RJM Mastermind** switcher selecting the module and a shared pedalboard sitting in front,
plus time-based effects living in a shared switched loop.
Snapshot-switched amp blocks running in series, sharing one cab and one pedal set,
is the faithful Helix translation of that architecture — not a compromise version of it.

The four standalone `billy-corgan-modern-*` presets (`billy-corgan-modern-vh4.md`, `billy-corgan-modern-slo100.md`,
`billy-corgan-modern-hiwatt.md`, `billy-corgan-modern-clean-trem.md`) remain the deeper single-amp versions,
each with more headroom to explore one lane's parameters.
This preset is the switcher you'd actually bring to a gig.

**The Selmer lane is deliberately dropped.**
Helix Stadium allows a maximum of four Amp blocks per preset (`reference/helix-stadium-manual/dynamic-dsp.md`),
and this preset already spends all four on `Das Benzin Mega`, `Solid 100`, `Who Watt 103`, and `Brit Trem Jump`.
The Selmer is also the least-documented amp of the five in this set — no source pins down its exact model —
and clean duty here is already covered by the Hiwatt's Power Clean snapshot and the Plexi's Plexi Clean snapshot.
See `billy-corgan-modern-clean-trem.md` for the Selmer (`Essex TB30CC`) voice if you want it back.

Songs listed are **representative** across the four lanes (Solara/Beguiled for the high-gain and SLO lanes,
Silvery Sometimes and Knights of Malta for the Hiwatt/Plexi lanes) — not documented per-song rig notes.

> [!NOTE]
> `status: draft` — every model name below is unchanged from its already-verified source preset;
> every numeric value is copied over unchanged too.
> The SLO-100 provenance caveat, the reverb-unconfirmed flag,
> and the "confirm labels on unit" tags from the source presets all still apply here —
> see `billy-corgan-modern-slo100.md` for the fuller SLO provenance note.

## Routing

`dsp_paths: 2`.
All effect blocks are **mono** — Corgan dislikes stereo guitar,
and mono halves each effect's DSP cost (`reference/helix-stadium-manual/dynamic-dsp.md`:
"if you're only using a mono output from Stadium, there is no need to use stereo models at all in your tones").

The noise gate lives in the **Input 1 block** rather than a chain slot: Threshold ~-54 dB, Decay ~120 ms (**ms,
0–1000**).

- **Path 1A (6 blocks):** `Deranged Master` (off) → `Jumbo Fuzz` (off) → `Tycoctavia Fuzz` (off) → `Kinky Boost` (off) →
  Amp `Das Benzin Mega` → Amp `Solid 100`.
  Path 1 Output block set to **Path 2A** —
  the manual's own recommended serial-contiguous routing ("An easy way to [use both DSPs] is to set the Path 1 Output
  block to 'Path 2A' to route Path 1 into Path 2 as a contiguous, serial Path," `dynamic-dsp.md`).
- **Path 2A (8 blocks):** Amp `Who Watt 103` → Amp `Brit Trem Jump` → Cab `4x12 1960 T75` (Mic `57 Dynamic`,
  Position Cap Edge, Angle 0°, Distance ~2.0 in, Low Cut 85 Hz, High Cut 10.0 kHz) → `Volume` (EXP 2 swells —
  before the time effects so trails ring past the cut;
  vs the trem the order is audibly moot) → `60s Bias Trem` (off) → `Script Mod Phase` (off) → `Transistor Tape` →
  `Dynamic Plate`.

The four amps run in **series**, with exactly **one** unbypassed per snapshot —
series amp lanes with one active block is this repo's convention for snapshot channel-switching
(`docs/signal-chain-conventions.md`, option B, series variant).
No Mixer level games are needed; level- match the four lanes with each amp's own snapshot-controlled **Level** instead.

**One shared cab for all four amps** — exactly like the real rig, where every module hit the same 1960 T75 cabinet.
Be honest about the trade-off: the standalone Hiwatt preset's `4x12 Who Watt 100` Fane flavor and the clean-trem
preset's `4x12 Greenback 25` are both lost here in favor of rig-wide consistency.
If you want some of that character back without a second Cab block (this preset's Amp-block budget is already spent),
the manual notes a Cab block can hold **two Cab models at once** ("each Cab block can include up to two Cab models,
two Cab IRs, or one of each," `dynamic-dsp.md`) —
an optional experiment worth trying is blending `4x12 Who Watt 100` alongside the `4x12 1960 T75` in the shared Cab
block, without prescribing a blend ratio here.

## Signal chain

<!-- chain-diagram:start (generated by tools/render-recipe.py; edit the table) -->

```mermaid
flowchart TB
    subgraph g0["Path 1A"]
    direction LR
    in(["Input"])
    n1["1 · Boost<br/>Deranged Master"]:::off
    n2["2 · Fuzz<br/>Jumbo Fuzz"]:::off
    n3["3 · Octave fuzz<br/>Tycoctavia Fuzz"]:::off
    n4["4 · Boost<br/>Kinky Boost"]:::off
    n5["5 · Amp<br/>Das Benzin Mega"]:::amp
    n6["6 · Amp<br/>Solid 100"]:::amp
    in --> n1 --> n2 --> n3 --> n4 --> n5 --> n6
    end
    subgraph g1["Path 2A"]
    direction LR
    n7["7 · Amp<br/>Who Watt 103"]:::amp
    n8["8 · Amp<br/>Brit Trem Jump"]:::amp
    n9["9 · Cab<br/>4x12 1960 T75"]
    n10["10 · Volume<br/>Volume (Mono)"]
    n11["11 · Tremolo<br/>60s Bias Trem"]:::off
    n12["12 · Phaser<br/>Script Mod Phase"]:::off
    n13["13 · Delay<br/>Transistor Tape"]
    n14["14 · Reverb<br/>Dynamic Plate"]
    out(["Output"])
    n7 --> n8 --> n9 --> n10 --> n11 --> n12 --> n13 --> n14 --> out
    end
    g0 -- "output to Path 2A" --> g1
    classDef amp stroke-width:4px
    classDef off stroke-dasharray:6 4
```

Dashed = off by default.
Heavy border = amp.
Numbers match the table below.

<!-- chain-diagram:end -->

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Boost | `Deranged Master` | Drive 3.5, Bass 3.0, Treble 6.5, Level +2.0 dB; off by default | 1A | Beano Boost stand-in — layers onto any snapshot as a Stomp; keep Bass low for the Rangemaster voice |
| 2 | Fuzz | `Jumbo Fuzz` | Drive 65%, Bass 50%, Mid 55%, Treble 55%, Output 55% (set for unity); off by default | 1A | Evil Eye MkIII stand-in — snapshot-controlled (Fuzz Wall); Legacy by necessity (the platform's only Tone Bender; `Arbitrator Fuzz` is the current-model fallback) |
| 3 | Octave fuzz | `Tycoctavia Fuzz` | Fuzz 7.0, Level 5.5 (both 0–10 — the model's only two knobs); off by default | 1A | Octavian stand-in — layers onto any snapshot as a Stomp |
| 4 | Boost | `Kinky Boost` | Drive 4.0, Boost On, Bright Off; off by default | 1A | Bloody Finger stand-in — snapshot-controlled (SLO Lead); no Level param — the push is all Drive |
| 5 | Amp | `Das Benzin Mega` | Drive 5.5, Bass 5.0, Mid 6.5, Treble 6.0, Presence 6.5, Master 7.0, Level ~4.5 (0–10 knob, **not dB** — snapshot-controlled; ear-match this lane to the trimmed Agoura lanes), Deep 5.0, Sag 5.0, Ripple 5.0, Bias 5.0, Bias X 5.0 | 1A | Diezel VH4 Mega channel — high-gain core (Grace Rhythm, Fuzz Wall) |
| 6 | Amp | `Solid 100` | **Channel** Normal (crunch, Drive 4.5) / Overdrive (lead, Drive 6.0), snapshot-switched; **Normal Mode** Crunch, **Normal Bright** Off; Bass 5.5, Mid 5.0, Treble 6.0, Presence 6.0, Master 6.5, Level **-12.0 dB** (starting trim — 0.0 dB confirmed to clip the Powercab); Sag Stock, Ripple Stock; Z PrePost 3.0 (default), Hype at factory default | 1A | Soldano SLO-100 — SLO Crunch, SLO Lead; Normal Mode Clean = the SLO's famous clean if you want to trade a snapshot for it |
| — | Output | Path 1 → **Path 2A** | serial-contiguous routing | 1A | see Routing above |
| 7 | Amp | `Who Watt 103` | **Channel** Jumped, Normal Drive 6.5, Bright Drive 6.0 (Power Clean drops both to 4.0), Bass 4.5, Mid 6.5, Treble 6.5, Presence 6.0, Master 8.0, Level -10.0 dB (range -40 to +10; starting trim — ear-match to the Solid 100 lane), Sag Stock, Ripple Stock, Z PrePost 3.0 (default), Hype at factory default | 2A | Hiwatt DR-103 — Jimmy Rhythm, Power Clean |
| 8 | Amp | `Brit Trem Jump` | Nrm Drive 4.0, Brt Drive 3.0, Bass 5.5, Mid 5.5, Treble 5.0, Presence 4.5, Master 6.0, Level ~4.0 (0–10 knob — ear-match to the trimmed lanes); Sag/Hum/Ripple/Bias/Bias X at the model's **factory defaults** (note and record them) | 2A | Marshall JTM-50, jumped channels — Marshall's **tremolo-model family**, the '69 Super Tremolo's closest catalog relative; non-Agoura ("Guitar" tier) to fit the DSP budget. Jumped because the Normal channel alone reads dark/woolly (confirmed by ear). The amp model has no trem circuit — the `60s Bias Trem` block supplies it |
| 9 | Cab | `4x12 1960 T75` | Mic `57 Dynamic`, Position Cap Edge, Angle 0°, Distance ~2.0 in, Low Cut 85 Hz, High Cut 10.0 kHz, Level 0.0 dB, Cab 2 No Cab (Pan Center / Delay 0.0 ms — unused until the optional Who Watt blend; then nudge Delay fractions of a ms to phase-align) | 2A | the one shared cab for all four amps; flip Angle to 45° before lowering High Cut if the high-gain lanes read fizzy |
| 10 | Volume | `Volume` (Mono) | Position → EXP 2 (auto-assign); remaining params (confirm labels on unit) | 2A | always on; post-cab, pre-delay so swells keep the amp character and trails ring past the cut |
| 11 | Tremolo | `60s Bias Trem` | Speed 3.0, Intensity 5.5, Mode Tremolo (confirm spelling — may read "Tremolog"), Level 0.0 dB; off by default | 2A | snapshot-controlled (Super Trem); order vs the Volume block is audibly moot — both are gain multipliers |
| 12 | Phaser | `Script Mod Phase` | Rate ~2.5 (0–10), Mix 100%, Level 0.0 dB; off by default | 2A | MXR Phase 90 stand-in — a Stomp toggle, not snapshot-controlled; confirmed set, no Headroom |
| 13 | Delay | `Transistor Tape` | Time 350 ms, Feedback 18%, Wow/Flutter 3.0, Mix 12%, Level 0.0 dB, Headroom +4.0 dB, Trails Off | 2A | post-amp = "in the loop"; fixed ms — this preset spans songs, so repeats must not depend on preset/global BPM; flip to note values + tap per song if wanted |
| 14 | Reverb | `Dynamic Plate` | Decay 2.0 sec, Predelay 15 ms, Damping 8.0 kHz, Motion Rate 0.0, Motion Range 0.0, Mix 10%, Low Freq 100 Hz, Low Gain 0.0 dB, Low Cut 100 Hz, High Cut 10.0 kHz, Level 0.0 dB, Trails Off | 2A | **reverb is unconfirmed in his rig** — treat as an estimate, not a documented fact |

### A note on units (so they match the Helix UI)

- Amp **EQ knobs** (Bass/Mid/Treble/Presence) are **0.0–10.0**; on the two **Agoura** amps (`Solid 100`,
  `Who Watt 103`), **Level** is **dB** and **Sag/Ripple** read **Stock ±10.0**.
- `Brit Trem Jump` is **confirmed** (`../docs/model-parameters.md`):
  **Brt Drive / Nrm Drive** (labels abbreviated on this model) plus
  Bass/Mid/Treble/Level/Presence/Master/Sag/Hum/Ripple/Bias/Bias X, all **0.0–10.0** knobs — Level is not dB.
  Keep the power-supply params at the model's factory defaults.
- Exception (**confirmed** — `../docs/model-parameters.md`): `Das Benzin Mega` is HX-era, so its **Level, Deep, Sag,
  Ripple, Bias, Bias X** are all **0.0–10.0 knobs** — Level is **not** dB.
  Mind this when level-matching the four lanes: three lanes trim in dB, this one on a 0–10 knob.
- `Solid 100` is **confirmed** (`../docs/model-parameters.md`):
  adds **Normal Mode** Clean/Crunch and **Normal Bright** Off/On on the Normal channel; **Level** dB (-60.0 to +6.0);
  Sag/Ripple **Stock ±10.0**; Z PrePost and Hype 0–10.
- The **Input-block gate**'s **Threshold** is **dB** and **Decay** is **ms (0–1000)** —
  a different scale from the reverb's Decay.
- Delay **Time** is **ms** (or note values via the tap-tempo icon); **Feedback** and **Mix** are **%**;
  **Headroom** is **dB**.
- Reverb **Decay** is **seconds**; **Predelay** is **ms**; **Mix** is **%**.
- Mod **Rate/Speed** knobs read on a **0–10** scale unless the model's manual entry says otherwise.
- `Script Mod Phase` is **confirmed** (`../docs/model-parameters.md`): **Rate** (0–10), **Mix** (%), **Level** (dB) —
  no Headroom param.
- `Deranged Master` is **confirmed** (`../docs/model-parameters.md`): **Drive/Bass/Treble** 0–10,
  **Level** dB (-60.0 to +6.0).
- `Jumbo Fuzz` is **confirmed** (`../docs/model-parameters.md`): **Drive/Bass/Mid/Treble/Output**, all **0–100%** —
  percent knobs and an **Output** control, not the 0–10/dB pattern of current models.
- `Tycoctavia Fuzz` is **confirmed** (`../docs/model-parameters.md`): **Fuzz** and **Level** only, both **0.0–10.0** —
  no Tone/Filter.
- `Kinky Boost` is **confirmed** (`../docs/model-parameters.md`):
  **Drive** 0.0–10.0 plus **Boost** and **Bright** Off/On toggles — no Level param; the output push comes from Drive.
- `60s Bias Trem` is **confirmed** (`../docs/model-parameters.md`): **Speed** and **Intensity** 0–10,
  **Mode** Tremolo/Vibrato selector, **Level** dB (-60.0 to +6.0).

## Snapshots

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.**
> Block on/off is snapshot-controlled automatically, but **parameter values are not** —
> a value edited in one snapshot changes in all of them by default.
> Before dialing, enable **Snapshot Control** on:
> each amp's **Level** (level-matching all four lanes so none reads louder or quieter than the others is **the**
> critical step in this preset), `Solid 100`'s **Channel**, `Who Watt 103`'s **Normal/Bright Drive**,
> and the delay/reverb **Mix**.
> Enable it by **press-and-turning** the parameter's knob, or tap the parameter → **Snapshot Ctrl** ON;
> a controlled value shows **white / in brackets** `[ ]`.
> Keep **Discard Edits OFF** and **save the preset once** when done.
>
> `Deranged Master` (Beano), `Tycoctavia Fuzz`,
> and `Script Mod Phase` are deliberately left as **Stomp toggles** rather than snapshot states,
> so they layer onto any snapshot — matching how his pedalboard sits in front of whichever module the RJM Mastermind has
> selected.

| # | Snapshot | Active amp | Details |
|---|----------|-------------|---------|
| 1 | Grace Rhythm | `Das Benzin Mega` | Pedals off — the high-gain core |
| 2 | Fuzz Wall | `Das Benzin Mega` | `Jumbo Fuzz` **ON**; delay **Mix** ~18% |
| 3 | SLO Crunch | `Solid 100` | **Channel** Normal; pedals off |
| 4 | SLO Lead | `Solid 100` | **Channel** Overdrive; `Kinky Boost` **ON**; delay/reverb **Mix** up |
| 5 | Jimmy Rhythm | `Who Watt 103` | **Normal Drive 6.5 / Bright Drive 6.0**; pedals off |
| 6 | Power Clean | `Who Watt 103` | Both **Drives** snapshot-dropped to **4.0** — the set's clean |
| 7 | Plexi Clean | `Brit Trem Jump` | `60s Bias Trem` **OFF** — Super Tremolo's non-modulated side |
| 8 | Super Trem | `Brit Trem Jump` | `60s Bias Trem` **ON** |

In every snapshot, the three amps not listed as **Active** are bypassed — only the active lane processes signal,
per the series-with-one-unbypassed convention described in Routing above.

### Snapshot matrix

One row per block or parameter that differs between snapshots; the table above says why.

| Block / parameter | Grace Rhythm | Fuzz Wall | SLO Crunch | SLO Lead | Jimmy Rhythm | Power Clean | Plexi Clean | Super Trem |
|---|---|---|---|---|---|---|---|---|
| `Das Benzin Mega` | **ON** | **ON** | off | off | off | off | off | off |
| `Solid 100` | off | off | **ON** | **ON** | off | off | off | off |
| `Who Watt 103` | off | off | off | off | **ON** | **ON** | off | off |
| `Brit Trem Jump` | off | off | off | off | off | off | **ON** | **ON** |
| `Jumbo Fuzz` | off | **ON** | off | off | off | off | off | off |
| `Kinky Boost` | off | off | off | **ON** | off | off | off | off |
| `60s Bias Trem` | off | off | off | off | off | off | off | **ON** |
| `Solid 100` Channel | — | — | Normal | Overdrive | — | — | — | — |
| `Solid 100` Drive | — | — | 4.5 | 6.0 | — | — | — | — |
| `Who Watt 103` Normal Drive | — | — | — | — | 6.5 | 4.0 | — | — |
| `Who Watt 103` Bright Drive | — | — | — | — | 6.0 | 4.0 | — | — |
| `Transistor Tape` Mix | 12% | ~18% | 12% | up | 12% | 12% | 12% | 12% |
| `Dynamic Plate` Mix | 10% | 10% | 10% | up | 10% | 10% | 10% | 10% |

**ON** / off is the block's bypass state in that snapshot; opt is optional, your call. — means not in play:
the block or its path is off.
Parameter rows need Snapshot Control enabled.
A cell that says only "up", "low", or "dry" has no number in this recipe — set it by ear.

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free — a Wah or `Pitch Wham` Position would auto-assign here |
| EXP 2 (onboard) | Volume swells and cleanup between snapshots — the `Volume` block at chain #10 (post-cab, pre-delay); its Position auto-assigns to EXP 2 |
| Control A (EX2 #1 pedal) | Delay-**Mix** / amp-**Level** lead-lift morph, ridden by foot instead of by snapshot |
| Control B (EX2 #1 toe switch) | `Deranged Master` (BEANO) toggle |
| Control C (EX2 #2 pedal) | Free |
| Control D (EX2 #2 toe switch) | `Script Mod Phase` (PHASE 90) toggle |
| FX Loop slot | Not used (all-internal rig) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In):
see `../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

<!-- stomp-diagram:start (generated by tools/render-recipe.py; edit the table) -->

```mermaid
flowchart TB
    s1(["Stomp 1<br/>BEANO<br/>Deranged Master"])
    s2(["Stomp 2<br/>EVIL EYE<br/>Jumbo Fuzz"])
    s3(["Stomp 3<br/>OCTAVIAN<br/>Tycoctavia Fuzz"])
    s4(["Stomp 4<br/>BLDY FNGR<br/>Kinky Boost"])
    s5(["Stomp 5<br/>PHASE 90<br/>Script Mod Phase"])
    s6(["Stomp 6<br/>TREM<br/>60s Bias Trem"])
    s7(["Stomp 7<br/>TAPE ECHO<br/>Transistor Tape"])
    style s1 stroke:#f59e0b,stroke-width:5px
    style s2 stroke:#dc2626,stroke-width:5px
    style s3 stroke:#14b8a6,stroke-width:5px
    style s4 stroke:#dc2626,stroke-width:5px
    style s5 stroke:#f59e0b,stroke-width:5px
    style s6 stroke:#2563eb,stroke-width:5px
    style s7 stroke:#16a34a,stroke-width:5px
```

Ring color = the LED color in the table below (approximate swatch; dashed = Off).
Left to right is Stomp-slot order.

<!-- stomp-diagram:end -->

LED colors approximate each real pedal's enclosure — the closest swatch in the Helix palette,
not a claim of exact enclosure color.
The XL Floor's 12 footswitches comfortably host all 8 snapshots plus these Stomp toggles across its footswitch modes
(Snapshot mode for 1–8, Stomp mode for the pedals below).
This is the preset where the EX2 toe switches matter most: all 8 snapshots occupy the onboard switches in Snapshot mode,
so `Deranged Master` (BEANO) and `Script Mod Phase` (PHASE 90) are also duplicated onto the EX2 toe switches (Control B
/ Control D), keeping them reachable without leaving Snapshot mode.

| Assign to | Block | Label (real pedal) | Scribble / short | LED color (approximate) |
|-----------|-------|---------------------|-------------------|--------------------------|
| Stomp 1 | `Deranged Master` | Analog Man Beano Boost | BEANO | **Amber** |
| Stomp 2 | `Jumbo Fuzz` | Minotaur Sonic Terrors Evil Eye MkIII | EVIL EYE | **Red** |
| Stomp 3 | `Tycoctavia Fuzz` | Chicago Iron Octavian | OCTAVIAN | **Turquoise** |
| Stomp 4 | `Kinky Boost` | Guitar Tone Company Bloody Finger | BLDY FNGR | **Red** |
| Stomp 5 | `Script Mod Phase` | MXR Phase 90 | PHASE 90 | **Amber** |
| Stomp 6 | `60s Bias Trem` | Super Tremolo circuit | TREM | **Blue** |
| Stomp 7 | `Transistor Tape` | Skreddy / Strymon El Capistan tape delay | TAPE ECHO | **Green** |

- `Dynamic Plate` stays always-on — no Stomp.

## Dial-in notes

- **Guitar / gain-staging:** Corgan's modern guitars are humbucker-output but bright/clear —
  the Fender BC signature Strat with DiMarzio BC humbuckers, or the Reverend Z-One with Railhammer "Humcutter" pickups.
  With true single-coils instead, add ~1.0 to whichever amp's **Drive** is active,
  or lean harder on `Deranged Master`'s treble boost.
- **Level-match the four lanes first.**
  With one shared cab and four amps in series,
  a lane that reads louder or quieter than the others is the single most noticeable problem a listener will hear when
  you switch snapshots — dial each amp's snapshot-controlled **Level** before anything else.
- **The SLO-100 lane is speculative**, same as in the standalone preset —
  no documented modern-era Corgan rig confirms a Soldano SLO-100 rack module.
  See `billy-corgan-modern-slo100.md` for the fuller provenance note;
  treat SLO Crunch/SLO Lead here as the set's imagined lead voice, not a reproduction.
- **The Selmer lane is intentionally not here** — see the Overview above for why,
  and `billy-corgan-modern-clean-trem.md` for that voice (`Essex TB30CC`) if you want it back.
- **Per-amp character, one line each:**
  - `Das Benzin Mega` (Diezel VH4 Mega) — dense, high-gain, unusually clear for the gain on tap;
    keep Mid above 6.0 so it stays mid-forward, not *Siamese*-scooped.
  - `Solid 100` (Soldano SLO-100) — the set's hot-rodded lead lane; Overdrive channel sings with sustain,
    Normal is a tighter crunch.
  - `Who Watt 103` (Hiwatt DR-103) — grinds loud and late;
    the Jumped channel plus a high Master (8.0) puts breakup close to gig volume,
    don't compensate by cranking Drive past ~7.
  - `Brit Trem Jump` (Marshall JTM-50, the tremolo-equipped plexi-era head, jumped channels) — covers clean/crunch;
    the Normal channel alone reads dark/woolly,
    so the jumped blend is the usable voice rhythm and the tremolo-equipped lane, not a dimed lead voicing.

## Build checklist

<!-- build-checklist:start (generated by tools/render-recipe.py; edit the table) -->

- [ ] Add the blocks for **Path 1A**, in this order:
  - 1 · Distortion → `Deranged Master`
  - 2 · Distortion (Legacy) → `Jumbo Fuzz`
  - 3 · Distortion → `Tycoctavia Fuzz`
  - 4 · Distortion → `Kinky Boost`
  - 5 · Amp → `Das Benzin Mega`
  - 6 · Amp (Agoura Guitar Amp) → `Solid 100`
- [ ] Add the blocks for **Path 2A**, in this order:
  - 7 · Amp (Agoura Guitar Amp) → `Who Watt 103`
  - 8 · Amp → `Brit Trem Jump`
  - 9 · Cab → `4x12 1960 T75`
  - 10 · Filter, Wah, Volume/Pan, & Looper → `Volume` (Mono)
  - 11 · Modulation → `60s Bias Trem`
  - 12 · Modulation → `Script Mod Phase`
  - 13 · Delay → `Transistor Tape`
  - 14 · Reverb → `Dynamic Plate`
- [ ] Set the Path 1A Output block to feed Path 2A.
- [ ] Set every parameter from the Signal chain table.
- [ ] Bypass the blocks that start off:
  - 1 · `Deranged Master`
  - 2 · `Jumbo Fuzz`
  - 3 · `Tycoctavia Fuzz`
  - 4 · `Kinky Boost`
  - 11 · `60s Bias Trem`
  - 12 · `Script Mod Phase`
- [ ] Name the snapshots, in this order:
  - 1 · Grace Rhythm
  - 2 · Fuzz Wall
  - 3 · SLO Crunch
  - 4 · SLO Lead
  - 5 · Jimmy Rhythm
  - 6 · Power Clean
  - 7 · Plexi Clean
  - 8 · Super Trem
- [ ] Enable Snapshot Control on every parameter row of the Snapshot matrix.
- [ ] Set each snapshot from its Snapshot matrix column.
- [ ] Assign the Stomp switches, labels, and LED colors from the footswitch table.
- [ ] Assign the expression pedals and toe switches from the Controllers table.
- [ ] Powercab: select **Flat (FRFR)** by hand; Helix Cab block **ON**.
- [ ] Save the preset, then export it to `backups/`.

<!-- build-checklist:end -->

## Powercab setup

- **Mode:** Flat (FRFR).
- **Powercab preset to select:** Flat (FRFR).
- **Helix Cab block:** **ON** — required for FRFR; never double-cab.

## DSP budget

This preset flirts with Helix Stadium's DSP limits,
so budget it deliberately (`reference/helix-stadium-manual/dynamic-dsp.md`).

- **Hard caps:** a maximum of **four Amp/Preamp blocks per preset, two per path** —
  this preset spends exactly that budget (2 on Path 1A, 2 on Path 2A).
  Up to **eight Cab blocks** are allowed per preset; this preset uses just **one**.
- **Amp and Reverb blocks are the most DSP-hungry block types**,
  and "some models may use more DSP than others in the same category [...] especially true with Agoura Amp models"
  (`dynamic-dsp.md`).
  Two of the four amps here (`Solid 100`, `Who Watt 103`) are Agoura models;
  `Das Benzin Mega` and `Brit Trem Jump` are HX-era ("Guitar" tier).
  A bypassed block still reserves its DSP allocation —
  turning a pedal or amp off in a snapshot doesn't free up horsepower for something else,
  so the budget above is what the preset costs regardless of which snapshot is active.
- **Observed limit (2026-07):** with three Agoura amps — `Solid 100`, `Who Watt 103`, and the Agoura `Brit Plexi` —
  plus `Das Benzin Mega`, the unit refused the load;
  hence the Plexi lane runs the non-Agoura `Brit Trem Jump` (Marshall JTM-50, jumped) instead.
  It's the cheapest demotion — this preset only uses a low-drive clean/crunch voice, which the jumped JTM-50 covers —
  and an upgrade in lineage: the Brit Trem family is Marshall's tremolo-equipped head,
  the Super Tremolo's closest catalog relative.
  (Demoting `Solid 100` would cost the Channel snapshot-switch;
  Legacy `Who Watt 100` is Brilliant-channel-only and would cost the Jumped voice.)
- **Mitigations already designed in:** every effect block is mono; all four amps share one Cab block instead of four;
  and the serial Path 1 → Path 2A routing spreads the four amps two-per-DSP,
  which is the manual's own recommended template approach for DSP-heavy multi-amp presets.
- **Honest fallback ladder**, if the unit grays out a block or refuses to add one (exact DSP headroom isn't published,
  so confirm on the unit):
  1. Drop `Dynamic Plate` to the Legacy `Plate` model.
  2. Drop `Tycoctavia Fuzz` (the least-used pedal in this preset).
  3. Swap `Who Watt 103` for the Legacy `Who Watt 100` (Brilliant channel only — the Jumped voice is lost;
     approximate with Drive/Presence up).
  4. As a last resort, remove `Brit Trem Jump` and `60s Bias Trem` entirely and fall back to the standalone
     `billy-corgan-modern-clean-trem.md` preset for that lane.

## References / sources

- [Rig Rundown: Smashing Pumpkins / Billy Corgan — Premier Guitar](https://www.premierguitar.com/gear/rig-rundown-smashing-pumpkins-billy-corgan)
- [Rig Rundown: The Smashing Pumpkins — Mixdown Magazine](https://mixdownmag.com.au/features/rig-rundown-the-smashing-pumpkins/)
- [Smashing Pumpkins' Billy Corgan Teams Up with Carstens Amplification — Guitar World](https://www.guitarworld.com/news/smashing-pumpkins-billy-corgan-teams-up-with-carstens-amplification-for-game-changer-signature-amp)
- [Brian Carstens on the Billy Corgan Signature Amp — Guitar World](https://www.guitarworld.com/gear/amps/brian-carstens-billy-corgan-interview)
- [Laney's Billy Corgan Supergrace Pedal — Guitar.com](https://guitar.com/news/gear-news/laney-billy-corgan-supergrace-pedal/)
- [Laney Billy Corgan Supergrace — Guitar World](https://www.guitarworld.com/gear/amps/laney-billy-corgan-supergrace)
- [The Story of Billy Corgan's Laney Supergrace LoudPedal — Laney](https://www.laney.co.uk/blog/the-story-of-billy-corgans-laney-supergrace-loudpedal/)
- [Reverend Billy Corgan Z-One — Premier Guitar](https://www.premierguitar.com/news/reverend-billy-corgan-z-one)
- [Railhammer Humcutter — Billy Corgan Signature Z-One Bridge](https://railhammer.com/products/humcutter/billy-corgan-signature-z-one-bridge/)
