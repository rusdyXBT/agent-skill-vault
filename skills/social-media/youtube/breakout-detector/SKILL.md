<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Breakout Detector

## Ask for the inputs

- Ask for the channel by handle, URL, or ID.

- Use a 730 day look-back by default and 45 to 100 days for young channels.

- Ask whether to cover long-form, Shorts, or both.

## Find the breakout

- Work without any API key and say so in the output, gathering view counts from the creator or from public video pages instead.

- Sort the videos by publish date and compute a rolling median of the previous 5 to 10 videos.

- Mark a video as a breakout when it reaches at least 3 times that rolling median, especially when the videos after it stay higher as a new baseline rather than a one-off spike.

- Say clearly that these are today's view totals, not views at the time, because older videos had longer to grow.

- Read the channel's public Social Blade page when the subscriber growth curve matters and say the figures came from there.

- Pick the main breakout plus up to 2 smaller ones.

## Reverse-engineer what changed

- Compare each breakout with the 5 videos before it across topic, title, thumbnail, length, hook, format, and posting time.

- Read the first 20 seconds of each transcript for the hook.

- Study the breakout video's screenshots or key frames where you can see them.

- Note what stayed after the breakout and whether the creator repeated the winning pattern.

- Stop at what you have when data is missing and say what is missing instead of inventing it.

## Deliver the result

- Build a chronological chart of views per video with the breakout marked in one accent colour, plus a table comparing before, breakout, and after.

- Give 3 patterns adapted to the creator's brand, never copied wording.

- Save notes as `research/breakout_<channel>_<YYYY-MM-DD>.md`.

- Hand a full creative breakdown of the breakout video to the viral-reverse-engineering skill.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube](https://www.youtube.com/) for opening public video pages to confirm titles and view counts.

- [Social Blade](https://socialblade.com/) for the channel's public subscriber growth curve when that matters.

## Alternatives for better results

- When the creator supplies only recent videos, run the detector on that shorter window and label the result a recent window read rather than a full breakout history.
