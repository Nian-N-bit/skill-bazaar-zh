---
name: platform-game-benchmarking
description: "Benchmark popular games on the target platform before proposing or building a new game, so the concept, depth, visuals and build plan match what players there actually play. Use for new game ideas, game plans and major game revisions."
---

# Platform Game Benchmarking

## Benchmark before proposing

- Research the target platform before proposing a concept, writing a plan or building a first version. Look at the popular and highly rated games in the intended genre on that platform, not only at games with a similar theme.

- Record what the benchmark titles actually do. Note the first minute hook, the core loop, how a session ends, what brings the player back, and how progress is shown.

- Check the visual bar on the same platform. Note camera, scene density, character and environment detail, interface style and how much motion and feedback a normal action produces.

- Check how those games are built and shipped. Note the delivery form, file or package limits, controls, save and account features, and any platform rule that would block review.

- Say what you could not verify. A store listing or search snippet does not prove how a game plays, so mark inferred mechanics as inferred.

## Read examples as genre skeletons

- Treat a game the user names as an example of a genre skeleton unless they ask for that theme. Extract the loop, pacing, automation or progression structure, then change the theme and setting.

- Name the skeleton back in one line before proposing. That line lets the user correct a misread example before any plan or build work starts.

- Borrow structure and standards from benchmark titles. Do not copy their art, text, characters or exact content.

## Set the depth bar before building

- Compare the proposal against the benchmark on depth. A playable concept needs a core loop with decisions, a progression line that changes play over time, enough content breadth to sustain repeat sessions, and a goal or story thread when the genre carries one.

- Reject your own shallow version before presenting it. A single repeated tap, one mode with no progression, or a menu of counters with no moment to moment play falls below the bar the benchmark sets.

- State the intended session length and total play length in the plan. Match them to the genre and to any length the user has set, and show where the hours come from instead of padding with grind.

- Split the plan into a first playable milestone and later systems. The milestone must already contain the core loop and the visual standard, not a placeholder scene with the real game promised later.

## Present the plan against the benchmark

- Show the benchmark first in a few lines, with named titles and the pattern they share. Then show how the proposed game meets that pattern and where it deliberately differs.

- Offer concept choices only after the benchmark. Each choice should name its hook, core loop, progression and visual form, so the user is choosing between real games rather than themes.

- Wait for approval of the plan when the user asked for a plan first. Do not start building on an unapproved concept to save a round trip.

- When the user rejects a concept or a first version as too simple, too single mode or not appealing, return to the benchmark and name which bar it missed. Change that bar in the next proposal instead of only changing the theme.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [TapTap developer docs](https://developer.taptap.cn/docs/skill.md) for TapTap publishing and build requirements. Carry the genre and platform questions into `browser.browse`, verify current rankings and ratings on TapTap itself, and check the rules in the docs rather than from snippets.

- [Bilibili Toy](https://www.bilibili.com/toy) for what Toy players actually open and replay. Carry the intended genre into `browser.browse` and verify play counts, entry limits and current submission rules there.

## Alternatives for better results

- Play or watch a full session of one benchmark title when listings leave the loop unclear. Ten minutes of real play settles pacing questions that screenshots cannot.

- Show a visual preview in the target orientation before writing an unapproved art direction into the game. A preview the user can reject cheaply beats a rebuild.

- Keep one clean current plan document as the design changes. Remove superseded systems and old story material instead of stacking new sections beside them.
