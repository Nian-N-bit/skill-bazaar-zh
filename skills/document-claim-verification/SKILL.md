---
name: document-claim-verification
description: "Verify claims about a document the user supplied against its full text and scope layers before reporting contradictions, so layered plans are not misread as conflicting. Use when analysing or reviewing a user plan, spec or draft, and when relaying another model's analysis of one."
---

# Verify Document Claims

## Map the scope layers first

- Read the document the user supplied before judging it, including its decision tables and scope definitions. A long document can be searched and read in parts, but a claim about the whole document needs the whole text searched.

- Record each number, name and rule with the layer it belongs to before comparing any two of them. Common layers are a first release against a full outline, a single session against total content, an early milestone against later unlocks, and a summary table against the detailed section it summarises.

- Treat a smaller set inside a larger set as layering until the text proves otherwise. Six items at launch inside ten planned in total, or four chapters at launch inside a six chapter outline, is a scope split rather than a contradiction.

- Check whether names differ because they belong to different layers. A per session opponent, a chapter boss and a final boss can carry different names without conflicting, and the open question is then how the layers map to each other.

## Prove a contradiction before reporting one

- Locate both passages that are said to conflict, with their section or line, before calling anything inconsistent. If only one side can be located, report an open question rather than a contradiction.

- Search the full text for a defining or layering passage before reporting an absence. A claim that the document never says which items are in the launch set fails if a decision table or an early section lists them.

- Confirm both passages use the same layer and the same definition. Different totals for different layers, or a range in one place and a fixed split of that range in another, need the arithmetic and the layer checked before they count as a conflict.

- Separate three kinds of finding in the report. Confirmed conflicts carry both locations, layering that only looks like a conflict is explained as layering, and genuinely unspecified mappings are asked as questions.

- Reserve proven language for checked findings. Words that claim the evidence is settled raise the cost of being wrong.

## Recheck relayed analysis against the original

- Treat contradiction claims from another model, a subagent or a summary as leads to verify, not as findings to repeat. Recheck each one against the original text before it reaches the user.

- Expect segmented reading to lose cross references. When a long document is fed to another model in parts, its claims about missing definitions and conflicting totals are the least reliable part of its output.

- Name the model and thinking level that actually produced an analysis when it differs from what the user asked for. A downgrade after a timeout or an exhausted quota is stated in the report itself, with the option to rerun at the requested level.

- Correct a wrong claim about the document in the same thread as soon as a recheck finds it. State which claims were wrong, what the text actually says, and which findings still stand.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Build a short claim table for a long plan, one row per number or name with its layer and location. Most apparent conflicts resolve or sharpen at that step.

- Keep one clean current version of the plan as decisions change. Removing superseded material prevents old layers from reading as contradictions later.
