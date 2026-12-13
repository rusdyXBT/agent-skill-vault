<!-- Copied into Agent Skill Vault. Source: bundle OwO (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Summarize X Links Through the Working Reader

## Route X reading to the path that works

- Find Simularbox with `muse.connector_search`, read its connector doc, and use its verified box browser route first for X posts.

- Treat an Agent Reach NEED_LOGIN result for X as a switch signal to this route, not as a request for the user to log in, whenever the box route is available.

- Take the full post text from the navigation result in the same invocation, because a later read call may not share that browser session.

- Never retry an X login through Agent Reach or the local browser when the box route is available, and never ask the user to paste a password or key in chat.

- Keep Agent Reach for the platforms it already reads well, such as YouTube, GitHub and Reddit, and route X posts to the box.

- Report the exact blocker and the paths already tried when the box route fails, instead of looping through login screens or screenshots.

## Read bulk lists without losing count

- Count the incoming links before you start and keep a running tally of read, failed and duplicate posts.

- Read every post before you summarize, and name any post you could not read instead of silently dropping it.

- Extract outbound links from the full post text and deduplicate them by their final destination.

- Give each kept link a short name and one plain line on what it is for, based on the post and the destination rather than the post claim alone.

- Summarize posts with no useful outbound link in one line each so the bulk count still reconciles.

- Deliver a summary file when the user asks for one, and state the post count, the unique link count and the failure count beside it.

## Present links in the locked list shape

- Open with the category header the user named, such as a purpose heading, before any list item.

- List one item per line as a numbered name, a plain separator and the full link.

- Never send titles without their links or links without their names when the user asked for a link list.

- Keep explanation out of the list itself, and put any short purpose note after the link on the same line.

- Group links under separate category headers when they serve different purposes, and keep each group numbered from one.

## Available connectors

- Find Simularbox with `muse.connector_search` for the verified box browser route that reads X posts in full without an X login.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for a screenshot of the post only after the box route fails, and mark anything read from the screenshot as partial.

- Split very large batches by category before reading when the user already named the purposes, so deduplication and grouping happen in one pass.
