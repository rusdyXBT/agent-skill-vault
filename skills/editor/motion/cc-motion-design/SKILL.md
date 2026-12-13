<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Motion Design for Visual Prompts

## Use this skill

- Use this skill when you write a visual prompt for a scene and you need to specify how things move in that scene.

- Use it to set timing and staging and anticipation for one moving element or for several elements that move together.

- Use it for entrances and exits and for feedback moments such as a press or a success or an error state in a scene.

- Use it to pick a motion personality for a scene so the movement matches the tone of the script.

- Do not use this skill to edit video or to render a video file.

- Do not offer or install a render tool or a hosted motion engine when the user asks for a file.

- When the user asks for a rendered file such as MP4 or GIF or Lottie JSON, say that rendering is out of scope for this skill and ask the owner how to proceed.

## Decide the motion before you write the prompt

- Name the feeling the viewer should have before you choose any movement.

- Name the micro story of the scene as setup then action then resolution.

- Name the hero element and keep every other element subordinate to it.

- Pick one motion personality for the whole scene and apply it consistently.

- Choose Playful for fun and bouncy movement with durations from 150 to 300ms and overshoot from 10 to 20 percent.

- Choose Premium for elegant and minimal movement with durations from 350 to 600ms and no overshoot.

- Choose Corporate for clean and professional movement with durations from 200 to 400ms and overshoot from 0 to 3 percent.

- Choose Energetic for bold and dynamic movement with durations from 100 to 250ms and overshoot from 15 to 30 percent.

- Define one signature easing curve and use it for most of the movement in the scene.

- Define three durations for quick and standard and slow movement and use only those three.

- Define one entrance pattern and reuse it for every element that enters the scene.

## Specify timing and easing in the prompt

- Give every movement a duration that matches its element type.

- Give micro feedback such as a tooltip a duration from 80 to 120ms so it feels instant.

- Give a button press or a toggle a duration from 120 to 180ms.

- Give an icon transition a duration from 150 to 250ms.

- Give a card entrance or exit a duration from 200 to 350ms.

- Give a modal or dialog a duration from 300 to 400ms.

- Give a page transition a duration from 400 to 600ms.

- Give a dramatic reveal a duration from 600 to 1200ms.

- Scale duration with distance by using the base duration for 100px and multiplying by 1.3 for 200px and by 1.6 for 400px.

- Make entrances 30 to 50 percent longer than exits because the viewer cares more about what appears.

- Use decelerating easing for entrances so the movement starts fast and lands gently.

- Use accelerating easing for exits so the movement starts gently and leaves fast.

- Use easing that is smooth at both ends for movement that stays on screen.

- Use sine based easing that is smooth at both ends for looping ambient movement.

- Never use linear easing for spatial movement and reserve linear easing for spinners and progress bars only.

- Read the full duration and easing tables in [timing-easing-tables.md](reference/timing-easing-tables.md) when you need an exact curve or a material based adjustment.

## Build anticipation and follow through

- Add a small movement in the opposite direction before the main action so the viewer can anticipate it.

- Keep anticipation to 100 to 200ms and to 10 to 20 percent of the main action.

- Add follow through after the main action so the element overshoots slightly and then settles.

- Add secondary motion such as a shadow that moves or an icon that shifts so the scene feels rich.

- Add ambient motion such as a subtle pulse or a slow gradient shift so the background feels alive.

- Describe all three layers in the prompt and name the primary layer and the secondary layer and the ambient layer.

- Skip anticipation for micro feedback shorter than 150ms.

- Read the 12 Disney principles adapted for motion in [disney-principles.md](director/disney-principles.md) and the narrative structure in [narrative-structure.md](director/narrative-structure.md) when a scene needs a stronger story arc.

## Choreograph several elements

- Lead with the hero element and let it enter first or move most prominently.

- Make all elements enter from the same direction or from a shared origin.

- Move ambient elements in the opposite direction to the hero at 20 to 30 percent of the hero speed.

- Keep any single movement shorter than one third of the screen unless you add an intermediate keyframe.

- Keep no more than one third of the elements in active motion at the same time when three or more elements are present.

- Keep total stagger under 500ms for the whole sequence.

- Use a micro cascade with 20 to 40ms between items for lists and grids.

- Use a standard stagger with 50 to 100ms between items for cards and panels.

- Use a dramatic stagger with 100 to 200ms between items for hero sections.

- Read the full choreography rules in [choreography.md](director/choreography.md) and the multi element recipes in [multi-element.md](patterns/multi-element.md).

## Match emotion to movement

- Match joy to bouncy arcs that curve upward with ease out back easing and durations from 200 to 400ms.

- Match calm to smooth flowing curves with sine easing and durations from 500 to 1000ms.

- Match urgency to sharp straight lines with ease out easing and durations from 100 to 200ms.

- Match sadness to slow downward drooping curves with durations from 600 to 1200ms.

- Match surprise to sudden radial expansion with ease out expo easing and durations from 150 to 300ms.

- Match elegance to slow controlled long arcs with durations from 400 to 700ms.

- Treat angular paths as tense and curved paths as friendly and diagonal paths as purposeful.

- Read the full emotion map in [emotion-mapping.md](director/emotion-mapping.md) and the personality archetypes in [motion-personality.md](director/motion-personality.md).

## Check the prompt before you finish

- Check that every important state change combines opacity with position or scale and never relies on opacity alone.

- Check that the prompt names one primary property for each movement and at most two secondary properties.

- Check that heavy elements such as modals use durations from 300 to 500ms with no overshoot.

- Check that medium elements such as cards use durations from 200 to 350ms with overshoot from 3 to 5 percent.

- Check that light elements such as tooltips and badges use durations from 80 to 200ms.

- Check the scene against the full checklist in [quality-checklist.md](reference/quality-checklist.md).

- Fix a robotic feel by adding easing curves and arc paths.

- Fix a slow feel by shortening the duration and using ease out.

- Fix a flat feel by adding shadow motion and background life.

- Fix a distracting feel by applying the one third rule and reducing amplitude.

- Read the fixes in [troubleshooting.md](reference/troubleshooting.md) when a movement still feels wrong.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the owner for the target emotion and the motion personality when the script does not state them, because those two choices drive every timing decision.

- Describe movement in plain words with numbers for duration and distance in the visual prompt, so an animator or a video agent can follow it without guessing.
