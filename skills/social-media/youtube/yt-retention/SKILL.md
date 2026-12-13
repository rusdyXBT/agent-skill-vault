<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# YouTube Retention

The retention graph is the only honest feedback YouTube gives you. Almost nobody exports it.

## Get the export

- Ask the creator to export the audience retention data from YouTube Studio by opening a video, then Analytics, then Engagement, then the retention chart, then the download icon, then Audience retention.

- Run the helper with `python3 scripts/retention.py retention.csv --duration 600` and replace the duration with the real video length in seconds.

- Add `--json` when you need machine-readable output.

- Run the helper only on local files the creator supplies and never upload their export anywhere.

## Read the three problems

- Treat the first 30 seconds as the hook leak and fix the first 15 seconds of script first, never the edit, because a hook leak under 25 percent is healthy.

- Treat single steep drops as cliffs and read what was being said at each cliff so the fix names a moment, not a vague feeling.

- Treat a steady bleed across the middle as slide and fix it by cutting, not by rewriting.

- Name the single biggest leak and one change for it before offering anything else.

- Say the video is fine and the problem is packaging when the hook leak is healthy and the slide is flat.

## Limits of the helper

- Transcript mode uses the local SRT parser in `scripts/srt_cues.py`, so passing `--transcript transcript.srt` works and names what was said at each cliff. The parser reads standard SRT blocks, joins multi-line cue text with a space, and accepts a comma or a dot in milliseconds.

- Run the helper without the transcript flag when you have no transcript file, and read the cliffs from the chart positions instead.

## The gate

- Publish nothing from this skill because this skill writes and the user publishes.

- End every output in a block the user can copy.

- End every run by asking whether to ship it or change it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube Studio](https://studio.youtube.com/) for exporting the audience retention data for a video.
