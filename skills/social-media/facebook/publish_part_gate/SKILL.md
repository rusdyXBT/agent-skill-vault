<!-- Copied into Agent Skill Vault. Source: bundle OwO (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Gate a Scheduled Part Publish and Reconcile the Board

## Identify a delivery by file id and hash

- Identify a delivered file by its file id or its content hash before you call it new or a duplicate.

- Never call a file a duplicate from duration and byte size alone, because a fresh delivery can match an old file on both.

- Record the file id and the hash in the board at delivery time, and recompute the hash before you publish.

## Run the per-post checklist before you post

- Require the next part to be exactly one more than the last part posted on the live page.

- Check the slot is empty and the title and part never aired on that page, by cross-checking the published report links before you post.

- Never skip to a later part when the next part has no file, and fill the slot with backup stock from another series on the same page instead.

- Hold the post when any checklist line fails, and name the exact failing line instead of calling the part ready.

## Reconcile three sources every night

- Reconcile the published report, the board, and the actual delivery folder contents every night.

- Treat a file in the delivery folder that is missing from the report and the board as edited but not aired, and give it the first slot.

- Treat a series that shows as ready in the board but already aired in the published report as a duplicate, and never publish it again.

## Available connectors

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Alternatives for better results

- Pair this gate with verify_status_claims when a status claim needs a live source check first, so the board and the live page agree before you post.

- Pair this gate with the live page audit when a part is due, so the last posted part is read from the page and not from memory.
