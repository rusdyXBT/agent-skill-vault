<!-- Copied into Agent Skill Vault. Source: bundle OwO (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Verify a Roblox Rojo Publish Before You Call It Done

## Build only from audited repo assets and author the files in a recorded session

- Send the 3D denah to the user before the build starts, because a denah sent after the build cannot stop a wrong layout.

- Build the world only from textures and assets in the user repo and from Toolbox assets that passed the same audit, and never generate world shapes with a generator, because generated shapes read as empty boxes to the user.

- Cross-check every repo asset file with an independent Lune script census before you use it, and never trust the audit tool script count alone, because the tool missed a live script in SkinRod and reported zero scripts for a file that held 320.

- Write the project file and the play data file with the write tool or the edit tool inside a recorded session, and never ship a file a generator script made, because only lines typed through write or edit count as agent written.

- Check whether the build entry reads default.project.json before you ship it, and delete the file when the entry does not use it, because an unused generated file still counts against the dossier.

- Define every MaterialVariant in the project file and never create one from a server script, because the server cannot write BaseMaterial and dies at the first line.

- Rebuild the place file with Rojo after the last code change, and revert every temporary value before the build, because the live place keeps the value that was in the file you built.

- Run the official kit dossier before you publish and require agent written coverage at or above 30 percent, and treat a lower figure as a blocked publish even when the harness passes.

- Confirm the seal you cite contains the session that built the version you publish, and verify the seal server side before you cite it, because a seal that holds only an older session does not cover the new build.

## Read a small subset before you place assets

- Read a small subset of the repo assets you plan to place before you place any of them and check the real shape and size of each one.

- Place assets only from the subset you read and measure support and floating and collision for the placed set before you publish.

- Require full support and zero floating parts and zero collisions before you publish and fix the layout when any of those measures fails.

- Render the placed subset and read the render yourself before you publish and fix what the render shows.

## Prove startup offline, render the built place, and read the live error report first

- Run the startup simulation harness against the real server code before you publish, and require it to fail on known bad code and pass on fixed code.

- Render the built place file with the renderer tool at workspace renderer-tool render.sh before you publish and look at all three shots, because a part count and a script count cannot show a black floor or a missing world.

- Treat a render as a geometry check only, because the renderer draws fallback shapes and reads zero percent of real meshes, and never call a render a proof that meshes look right.

- Check the Creator Dashboard Error Report first whenever the live place is empty while offline checks pass, and read the exact failing line before you guess at another cause.

- Treat a harness pass as a startup check only, because it does not prove client rendering, live physics, real input or phone performance.

## Keep the HUD out of the phone button zones

- Keep every HUD element out of the bottom right jump zone and the bottom left joystick zone, and move panels clear of both zones instead of letting a panel sit where a thumb must tap.

- Check every HUD element against every other HUD element for overlap on a live phone screenshot, and never from a harness pass alone, because the harness checks code and numbers and does not judge visual neatness on the phone.

## Verify the live build on the phone before you call it done

- Publish with the Roblox connector helper and confirm the new place version number before you tell the user anything is ready.

- Ask the user to play test on their phone, because Roblox Studio cannot run on this virtual machine and the phone is the only live check.

- Save every verification screenshot under your workspace folder and never under the temporary folder, because the temporary folder is wiped between turns.

- Correct a readiness claim in the same thread as soon as a live screenshot proves it wrong, and name the exact defect the screenshot shows.

## Available connectors

- Roblox for publishing a built place file through Open Cloud and reading universe metadata.

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Websites

- Roblox Creator Dashboard for the Error Report and place versions.

## Alternatives for better results

- Pair this check with verify status claims when a builder also claims a kit pass or a play test, so the output file gate closes beside the publish gate.

- Send the 3D denah and the render before you publish when the user ordered a map from repo assets, because the denah and the render catch a wrong layout and a blind publish before the phone test.
