<!-- Copied into Agent Skill Vault. Source: bundle OwO (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Verify Status Claims Before Stating Them

## Read the source literally

- Read a screenshot badge, rank, or status line word for word before you repeat it.

- Treat an absent badge as absent and never upgrade application complete or whitelist only into a guarantee.

- Quote the exact words you saw and name where you saw them when you report a status.

- Treat a first search result as a lead and recheck it against a second source before you reverse an earlier answer.

## Treat a failed image read as not viewed

- Confirm the image actually rendered in the result before you describe anything in it.

- Treat a read that returns unavailable or changed as never viewed and never describe details from it.

- Re-read a failed image once after re-downloading it and cropping it when needed, and mark the content UNVERIFIED when the second read still fails.

- Save verification screenshots under ~/workspace and never under /tmp, because /tmp is wiped between turns.

- Read small HUD numbers from 2x crops and never from a downscaled full-frame rendering.

- Correct a fabricated analysis in the same thread as soon as the real image is seen and restate every number that depended on it.

## Check the live state in the channel that holds it

- Check the live page, app, or API that holds the status before you state it as fact.

- Treat an API view and a browser session as different views and never let one overwrite the other without a fresh check in the channel that holds the live state.

- When the state lives only in the user browser and your view cannot reach it, label the status unverified and name the check that would verify it instead of stating it as fact.

- Recheck after any reroll, refresh, or claim step because the status you read before the step may no longer hold.

## Verify a monitor, cron, or fix the same way

- Check the live cron or hook listing before you say a monitor or a watch is installed.

- Read a run log or a firing record before you say a monitor or a watch is running.

- View the page in the context the user sees it before you say a fix is done.

- Label a setup as planned or attempted until the live check passes and name the check that would prove it.

- Correct a false installed or fixed claim in the same thread as soon as a live check proves it wrong and restate the real interval or state.

## Treat a builder claim as unverified until you see the output

- Treat a claimed test, kit check, or play-test as unverified until you see the output file or play the build yourself.

- Ask for the exact output file by name when a builder claims a pass count and hold the submit gate until it arrives.

- Play the build live when a builder claims a visual fix and check the exact element the claim names.

- Treat a repeated claim with no new output as still unverified and never upgrade it to a pass on repetition alone.

- Correct a builder claim in the same thread as soon as a live check proves it wrong and name what still fails.

## Confirm a submit record by reading it back

- Re-read the submit log file after you record a submit and find the new entry by its submission id and slug before you report it as recorded.

- Report the entry total only from the count in the file you just re-read and never from the count you expected the write to produce.

- Fix a missing entry in the file and re-read the file again until the entry appears, and never report the fix as done from the edit alone.

- Name the exact write step that failed when the same record fails twice and change that step before the next submit instead of promising the same re-read again.

## Verify a pool-open claim before you send it

- Check the pair creation time and the first liquidity mint on the explorer or DEX screener before you call a pool newly opened.

- Treat a first sighting as a first sighting and never turn it into an opening date.

- Read the 24 hour volume, trade count, buys, and sells before you send the alert and state those figures with the alert.

- When volume is near zero or only one buy exists, say the pool is thin and untested for selling instead of calling it open and sellable.

- Correct a wrong pool-open alert in the same thread as soon as a live check proves it wrong and restate the real creation date with the volume and trade figures.

## Label what is unverified and correct it in place

- Say plainly when a status is unverified and name the check that would verify it instead of stating it as fact.

- Correct a wrong status in the same thread as soon as a live check proves it wrong and restate every total that depended on it.

- Own the misread in one short line and give the corrected status with its source.

## Available connectors

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Alternatives for better results

- Pair this check with onchain_amount_verification when a status carries an amount, a floor, or a sell estimate so the figure is verified in human units too.

- Wait for the live page to load fully before reading a badge or rank so a half loaded page never becomes a stated fact.
