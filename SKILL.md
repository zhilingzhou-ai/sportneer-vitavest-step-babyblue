---
name: sportneer-vitavest-step-babyblue
description: Install or verify the bundled Sportneer VitaVest Step Babyblue animated desktop companion. Use for this specific character or its downloaded skill and pet package.
---

# Sportneer VitaVest Step Babyblue

Install this ready-made 2D companion from bundled assets. Requires Python 3.9+ only; no image generation, API key, network, Pets plugin, or other skill is needed.

## Install

From this skill folder, run:

```sh
python3 scripts/install.py
python3 scripts/install.py --verify
```

The script resolves `CODEX_HOME`, falling back to `~/.codex`, and installs this folder under `skills/sportneer-vitavest-step-babyblue` and the pet under `pets/sportneer-vitavest-step-babyblue`. For a user-specified home, pass `--codex-home PATH`. Use normal filesystem approval when needed. Matching files remain unchanged; conflicts are reported and never overwritten. Do not delete another pet or bypass a conflict.

## Show the desktop companion

Local installation, account-level pet selection, and showing the desktop overlay are different operations. A cloud `select_pet` result does not prove local installation or visibility.

After verified installation, tell the user to open **Settings → Pets → Refresh**, select **Sportneer VitaVest Step Babyblue**, then use **Show pet** in the command menu (or `/pet`). Reload skills or reopen the app if the skill is not discovered. Do not claim visibility unless the client visibly confirms it.

If missing, run `--verify` against the home used by that desktop installation. This package installs files only; it does not modify private app preferences or toggle the overlay.

## Assets

`assets/spritesheet.png` is a transparent v2 sheet: 1536 × 2288, 8 × 11 cells, 73 populated frames, nine animation states and sixteen gaze directions. `assets/pet.json` is the local manifest; `assets/checksums.json` locks their bytes. The chest wordmark is retained but small at desktop size.

Install the bundled artwork unchanged. Redesign is a separate image-editing task; this skill does not generate or validate replacement animations.
