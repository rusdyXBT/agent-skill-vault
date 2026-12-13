<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# YouTube Thumbnail

> **Adaptasi script agent — instalasi 2026-12-11.**
> Sumber: https://github.com/charlie947/social-media-skills (`skills/youtube-thumbnail`),
> commit `10ca79c0ec0be0f7654d19cd4f0c86b6fa6ed23b`, branch main, diakses 2026-12-11.
> Lisensi MIT. Repo: 4.905 stars, 1.052 forks (saat audit); 2.710 installs tercatat.
> Hanya skill `youtube-thumbnail` yang dipasang dari repo itu — 16 skill lain di
> repo yang sama (voice-builder, post-writer, reels-scripting, dsb.) SENGAJA TIDAK
> dipasang karena di luar izin dan kebutuhan naskah.
>
> **Adaptasi wajib untuk script agent (aturan AGENT-NASKAH-INTI__2.md menang bila
> bertentangan):**
>
> 1. **Aturan "Face fills 30-50%" TIDAK berlaku untuk Example Lane (LS) dan
>    Example Lane (KH).** Wajah nabi/tokoh suci tidak pernah ditampilkan (INTI:
>    cahaya, dari belakang, atau narasi). Untuk LS/KH, focal point diganti
>    ilustrasi adegan, maskot/pencerita (bila sudah dikunci di character bible),
>    lanskap, atau cahaya — bukan wajah tokoh suci. Aturan wajah tetap berlaku
>    untuk lane lain (Example Lane/Example Lane pakai maskot; Example Lane/Example Lane
>    pakai wajah/karakter sesuai naskah).
> 2. **`AskUserQuestion` diganti `muse.create_options`.** Semua pertanyaan
>    pilihan di bawah memakai `muse.create_options` (atau tanya langsung di chat
>    bila pilihannya terbuka).
> 3. **Prompt gambar TIDAK wajib Gemini.** Upstream menulis prompt untuk Gemini
>    (Nano Banana). Di script agent, prompt diarahkan ke generator gambar yang
>    dipakai editor lane tersebut; sebut generatornya di brief. Isi prompt sama,
>    hanya target generatornya diganti.
> 4. **Teks thumbnail berbahasa Indonesia** (bukan British English upstream),
>    maks 3–5 kata, sesuai judul dan isi video. Teks tidak boleh menipu:
>    judul/thumbnail boleh memancing penasaran, isi video wajib meluruskan
>    (aturan INTI).
> 5. **Referensi visual per lane:** bukan foto kreator. Cek character bible
>    (`~/workspace/agent-naskah/bible-<lane>.md`) dan naskah terkait sebelum
>    memakai referensi visual apa pun. Maskot/pencerita Example Lane BELUM
>    DIKUNCI owner — jangan mengarang desainnya; tandai BELUM DIKUNCI bila
>    thumbnail membutuhkannya.
> 6. **Tidak ada wajah tokoh suci di thumbnail mana pun**, termasuk sebagai
>    referensi foto, bayangan wajah, atau siluet yang menyerupai. Untuk LS/KH
>    pakai cahaya, punggung/belakang, lanskap, kaligrafi, atau objek adegan.
> 7. Aturan lain upstream tetap berlaku: 1280x720 (16:9), 2 warna dominan,
>    1 focal element, kontras tinggi, maks 6 kata (ideal 3–5), tanpa teks kecil,
>    tanpa logo/teks di pojok kanan bawah.

## Codex and Claude runtime

- Use this skill in Codex or Claude with the tools actually available in the current task. `AskUserQuestion` examples describe the questions, not a required API: use an available question tool within its limits, or ask in chat. Reuse answers and source material already supplied. (Adaptasi script agent: pakai `muse.create_options`.)
- Work in the user-selected project. Read its `about-me.md`, `voice.md` and relevant brand files before personalised work. Confirm the intended author if files conflict or contain starter defaults. Ask for missing facts or run `voice-builder`; never inherit the maintainer's identity, accounts or private files. (Adaptasi script agent: untuk script agent, baca character bible lane dan naskah terkait sebagai ganti `about-me.md`/`voice.md`; `voice-builder` tidak dipasang.)
- Resolve bundled `references/` relative to this skill folder. For an explicitly requested profile refresh, read and update the canonical `about-me.md`, `voice.md` or `newsletter-voice.md` in place, preserving unrelated user facts and rules. Consumers must reread those canonical files. Use a new filename only for new deliverables that would collide with unrelated existing files. Installation alone never starts an interview or writes files. Do not write persistent learnings unless requested.
- Use supplied evidence first. Verify external claims through available search/source tools when needed. If a source or integration is unavailable, name the missing capability and offer supplied text/export input. Never invent facts, first-person experience, metrics or a successful tool run.
- Connect only services needed for the chosen route through the user's existing account. Never print credentials or overwrite connections. Drafting, saving and reviewing do not authorise publishing, sending messages or changing accounts.

## Visual completion state

This skill's image prompts are **prompt-ready**, not generated or visually reviewed assets. Keep its named image-generator workflow unless the user requests another generator. (Adaptasi script agent: generator default mengikuti editor lane, bukan wajib Gemini.) A missing image service does not block writing a prompt. When images are supplied or generated, open and inspect each export at full size and feed size (about 360px wide, 320px for thumbnails). Check exact copy, dimensions, clipping, legibility, brand colours, font appearance, logos and reference fidelity. Fix and re-inspect failed exports. Record any unavailable export or inspection as pending. An image prompt or raster export is not an editable design file.

## CRITICAL: Auto-start on load

When this skill triggers, go straight to Step 1.

## Step 1. Gather inputs

Check the project for a reference visual config. Look in this order:

1. `thumbnail-config.md` in the project root
2. `brand-kit.md` — look for a reference image path and brand colours
3. Character bible lane (`~/workspace/agent-naskah/bible-<lane>.md`) and the related naskah — for maskot, gaya visual, and what must NOT be shown
4. `about-me.md` — for the creator's name and positioning

If a reference visual path is stored, pre-fill it. Otherwise ask:

> Upload or provide the path to the reference visual you want used in the thumbnail (maskot, karakter, atau ilustrasi adegan — sesuai lane). Ideally a clear visual you plan to reuse across videos for brand consistency.

**Untuk LS/KH: jangan pernah minta atau pakai foto/referensi wajah nabi atau tokoh suci.** Referensi yang diminta adalah ilustrasi adegan, lanskap, cahaya, atau maskot/pencerita bila sudah dikunci.

Then ask with `muse.create_options` (pengganti `AskUserQuestion` upstream):

```
[
  {
    "question": "What is the video title?",
    "header": "Title",
    "multiSelect": false,
    "options": [
      {"label": "I will type the title", "description": "Type the full working title"},
      {"label": "Suggest one", "description": "Given the topic, propose 3 click-worthy titles first"}
    ]
  },
  {
    "question": "Emotional tone?",
    "header": "Tone",
    "multiSelect": false,
    "options": [
      {"label": "Shock / surprise", "description": "Wide eyes, open mouth, bold reaction"},
      {"label": "Curious / thinking", "description": "Slight smirk, raised eyebrow, gaze off-frame"},
      {"label": "Confident / direct", "description": "Eye contact, calm, assertive"},
      {"label": "Frustrated / strong take", "description": "Intense gaze, hand gesture, tension"}
    ]
  }
]
```

Confirm the title and promise against the video's supplied content. Do not invent a result, imply a demonstration exists, or use an unprovided face or brand mark. A missing reference visual leaves visual-based generation pending, while a composition brief can still be drafted.

## Step 2. Apply thumbnail best practices

Every thumbnail must follow these rules:

- **Face fills 30 to 50 percent** of the frame. Readable at small sizes. (**Tidak berlaku untuk LS/KH** — lihat adaptasi di atas: ganti dengan ilustrasi adegan/maskot/lanskap/cahaya sebagai focal point; tanpa wajah tokoh suci.)
- **3 to 5 words maximum** of large text. 6 if absolutely necessary. (Teks berbahasa Indonesia.)
- **Two colours dominate**. Brand primary + one high-contrast accent (yellow, red, cyan work well).
- **One clear focal element** besides the face. Tool logo, bold number, arrow, or prop. (Untuk LS/KH: focal element adalah ilustrasi adegan/objek/cahaya itu sendiri.)
- **High contrast** between face, text, and background. Test by squinting.
- **Text is not a sentence**. It is a hook phrase. Examples: "I fired my team", "Claude can now...", "Don't do this". (Untuk script agent: frasa hook bahasa Indonesia, contoh: "Jangan Lakukan Ini", "Rahasia Sumur Itu".)
- **No small text, no logos bottom-right** (watch time icon sits there).

## Step 3. Build the thumbnail brief

Output a concise brief the user can review:

```
THUMBNAIL BRIEF: [video title]
Composition: [face/visual position, % of frame, direction of gaze]
Text: "[hook phrase, 3-5 words]"
Text placement: [left, right, top, wraps around face]
Colour palette: [primary hex], [accent hex], [background hex]
Supporting element: [logo / prop / arrow / number]
Emotional tone: [tone from Step 1]
```

Then ask:

> Here's the brief. Say "generate" to output the image prompt or tell me what to change.

## Step 4. Output the image prompt

Once approved, output the image generation prompt in a code block:

```
Using the attached reference visual, generate a YouTube thumbnail at 1280 x 720 pixels (16:9).
Composition:
- Place [subject: face / mascot / illustration / landscape] [left / right / centre] filling [30-50]% of the frame (for LS/KH: illustration fills the frame, no sacred face)
- Expression / mood: [tone details — e.g., shocked with wide eyes and open mouth; for LS/KH: warm light, solemn atmosphere, no face]
- Gaze / direction: [direction — e.g., looking directly at camera / looking off-frame toward the text]
Text:
- Display "[hook phrase]" in large bold sans-serif typography
- Text colour: [hex]
- Text outline: [colour, thickness for readability]
- Text placement: [specific area]
Colour palette:
- Primary: [hex]
- Accent: [hex]
- Background: [hex] — [describe treatment: flat, gradient, blurred scene, etc.]
Supporting element: [specific description of the supporting visual]
Constraints:
- Subject must be clear and sharp
- Text must be readable at 320px wide (YouTube mobile size)
- No watermarks, no YouTube UI elements, no bottom-right corner text
- High contrast between subject, text, and background
- Never depict the face of a prophet or sacred figure (LS/KH); no face-hidden compositions for other lanes
```

Tell the user:

> Paste this into the image generator the editor uses, attach your reference visual, and generate at 1280x720. (Upstream: Gemini chat + Nano Banana. Adaptasi script agent: generator mengikuti editor lane, bukan wajib Gemini.)

## Step 5. Offer the next move

> Want me to outline the video next? Hook, mid, CTA from the thumbnail.

## Rules

- 1280x720 pixels (16:9). YouTube's native thumbnail size.
- Never include the reference visual path in the prompt itself — the user attaches the visual separately.
- Never allow more than 6 words of text, 5 is ideal, 3 is best.
- Face must always be a visible focal point, except LS/KH where the focal point is illustration/mascot/landscape and sacred faces are never shown. No face-hidden compositions for other lanes.
- Never use em dashes.
- Thumbnail text in Bahasa Indonesia unless the lane brief specifies otherwise. (Upstream: British English unless voice.md specifies otherwise.)
- If brand-kit.md is in the project, read it and use exact brand colours.
- Recommend the user keep a consistent thumbnail style across videos for channel recognition.
- Never depict the face of a prophet or sacred figure in any thumbnail, for any lane.
- Thumbnail text and imagery must not mislead about the video content: hook boleh memancing penasaran, isi wajib meluruskan (aturan INTI).
