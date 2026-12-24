---
name: mobile-web-game-landscape
description: "Build phone landscape mode for browser games and game spaces with CSS rotation instead of system fullscreen, so tapping landscape never freezes play. Use whenever a web game needs phone landscape or touch controls."
---

# Mobile Web Game Landscape

## Choose the landscape mechanism

- Default to CSS rotation of the game view for phone landscape in browser games and game spaces. Rotate and scale the play surface inside the page instead of asking the device to rotate.

- Avoid building landscape on the system fullscreen or screen orientation lock APIs as the primary path. Those calls hung the game on the phone and webview where this was observed, twice in a row.

- Treat that freeze as an observed device and webview behavior, not a universal law. Keep the CSS rotation default for this user's phone games and revisit it only if the user reports it failing.

## Build the rotated view

- Size the rotated surface from the viewport dimensions after rotation, so the play area fills the screen without clipping the edges or the on-screen controls.

- Keep touch controls inside the rotated surface and check that joystick and button hit areas still land where they are drawn after rotation.

- Keep a visible way back to portrait inside the game view. Never leave the user trapped in a rotated view that only a system gesture can exit.

- Preserve game state across the toggle. Rotating the view must not reset the match, the score or saved progress.

## Recover from a reported freeze

- Change the mechanism when the user reports that tapping landscape freezes the game. Do not patch the same fullscreen or orientation path with another fallback and ship it again.

- Switch to CSS rotation, remove the system fullscreen and orientation calls from the landscape path, and say plainly that the mechanism changed.

- Ask the user to tap landscape once on their phone and confirm play continues. A desktop preview cannot prove the phone path works.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Design the play surface to be playable in portrait with a landscape prompt, so the game still works if the user declines to rotate.

- Ship a single-file offline build with the same CSS rotation landscape when the user wants to keep the game on their phone, and verify it opens without network access.
