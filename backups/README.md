# Preset backups

Exported binary preset files from the **Helix Stadium app / hardware** live here, versioned in plain git
alongside the human-readable recipe for each preset under [`../presets/`](../presets/).

## What goes here

- Single preset exports (`.hsp`-family) — the actual file you export from the Helix Stadium Librarian.
- Favorites and setlist/bundle exports when useful as a backup.

> [!NOTE]
> Helix Stadium exports use `.hsp` (preset), `.hss` (setlist), and `.hsf` (favorite). These are
> **proprietary, non-text** files — they are stored here only as backups; the editable source of truth for
> each tone is its Markdown recipe.

## Naming

Match the recipe slug so the pair is obvious, e.g.:

```text
presets/eddie-van-halen-brown-sound.md      <- the recipe (edit this)
backups/eddie-van-halen-brown-sound.hsp     <- the exported binary (backup)
```

## Why keep both

The recipe is what you (and Claude) read, diff, and revise. The binary is the exact recalled state for
fast restore. Until Line 6 ships an L6 LINK / programmatic path for Helix Stadium, the binary cannot be
regenerated from the recipe — so back it up here whenever you finalize a tone.
