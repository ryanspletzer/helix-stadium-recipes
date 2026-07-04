---
name: Corgan Gish
artist: Billy Corgan (Smashing Pumpkins)
songs:
  - I Am One
  - Siva
  - Rhinoceros
  - Crush
  - "Gish (1991)"
genre: alt rock
amp: Brit 2203MV
cab: 4x12 1960 T75 (Helix Cab block ON; Powercab in Flat/FRFR)
based_on: ADA MP-1 rack preamp into a KT88-tubed Marshall JCM800 2203 ("Soul" head) + Marshall 1960A "Mars" 4x12; Op-Amp Big Muff Pi (Siva); EHX Electric Mistress; MXR Phase 90/100
dsp_paths: 1
snapshots:
  - Crunch Rhythm
  - Big Muff
  - Mistress Lead
powercab_mode: frfr
powercab_preset: "Flat (FRFR)"
helix_cab: on
status: draft
tags:
  - example
  - billy-corgan
  - smashing-pumpkins
  - big-muff
---

# Corgan Gish

Gish-era Pumpkins: a KT88-tubed Marshall JCM800 2203 driven hard by an **ADA MP-1 rack preamp** — that
two-preamp stack, not a fuzz, is the album's main midrange-rich crunch ("I Am One", "Crush").
The **Op-Amp Big Muff** is a selective tool kicked in for the heavy sections — Corgan said Gish's *only*
real Muff spot is "Siva." Brighter, more amp-driven, and less layered than Siamese Dream; single amp, with
clean→dirt handled by the amp crunch plus a footswitched fuzz.

> [!NOTE]
> `status: draft` — model names are verified against the Stadium models list; numeric values are starting
> points to dial on the unit. Two honest substitutions, both because the real units aren't modeled: Corgan's
> **Op-Amp** Big Muff (the brighter, more aggressive late-'70s IC Muff) has no Helix model, so `Triangle Fuzz`
> stands in as the closest real Big Muff; and there is **no ADA MP-1 model**, so a low-gain `Valve Driver`
> (Chandler Tube Driver) stands in for the MP-1's always-on tube-preamp push into the amp. Where a fuzz/mod
> param label isn't yet confirmed on the unit, it's flagged "confirm on unit" rather than guessed.

## The gain structure (why two preamps)

On Gish the gain is **stacked**, not soloed: floor pedals fed the **ADA MP-1**, whose output drove the
**front input of the JCM800 2203**, so two preamp stages compound. The KT88 power-tube swap (stock tubes out,
Chinese KT88s in — Corgan: *"the amp just sprang to life"*) rounds the low end and reduces compression versus
stock EL34s. Reproduce that here with a **low-gain `Valve Driver` always on in front** (the MP-1 stand-in)
plus **moderate amp Drive** — don't get all the grind from the amp alone, or you lose the stacked midrange.

## Signal chain

Deliberate deviation from the house order (`../docs/signal-chain-conventions.md`): Corgan ran his
**modulation in front of the amp**, so the phaser and flanger are pre-amp here. Delay and reverb stay
**post-Amp+Cab** to simulate effects-loop placement and keep ambience articulate. Everything is **mono** —
Corgan disliked stereo guitar and tracked mono throughout his career.

| # | Block | Model | Key params (Helix units) | Path | Notes |
|---|-------|-------|--------------------------|------|-------|
| 1 | Fuzz | `Triangle Fuzz` | Sustain ~6.5, Tone ~5.5, Level to unity (all 0.0–10.0 — confirm labels on unit) | 1A | Op-Amp Big Muff stand-in; **off** by default (Siva snapshot) |
| 2 | Phaser | `Script Mod Phase` | Rate ~2.0 (0.0–10.0), Mix 100%, Level 0.0 dB | 1A | MXR Phase 90; pre-amp; off by default |
| 3 | Flanger | `Courtesan Flange` | Rate ~3.0, Width ~5.0, Manual ~4.0, Regen ~4.0 (0.0–10.0), Mix ~60%, Level 0.0 dB — confirm on unit | 1A | EHX Electric Mistress; pre-amp; off by default |
| 4 | Drive | `Valve Driver` | Drive ~3.5, Tone ~6.0, Level high to push the amp (confirm labels on unit) | 1A | **ADA MP-1 stand-in — always on**; low gain, used as a mid-pushing tube preamp |
| 5 | Amp | `Brit 2203MV` | Drive 6.0, Bass 5.5, Mid 6.5, Treble 6.5, Presence 5.5, Master 7.5, Level to unity; Sag/Ripple Stock | 1A | KT88 JCM800 2203 crunch — mid-forward, **not** scooped |
| 6 | Cab / IR | `4x12 1960 T75` | Mic 57 Dynamic, Position Cap Edge, Distance ~2.0 in, Low Cut 80 Hz, High Cut 10.0 kHz, Level 0.0 dB | 1A | G12T-75 ≈ the "new Celestion 75W" Mars cab; **OFF** if Powercab in speaker mode |
| 7 | Delay | `Transistor Tape` | Time 280 ms, Feedback 14%, Wow/Flutter 3.0, Mix 10%, Level 0.0 dB, Headroom +4.0 dB, Trails Off | 1A | post-amp = "in the loop"; subtle, off in rhythm |
| 8 | Reverb | `Dynamic Room` | Decay ~1.6 sec, Predelay ~10 ms, Mix ~10%, Level 0.0 dB, Trails Off | 1A | light room glue; bigger only for the Rhinoceros/clean option below |

**Noise gate:** handled by the **Input 1 block's built-in gate** (Inst 1 Gate ON, Threshold ~-58 dB, Decay
~120 ms) rather than a dedicated chain block — it saves a block and a footswitch, and the stacked-preamp front
end needs taming. (Gate **Decay is in ms, range 0–1000 ms** on this platform, not a 0–10 scale.)

### A note on units (so they match the Helix UI)

- The vintage one-knob mod models read their sweep knob on a **0.0–10.0 scale**, not Hz: the `Script Mod Phase`
  **Rate** mirrors the Phase 90's knob. (The generic manual table lists Rate/Speed as Hz-or-note, but per-model
  behavior wins.) `Script Mod Phase` exposes only **Rate** (0–10), **Mix** (%), and **Level** (dB, range
  -60.0 to +6.0) — no Headroom.
- `Courtesan Flange` (Deluxe Electric Mistress): treat **Rate/Width/Manual/Regen** as the **0.0–10.0** scale
  like the other modeled mods; **Mix** is %, **Level** is dB. Confirm the exact label set on the unit.
- Big Muff models expose **Sustain / Tone / Level** mirroring the pedal's three knobs (read as 0.0–10.0 here —
  confirm the scale on the unit). Clock-to-knob: noon ≈ 5.0, 2 o'clock ≈ 6.7, 3 o'clock ≈ 7.5.
- **Time** (delay) is in **ms** (press the knob to toggle to note values); **Mix/Feedback** are **%**;
  **Headroom** is **dB** (positive cleans up grit a delay picks up after a high-gain amp).
- **Reverb Decay** is in **seconds** (unlike the gate's ms Decay) — don't assume one scale for both.

## Snapshots

> [!TIP]
> **Snapshot Control setup — do this first, or snapshots clobber each other.** Block on/off is
> snapshot-controlled automatically, but **parameter values are not** — by default a value edited in one
> snapshot changes in all of them. Before dialing, enable **Snapshot Control** on every value that differs per
> snapshot (here: the delay/reverb **Mix** and the amp **Level**). Enable it by **press-and-turning** the
> parameter's knob, or tap the parameter → **Snapshot Ctrl** ON. A snapshot-controlled value shows
> **white / in brackets** `[ ]`. Keep **Discard Edits OFF** and **Save the preset once** when finished.

| Snapshot | What changes |
|----------|--------------|
| Crunch Rhythm | `Triangle Fuzz` OFF, mod OFF — the stacked MP-1 + amp crunch carries it; tight, bright, mid-forward |
| Big Muff | `Triangle Fuzz` ON (Sustain up) — the heavy "Siva" fuzz over the cranked amp |
| Mistress Lead | Fuzz ON + `Courtesan Flange` ON (and `Script Mod Phase` optional), delay Mix ~18%, amp Level +2 dB for solo lift |

## Controllers / expression

| Controller | Assignment |
|------------|------------|
| EXP 1 (onboard) | Free — a Wah or `Pitch Wham` Position would auto-assign here |
| EXP 2 (onboard) | Volume for swells and cleanup (a `Volume` block's Position auto-assigns to EXP 2) |
| Control A (EX2 #1 pedal) | Solo morph (e.g. a delay-mix or amp-Level lift) |
| Control B (EX2 #1 toe switch) | `Triangle Fuzz` (Big Muff) toggle |
| Control C (EX2 #2 pedal) | Free |
| Control D (EX2 #2 toe switch) | Free |
| Snapshots | Block bypasses + delay/reverb Mix + amp Level per the table above |
| FX Loop slot | Not used (all-internal rig; no ISP Decimator II present) |

EX2 wiring and Global Settings (Control A/C Tip = EXP In, Control B/D Ring = Footswitch In): see
`../docs/platform-reference.md`.

## Footswitch labels (Stomp mode)

Label the Stomp switches with the **real pedals**, so the live layout reads like Corgan's rig. Set these in
the macOS **Helix Stadium Edit** app: tap-hold the switch → **Label/Color** (or Command Center → Stomp →
Label/Color). Labels and LED colors store **per preset**. LED ring colors are set to **mirror each real
pedal's enclosure** (overriding the Helix **Auto** default).

| Assign to | Block | Label (real pedal) | Scribble / short | LED color (mirrors pedal) |
|-----------|-------|--------------------|------------------|---------------------------|
| Stomp 1 | `Triangle Fuzz` | EHX Big Muff Pi | BIG MUFF | **Red** — the Muff's black/red script |
| Stomp 2 | `Courtesan Flange` | EHX Electric Mistress | MISTRESS | **White** — closest to its chrome face |
| Stomp 3 | `Script Mod Phase` | MXR Phase 90 | PHASE 90 | **Amber** — the Phase 90's orange box |

- Palette (standard Helix): White, Red, Dark Red, Amber, Yellow, Green, Turquoise, Blue, Dark Blue, Purple,
  Pink, Off — pick the closest swatch on the unit.
- `Valve Driver` (the ADA MP-1 stand-in) is **always on** and gets no Stomp — it's the tone core, not a
  kick-in pedal. The noise gate lives in the Input block, not the chain.

## Dial-in notes

- **It's a two-preamp crunch, not a fuzz album.** Keep the `Valve Driver` (MP-1) on and the amp Drive moderate
  so the midrange comes from the *stack*; reach for the Muff only on Siva-type sections. If it sounds too
  modern/tight, lower amp Drive and lean on pick attack.
- **Mid-forward, not scooped.** Unlike the Op-Amp Muff's mid-scoop on Siamese Dream, the Gish core tone is
  rich in the 400–800 Hz range — keep Mid up (~6.5) and don't V-out the EQ.
- **KT88 character:** rounder low end, a touch less compression than a stock EL34 JCM800. If the amp model
  exposes Sag, nudging it slightly above Stock leans that way; otherwise the dimed-ish Master does the work.
- **The studio mic trick:** Strat parts were an **SM57** on the bottom-right speaker, Les Paul parts a
  **Sennheiser MD421** on the top-left — the part-to-part tone change came from mic choice, not amp changes.
  To approximate the blend, load a second cab into the block's empty slot (`4x12 1960 T75` again) with the
  **`421 Dynamic`** mic, then use **Pan** (keep mono) and per-cab **Delay** (ms) to phase-align. Still one cab
  block — no double-cab rule violation.
- Bright '70s single-coils / Lace Sensors are the voicing (the yellow '74 "Gish" Strat and the '57-reissue
  "Bat Strat"); keep Treble/Presence up and let it chime.
- **Optional "Rhinoceros" clean (needs a second amp path):** the clean on "Rhinoceros" was a **Roland JC-120
  with a rotary/Leslie**, a genuinely clean voice the cranked Marshall can't make. To add it, put a
  `Jazz Rivet 120` (JC-120) + `2x12 Jazz Rivet` on **Path 2** with a `Vibe Rotary` or `122 Rotary` after it,
  and add a fourth snapshot that mutes Path 1 — this turns the preset into a dual-amp design (`dsp_paths: 2`),
  like the Mellon Collie patch. Left out of the core preset to keep Gish the single-amp + fuzz example.

## Powercab setup

Default until the **Expand D10** ships (Helix can't recall a Powercab speaker model without it):

- **Mode:** **Flat (FRFR)**, Helix Cab block **ON** (`4x12 1960 T75`) — the cab travels with the preset.
- **Speaker-model alternative:** set the Powercab to **GREEN** (Greenback) or **VINTAGE** (V30) and turn the
  Helix Cab block **OFF** — more "amp in the room," but selected by hand on the cab (never double-cab).

## References / sources

- [Behind the Guitar Sounds of Gish & Siamese Dream — Glittercop](http://glittercop.blogspot.com/2009/10/body-and-soul-behind-guitar-sounds-of.html)
- [Billy Corgan — Marshall JCM800 2203 (the "Soul" head) — SPFC Equipment Database](https://www.spfc.org/band/equipment.html?equipment_id=26)
- [ADA MP-1 pair owned by Billy Corgan (Gish/Siamese provenance) — Reverb](https://reverb.com/item/6319321-ada-mp-1-pair-1980s-black-owned-by-billy-corgan-gish-siamese-dream)
- [Billy Corgan reunites with the stolen Gish-era Strat — MusicRadar](https://www.musicradar.com/news/billy-corgan-reunites-with-stolen-gish-era-strat-after-27-years-exclusive-behind-the-scenes-report)
- [The Gear of The Smashing Pumpkins — Reverb News](https://reverb.com/news/the-gear-of-the-smashing-pumpkins)
- [Billy Corgan amp settings (secondary estimate) — Guitar Chalk](https://www.guitarchalk.com/smashing-pumpkins-billy-corgan-amp-settings/)
