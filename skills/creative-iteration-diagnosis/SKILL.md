---
name: creative-iteration-diagnosis
description: "Diagnose brief or blanket rejection of a creative draft by naming the failing axis before regenerating, so each new version changes only what the user actually rejected."
---

# Creative Iteration Diagnosis

## Read the feedback before regenerating

- Treat short feedback as a pointer to one axis, not as a request to redo everything. Name the axis it most likely targets, such as composition, style, mood, typography, likeness to a reference, or visible generation artifacts.

- Change only the named or clearly implied axis in the next version. Keep every element the user has already accepted or supplied, including their own prompt text, reference images, aspect ratio and exact wording, unless the feedback targets it.

- Check exact text character by character before presenting a version that carries a title or other wording. Flag any wrong character, fake glyph or malformed object you can see instead of presenting the version as finished.

## Handle a blanket rejection

- Stop generating when the user rejects a version or a set of versions without saying why. Do not guess a fix and produce another full version on a guessed axis.

- Offer a short list of selectable axes that fit the work, such as composition, title or typography, mood, style likeness, or generation artifacts. Let the user pick one by replying with a word or number.

- Regenerate only after the user picks an axis, or after they say to use your judgment. State in one line which axis you changed and what you deliberately kept.

## Track versions to acceptance

- Keep a brief running record of what each version changed and how the user responded. Use it to avoid cycling back to a style or composition already rejected.

- Present one strong version at a time once an axis is known, rather than several full restyles. Offer variants only when the user asks for options or when the axis itself is the open question.

- Ask for a verdict on the specific axis you changed instead of an open ended opinion. A short confirm or reject on that axis is enough to decide the next step.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Anchor a restyle to a reference still or the user's own prompt file when likeness keeps missing, instead of describing the target style from scratch each time.

- Show a small side by side of the rejected and revised axis when the difference is subtle, so the user can judge the change without re-reading the whole piece.
