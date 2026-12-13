<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# YouTube Shorts

A Short cut out of a long video is not a clip of the best moment. It is a moment that survives without the video around it, which is a much smaller set.

## Pick the moments

- Read the transcript of the long video and find spans of 20 to 55 seconds where all three tests pass.

- Keep only a span that opens on a complete thought, so a first sentence that needs the previous minute disqualifies it.

- Keep only a span that contains a turn, such as a claim followed by something that complicates or proves it.

- Keep only a span that ends on a line rather than trailing off.

- Rank the candidates and show the user the top five with timecodes and first lines so they can reject one without reading the whole transcript.

## Write each Short

- Write a new first line because the long video's line assumes context this viewer does not have.

- Score the new first line against the hook-machine rubric and keep the best version.

- Write on-screen text for the first two seconds using different words from the spoken line.

- Add a loop point by naming what the last line sets up so the first line answers it.

- Add a vertical framing note that says what gets cropped out of a 16:9 frame and whether that matters.

## Example Lane ceramah rules

- Select moments only because this skill never edits video and never writes a transcript from memory.

- Record the source link, the timestamp of the core part, the reason that part was chosen, the hook, the caption, and the credit for the source channel for every pick.

- Leave subtitles to the editor, who builds them from a transcription of the original audio.

- Never replace the ustadz voice with AI narration.

## The gate

- Publish nothing from this skill because this skill writes and the user publishes.

- End every output in a block the user can copy.

- End every run by asking whether to ship it or change it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube](https://www.youtube.com/) for opening the public page of the source video to confirm its title and link.
