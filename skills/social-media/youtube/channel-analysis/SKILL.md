<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Channel Analysis

## Ask for the inputs

- Ask for the channel by handle, URL, or ID, and ask whether it is the creator's own channel or a competitor.

- Use the last 60 days for the creator's own channel and 90 days for a competitor unless the creator asks for another range.

- Ask whether to cover all videos or only the top 10 to 15 by outlier score, and whether to cover long-form, Shorts, or both.

- Ask one question at a time when something is missing.

## Partial mode without an API key

- State clearly in the report that the analysis is partial because no YouTube API key is used here.

- Never ask the creator for an API key and never store one.

- Gather the numbers from the creator or from public video pages instead of from an API.

## Gather the data

- Ask the creator for the numbers you need, such as views, likes, comments, and duration for each video in range, or work from a list of video URLs they supply.

- Compute each video's outlier score as its views divided by the median views in the window.

- Split the videos into winners at 2 times the median or more and the rest.

- For every winner plus about 5 average videos, read the first 20 seconds of the transcript and note the hook and the structure.

- For the top 1 to 3 winners, ask the creator for screenshots or key frames so you can judge format, visuals, and packaging.

- Read the comments on the top 2 winners and note what people quote and how they feel.

- Never invent numbers, and add a missing data note whenever a figure is unavailable or a video is private.

## Analyze winners against the rest

- Compare topics, hooks, formats, titles and thumbnails, length, publish timing, and the non-obvious patterns that all winners share and no average video has.

- Back every insight with at least 2 example videos as proof.

## Deliver the report

- Build the report as an artifact with a headline insight, a winners table with thumbnails and links, sections for topics, hooks, formats, and non-obvious patterns, and 3 video ideas that fit the creator.

- Save the raw notes as `research/<channel>_<YYYY-MM-DD>.md` so the hook-machine skill can reuse them.

- Offer a recurring refresh every 2 weeks only when the creator asks for it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube](https://www.youtube.com/) for opening public video pages to confirm titles, view counts, and descriptions.

## Alternatives for better results

- When the creator supplies only a few videos, analyze those deeply and label the result a sample read rather than a full channel analysis.
