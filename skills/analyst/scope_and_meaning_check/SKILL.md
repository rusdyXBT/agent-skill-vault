<!-- Copied into Agent Skill Vault. Source: bundle Analyst (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Scope and Meaning Check

## Classify the intent first

- Decide whether the user is asking how something works, asking what could be done with something, or asking you to build or decide. Answer a curiosity question as a question and offer at most one next step.

- Treat a short rejection as closing that line of proposal. Do not repackage the rejected option under a new name in the same analysis.

- Clarify an ambiguous instruction before treating it as approval, especially when it appears to rename you, change your role, or hand you work meant for someone else. Material prepared for another person is not an instruction to change your own assignment.

## Lock the bounds before analysing

- Write the bounds at the top of your working notes before generating candidates. Include the goal, the budget, the time available, the devices and tools actually at hand, and anything the user said is off limits.

- Check every candidate against each bound before presenting it. Drop a candidate that needs equipment, capital, skills or access the user does not have, rather than presenting it and letting the user find the mismatch.

- Treat tools and equipment as operating assets unless the user explicitly offers them for sale. Do not propose selling, renting out or consuming an asset the user is asking how to put to work.

- Ask at most three questions when a missing fact would change which candidates survive. Label every other gap as an assumption and show the calculation behind any number you present.

## Verify ownership and inclusion

- Include a known project, page, store, audience or asset in a new decision only when the user explicitly puts it in scope for that decision. Knowing about something is not permission to use it.

- Verify who owns each asset before building a case on it. Work you produced as a test or for someone else does not make that thing the user's asset.

- Keep separate projects separate in the output. Name what you excluded and why in one line so the user can pull it back in if they want it considered.

## Research meaning before designing

- Look up what a name or term actually means in its field before drawing concepts from its literal words. A term of art, a slang word and a coined name each need their real usage checked first.

- Break the name into its words and record the meaning of each one. Represent every meaningful word in the concept, and drop an element that only matches a misreading of the name.

- State the meaning you found and the concept it leads to before producing variants. When the user rejects a design direction but still wants the design, ask which element or reference to change instead of guessing another direction.

- Change the concept, not only the rendering, when the user rejects the idea itself. A cleaner version of a rejected concept is still the rejected concept.

## Present inside the frame

- Lead with the bounds you applied and the recommendation that survives them. Separate facts, assumptions and recommendations so the user can judge the idea without first correcting the frame.

- Label prepared or background work plainly and keep it apart from the live thread. Do not drop an unrelated result into the middle of another topic without saying what it is.

- Acknowledge a frame mistake in one line, correct it, and move on. Do not mirror frustration or lecture about the correction.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pair this check with the domain skill for the task itself, such as market research for a business choice or logo design for a mark. This skill locks the frame and the domain skill does the work inside it.

- Search memory with `muse.memory_search` for stated bounds and exclusions before asking the user to repeat them.
