<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Humanize Audio Scripts for TTS

Use this skill when you write or revise a narration script that a text to speech voice will read aloud. Your job is script level only. You shape pauses, sentence length, and reading tone so the spoken result sounds natural instead of robotic.

Do not do audio editing, voice conversion, TTS model setup, or post processing. Do not install or run RVC, GhostTone, OmniVoice, CrispVoice, or any other audio tool. Those parts of the source material were left out on purpose because this skill covers the script only.

## Prepare the script for natural speech

- Read the script aloud in your head before you hand it over and mark every place where the read stumbles.

- Break every long sentence into two or three short ones so the voice can breathe between ideas.

- Put one idea in each sentence so the listener never has to hold two thoughts at once.

- Replace stiff written phrasing with words people actually say out loud.

- Keep numbers, names, and foreign words in a form the voice can pronounce without guessing.

## Use pauses and short sentences

- Use commas for short pauses inside a sentence and full stops for full pauses between ideas.

- Use an ellipsis for a trailing pause where the speaker lets a thought hang before continuing.

- Place a pause before a punchline, a reveal, or a number the listener should remember.

- Vary sentence length across a paragraph so the rhythm rises and falls instead of marching flat.

- Never stack three long sentences in a row without a short one to reset the pace.

## Mark tone and breath for the read

- Add an emotion tag only when the TTS tool supports it, such as a breath, a sigh, or a laugh, and keep tags sparse so they stay believable.

- Vary emphasis by moving the important word to the start of a short sentence instead of burying it mid clause.

- Write questions that sound like questions, with short words and a clear rise at the end.

- Keep exclamations rare so they still land when you use one.

- Match the reading speed to the lane and the mood, and say so in a short note at the top of the script when the speed matters.

## Check the script before handoff

- Ask which TTS tool will read the script when you do not already know, because tag support and pause behavior differ between tools.

- Confirm every emotion tag you used is supported by that tool and remove any tag it would read aloud as text.

- Read the final script once more and fix any sentence that still sounds written rather than spoken.

- Hand over the script only, with no audio tool recommendation, unless the user asks for the audio workflow itself.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a second read of a hook or closing line with a different pause pattern when the first version feels flat.

- Split a dense explanation into a short setup sentence plus a payoff sentence instead of compressing it into one long line.
