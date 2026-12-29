---
name: refresh-manual
description: >-
  Refresh the locally-mirrored Line 6 Helix Stadium manual (reference/helix-stadium-manual/) from
  manuals.line6.com and commit any updates. Use when the user wants to pull the latest manual, check
  for a firmware-revision doc update, or after Line 6 ships new firmware.
---

# Refresh the Helix Stadium manual mirror

The repo keeps a local Markdown mirror of the official manual at `reference/helix-stadium-manual/` (see its `README.md`
for the page tree).
This is the authoritative offline reference for model names, parameter labels, routing, and snapshots.
Line 6 updates the manual with firmware revisions, so it needs periodic refreshing.

## How to run it

1. **Delegate the fetch to the `manual-refresh` subagent** (it runs on a cheap model and keeps the bulky manual out of
   the main thread).
   Ask it to refresh and report the delta.
   It runs `tools/fetch-line6-manual.py`, which is incremental — only changed pages are re-written,
   so the git diff shows exactly what Line 6 updated.

2. **Read the subagent's report.**
   It returns the firmware version line and the added/changed/removed page list.
   It does not commit.

3. **Commit any changes** (this repo's convention is frequent, focused checkpoints; the user pushes manually —
   see the `commit-workflow` memory).
   Stage `reference/helix-stadium-manual/` and commit with a message naming the version change, e.g.:

   ```text
   Refresh Helix Stadium manual mirror (Rev D_v1.3 -> Rev E)
   ```

   The mirror is excluded from markdownlint via `.markdownlint-cli2.yaml`,
   so no lint step is needed for the fetched files.

4. **Flag noteworthy content changes to the user.**
   If a firmware revision changed pages that affect preset authoring (e.g. `effect-blocks.md`, `amp-blocks.md`,
   `cab-blocks.md`, `the-model-browser.md`),
   tell the user which pages changed and offer to review them for new/renamed models or parameters that should propagate
   into `docs/platform-reference.md` and existing recipes.
   Don't auto-rewrite recipes — surface the diff and let the user decide.

## If there are no changes

Report "manual already current at `<version>`" and stop — nothing to commit.
