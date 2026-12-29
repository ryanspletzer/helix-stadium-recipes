---
name: refresh-manual
description: >-
  Refresh the locally-mirrored Line 6 Helix Stadium manual (reference/helix-stadium-manual/) from
  manuals.line6.com (a local, untracked copy). Use when the user wants to pull the latest manual, check
  for a firmware-revision doc update, or after Line 6 ships new firmware.
---

# Refresh the Helix Stadium manual mirror

Each clone keeps a local Markdown mirror of the official manual at `reference/helix-stadium-manual/` (see its
`README.md` for the page tree).
The mirror is Line 6's copyrighted text, so it is git-ignored and must never be committed; on a fresh clone,
run the fetcher once to create it.
This is the authoritative offline reference for model names, parameter labels, routing, and snapshots.
Line 6 updates the manual with firmware revisions, so it needs periodic refreshing.

## How to run it

1. **Delegate the fetch to the `manual-refresh` subagent** (it runs on a cheap model and keeps the bulky manual out of
   the main thread).
   Ask it to refresh and report the delta.
   It runs `tools/fetch-line6-manual.py`, which is incremental — only changed pages are re-written,
   and its summary lists exactly what Line 6 updated.

2. **Read the subagent's report.**
   It returns the firmware version line and the added/changed/removed page list.
   There is nothing to commit: the mirror is git-ignored.

3. **Flag noteworthy content changes to the user.**
   If a firmware revision changed pages that affect preset authoring (e.g. `effect-blocks.md`, `amp-blocks.md`,
   `cab-blocks.md`, `the-model-browser.md`),
   tell the user which pages changed and offer to review them for new/renamed models or parameters that should propagate
   into `docs/platform-reference.md` and existing recipes.
   Don't auto-rewrite recipes — surface the diff and let the user decide.

## If there are no changes

Report "manual already current at `<version>`" and stop.
