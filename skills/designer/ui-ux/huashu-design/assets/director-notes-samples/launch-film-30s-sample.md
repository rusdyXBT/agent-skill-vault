# v5 · "Markdown is the new typewriter."

> Director's Notes sample for the **huashu-md-html v2.0** launch film
> 30 seconds · 1920×1080 · 25 fps · no voiceover
> Director: huashu-design (acting as Apple-tier launch film director)
> Composer: TBD (target: Max Richter / Ólafur Arnalds / Jóhann Jóhannsson minimal-cinematic register)
> Color base: ivory white #FAFAF6 · ink #1A1A1A · terracotta #C2410C
> Type: Newsreader (display + body) · JetBrains Mono (interface) · Noto Serif SC (中文)

This sample is organized as thesis, visual/audio system, story arc with a 13-shot table, and production summary. The complete shot-by-shot specs, system tables, and production commands are in the detail files listed at the end — open those when implementing, or when judging the depth a director's-notes deliverable should reach. The climax is the slogan reveal at 24.2–27.2s; 22.5s is tension build, 29–30s resolution.

## Director's statement

This is not a feature-tour film. Most SaaS upgrade videos use the camera as a slide deck — open, six features slide past, logo, slogan — and the viewer remembers "another AI-looking page." This film tells one story:

> **「md 是源代码，万物是产物。」** — md is the source; everything else is product.

Markdown is not "a lightweight document format," it is the source of writing; html, docx, pdf, epub are downstream products of that one source. v2.0 extends the product chain from 4 to 6 — what grows is not a feature list but the source's radius of influence. If the viewer remembers one thing, it is "原来 md 才是源代码" (so md is the source code). Features remembered are a bonus.

Positioning: **"Markdown is the new typewriter."** A 30-second film about source-of-truth thinking, made for designers who write and writers who design.

First principle, from which every other decision derives: **a typographic film about "the source," whose hero is the two characters `md.` plus a terracotta period.** If a decision cannot be traced back to that sentence, cut it.

### References, and the one rule each contributes

- **Apple, "Designed by Apple in California" (2013, Mark Romanek):** pure white + serif says "a design about design," pacing slower than reading speed forces the viewer to stay, and the whispered voiceover shares rather than sells. With no voiceover here, typography and timing carry those principles at 200%.
- **Apple Silicon launch films (M1/M2/M3, 2020–2024):** typography can dance. The hero is not the product UI but `md.` — it must be the protagonist for 30 seconds, in 13 states across 13 shots while keeping one core glyph.
- **Anthropic brand language (2024–2026):** terracotta + serif + geometric abstraction as the anti-slop template — a tech company that looks like a Penguin Classics philosophy book. Inherited here but more restrained: terracotta is accent only (<8% of frame, <10% for the whole terracotta family), the rest ivory and ink.
- **Penguin Classics (Romek Marber's 1961 grid):** typographic courage — a cover can be large serif, one black rule, no illustration. The slogan reveal (24–29s) is that language: ONE SOURCE. / SIX FORMS. are not decoration, they are the picture.
- **Pentagram (Paula Scher / Michael Bierut):** information architecture — distances between text, text and edge, and size ratios are mathematics, not instinct. Source of the grid system below.
- **Kenya Hara, 《白》 (2008):** "白不是颜色，是一种感受性" — white is not a color but a sensibility. The true protagonist is the ivory surrounding `md.`; every shot keeps ≥60% negative space, and the negative space is content, not unfilled area.
- **Massimo Vignelli:** "If you can design one thing, you can design everything." No per-shot font or radius improvisation: all 13 shots share 10 colors, 3 fonts, 4 easing curves.

### Audience (planning assumptions, percentages unsourced)

- **A · Existing v1 users (~60%):** must learn within 30s that capability 5 (md → print-grade PDF) and 6 (md → standard EPUB) are new, and that their quality is professional, not a wkhtmltopdf wrapper. Shots 08/09 carry ★ NEW tags plus visible proof details — print crop marks, an Apple Books frame.
- **B · AI-native creators who have heard of the tool but not used it (~25%):** must grasp that md should be their source of truth and six downstream formats take one command. Shot 04 shows PDF/DOCX/PPTX/XLSX/EPUB/HTML being absorbed into md.
- **C · Unfamiliar designers/editors/publishers (~15%):** leave with "this maker has a publisher's taste, unlike other AI tools." The anti-slop checklist exists for them.

### Rhythm

Apple pacing is not uniform: **slow — accelerate — peak — release.** 0–3s slow entry, characters breathing one by one; 3–6s first acceleration as `md` is born and six file cards fly in; 6–22.5s second acceleration, six capabilities without letting go; 22.5–27.2s peak (convergence, then slogan); 27.2–30s release into the capability map, brand stamp, and a faint piano tail. Emotional beats: first keyboard click ~2.2s (entry), `md` born 3.0s (first awe), six cards absorbed ~8.0s (first "md is the source" click), first NEW tag 17.7s (old users' "oh"), convergence 22.5s (tension), SIX FORMS. lands 27.2s (climax), md stamp alone at 30.0s (resolution).

### What this film does not do

No purple gradients (the training-data formula for "tech," cyber slop by 2026); no emoji as icons; no SVG people/hands/abstract figures (always wrong proportions); no Inter/Roboto/Arial as display; no cyber neon or #0D1117 dark-blue; no stacked effects — blur/glow/particles twice is decoration, three times is slop; no Lorem ipsum — every dummy text is real readable copy; no stock photos (it is about typography, not lifestyle); no player chrome (progress bar, timecode, copyright strip) that would collide with the external player; and `md` never looks identical twice — 13 states, one glyph.

## Visual system

### Palette — 10 colors, each with a job and a frame-share cap

| Name | HEX | Role | Cap |
|---|---|---|---|
| Ivory paper | #FAFAF6 | main ground, warm white | 60–70% |
| Mist | #F2EDE4 | secondary ground under cards | <15% |
| Mica | #E6E1D6 | hairlines, dividers, card borders | <5% |
| Smoke | #6B6B6B | secondary text, metadata | <5% |
| Cinder | #3D3530 | secondary dark, brown-black | <10% |
| Ink | #1A1A1A | main black, main text | 20–25% |
| Charred | #2A2620 | deepest brown-black, cover cards | <5% |
| Terracotta | #C2410C | main accent | 5–8% |
| Terra Hot | #E55D21 | highlight, only the NEW-tag flash | <1% |
| Terra Deep | #8B2D08 | terracotta shadow variant | <1% |

Iron rules: no color outside these 10 in any shot ("just a little cold gray this once" is banned); terracotta family totals <10% of frame; text only in Ink / Cinder / Smoke / Terracotta (reversed ivory/mica on dark cards excepted).

### Type

Newsreader for display and body, JetBrains Mono for interface labels, Noto Serif SC for Chinese. Scale: Display XXL Newsreader 700 (slogan, 168px in the shots, tracking −0.035em); Display XL 700 48px capability numbers (−0.020); Display L 600 hero `md` up to 480px, smaller at stamp sizes in later shots (−0.040); Display M 600 chapter titles 32–44px (−0.015); Body L 400 essay 18–22px; Body M (zh) Noto Serif SC 500 20–26px (+0.04); Italic Newsreader for quotes/subtitles (+0.01); Mono S JetBrains Mono 500 labels/counters (+0.18); Mono XS 700 11–14px NEW/version chips (+0.22); caret is a 3px block. Loading: preconnect to Google Fonts, one combined request for all weights, and recording/timing must wait for `document.fonts.ready`.

### Grid

Canvas 1920×1080; 80px safe margin; main area 1760×920; 12 columns of 132px with 16px gutters; 8px baseline — every vertical position a multiple of 8 unless there is a deliberate visual reason. Anchors: y=360 and y=720 (thirds), y=540 (center, hero default), y=412 / y=668 (golden section). Top and bottom 60px are chrome zones; each shot's hero element must land in the central 800×600.

### Animation

Only 4 easings: **expoOut** `1 − 2^(−10t)` (90% of entrances), **overshoot** `cubic-bezier(0.34, 1.56, 0.64, 1)` (NEW tag, buttons), **linear** (ground fades, paper texture), **expoIn** `2^(10(t−1))` (exits). Durations: character stagger 30–50ms; small elements 300ms; medium 500ms; hero morph 700–900ms; slogan ~800ms total; exits 200–300ms, always faster than entrances. Simultaneous entrances stagger 30–80ms apart (never 0, never over 100). Scene transitions are always cross-dissolve + soft scale with 300ms overlap — outgoing opacity 1→0, scale 1→0.96; incoming 0→1, scale 1.04→1 — never a hard cut.

### Chrome (persistent small elements)

- **A · top-left capability counter** (enters 5.3s, exits 22.5s): pulsing terracotta dot + `CAP·01` label and a 6-dot progress row, JetBrains Mono 12px, tracking 0.24em; the next dot fills over 500ms at each scene change.
- **B · top-right version chip** (enters 4.5s, stays to 30s): `● HUASHU-MD-HTML · v2.0`, Mono Bold 13px, tracking 0.22em; fades in over 600ms; its dot breathes every 4s (opacity 1→0.6→1, 1500ms); in Act III the chip enlarges and the pulse strengthens.
- **C · bottom-center timeline ticker** (enters 9.8s, exits 22.5s): the six capability names on one hairline — `any→md — md→html — html→md — md→docx — md→pdf — md→epub` — Mono 11px, tracking 0.18em, current name terracotta bold, a progress dot sliding left to right.
- **D · bottom-right watermark** (enters with Shot 04 at 5.0s, stays to the end): `CREATED BY HUASHU-DESIGN`, Mono 10px, tracking 0.24em, rgba(26,26,26,0.32), completely static.
- **E · paper texture** (from 0.0s): SVG noise with a 0.3% scale breathing, opacity ≤0.04 — nearly invisible, gives the frame breath.

Chrome A and C retire at 22.5s when their job is done; yielding to the next act is part of the design.

### Audio

Seven layers, each running under envelope control: **L0** room tone 0–30s; **L1** single piano notes every 1.2s, 0–8s; **L2** piano arpeggio 3–22s; **L3** cello drone 9–22s (weight); **L4** faint sub-kick pulse in 4/4, 18–22s (cinematic pulse, not a dance beat); **L5** full string swell 22–26s; **L6** decay + reverb tail 26–30s. Style targets: Richter's *On the Nature of Daylight*, Arnalds' *Re:member*, Jóhannsson's *Orphée*. SFX are cued per shot in the storyboard (keyboard clicks, whooshes, absorb/ink-drop, paper rustle, capability chimes, double chimes for the two NEWs a semitone apart, build sweep, two slogan impacts, pen flourish, final ink stamp) with volumes from −8dB (impacts) to −30dB (label clicks). Frequency isolation keeps them from fighting: BGM owns 40Hz–2kHz, whooshes/chimes 2–8kHz, impacts the 40–120Hz sub with BGM ducked −3dB underneath.

### Per-shot anti-slop checklist

Every shot passes all of these before execution: no purple at any saturation; no rounded card + left accent border (the destination cards' honest mica border excepted); no emoji icons; no SVG people; no color outside the palette; no Inter/Roboto/Arial display; every size/tracking/leading from the type system, nothing by feel; vertical positions multiples of 8; terracotta <10% of frame; at least one pause-worthy "120%" detail per shot; transition in is cross-dissolve + scale; the shot yields visually to the next instead of filling the frame to the last frame.

## Story arc and shots

**Act I · Set-up (0–6s)** — what is the source of truth? **Act II · Escalation (6–22.5s)** — md is the source, radiating six product chains. **Act III · Payoff (22.5–30s)** — slogan and brand stamp. Shots overlap by the 300ms transition rule. Full specs for every shot are in the storyboard detail files; the table keeps each shot's function, key visual, signature detail, and main audio cue.

| Shot | Time | Function and key visual | 120% signature | Audio |
|---|---|---|---|---|
| 01 BLANK PAGE | 0.0–1.5 | Empty ivory frame, paper texture only; gives "emptiness" its time | Texture present but never steals the scene | Room tone fades to −38dB |
| 02 THE CURSOR | 1.5–3.0 | 3×56px ink cursor at x=860,y=540 blinks twice, then types `# markdown.md` in JetBrains Mono 56px, 13 chars at 50ms stagger | 3px caret width — real terminal design | Piano first note; 13 keyboard clicks −18dB; 200ms silence |
| 03 THE TRANSFORMATION | 3.0–5.0 | `#`/`arkdown` fade; `md` morphs mono 56px → Newsreader 600 at 480px (ghost-overlay morph, not fade-swap); terracotta period pops in with overshoot; 320×2px terracotta rule grows beneath. Mono = typewriter, serif = publishing | Terracotta period, the film's visual anchor in every later shot | Whoosh, bloom on the period, paper rustle; version chip enters 4.5s |
| 04 GATHERING (any→md) · CAP 01 | 5.0–8.5 | Hero shrinks to 220px and rises to y=280; six readable mini file cards (130×180, 24° corner fold: .pdf two-column p.12, .docx "On Markdown", .pptx chart, .xlsx 6×4 grid, .epub Chapter 01, .html browser chrome) launch from below on parabolic arcs and are absorbed into the period; tagline 「万物 → md」 | Every card is legible mid-flight when paused — real mini demos, not fake bars | Arpeggio enters; six whooshes; absorb/ink-drop |
| 05 FIRST FLOWER (md→html) · CAP 02 | 8.5–11.5 | Establishes the ScenePipeline pattern: `md.` left (x=480), 1.5px terracotta arrow + label center, destination card right (480×560 Tufte-style essay, fully readable copy ending "The river forks; the spring stays the same.", footer `article.html · TUFTE THEME`); internal elements stagger in | Small-caps "AN ESSAY · 2026" at 0.18em tracking | Cello drone enters; chime 02; timeline ticker enters 9.8s |
| 06 REVERSE FLOW (html→md) · CAP 03 | 11.5–14.5 | The only fully dark destination card: Charred card showing clean markdown source with publisher-palette syntax colors (terracotta heading, smoke quotes, mica bold), arrow reversed right→left, lines typewriter-cascade. Proves the pipe is two-way; placed third for maximum surprise | `essay.md · CLEAN MARKDOWN` footer | Chime 03; faint keyboard ticker per line |
| 07 PUBLISHER GRADE (md→docx) · CAP 04 | 14.5–17.5 | Chapter-opening page: right-aligned italic page header, `CHAPTER · 01`, 36px title, 3px full-width terracotta rule, ten mica paragraph bars, page number `— 1 —`. Most saturated shot, builds toward the NEWs | The 9px italic page header only designers will notice | BGM swells +2dB; chime 04 |
| 08 ★ NEW · PRINT (md→pdf) · CAP 05 | 17.5–20.5 | Typographic ★ NEW tag pops beside the counter; two fanned PDFs — A4 360×460 at +5° behind, 大32开 176×240mm 290×410 at −3° in front — each with print crop marks cascading in at 19.7s | 「大32开 · 176×240mm」 mixed-script spec label | Double chime NEW −14dB at 17.7s; sub-kick pulse enters |
| 09 ★ NEW · EBOOK (md→epub) · CAP 06 | 20.5–22.5 | Shorter (2.0s — the pattern is learned, rhythm accelerates). Apple Books-style reader frame 460×470, window dots, Charred cover with "On / Markdown" broken across lines, footer `Apple Books · 1 of 24   EPUB 3`; counter reaches 6/6 | Penguin-style title line-break | Double chime a semitone above Shot 08's; BGM +3dB at 22s |
| 10 THE CONVERGENCE | 22.5–24.0 | Bridge: cards and Chrome A/C retire, `md.` returns to center; six capability labels settle on a 380px orbit every 60° (first four Smoke, NEW two Terracotta), hold, fade. No spinning — settle, then release | 23.4s is the only full-capability panorama frame; best marketing still | All-layer swell; percussion pauses one beat; ascending sweep |
| 11 ONE SOURCE. | 24.0–26.5 | `md.` slides to top-left (128,88) at 56px as brand stamp; slogan line one, Newsreader 700 168px ink at y=460, letter-by-letter 30ms stagger sliding down; terracotta period; 320×3px rule at 26.0s | Terracotta period rhymes with the hero's period | Deep impact −8dB at 24.2s; strings peak |
| 12 SIX FORMS. | 26.5–29.0 | Line two in terracotta at y=720, mirror stagger sliding up; six capability pills cascade (NEW two terracotta on Mist with 9px NEW badges); subtitle 「md 是源代码，万物是产物。」; hold 28.3–29.0 as the complete marketing frame | Ink = source, terracotta = forms; color as argument | Impact −7dB at 26.5s, a semitone heavier; BGM loudest (−4dB) at 27.2s |
| 13 SIGN-OFF | 29.0–30.0 | Slogan, pills, subtitle fade out in sync (no stagger); md stamp grows 56→88px and returns to center; 120×2px rule grows beneath. Final frame: `md.`, rule, version chip, watermark over paper texture — blank page at 0s, md at 30s | The eye lands on the terracotta dot, then rule, then chip — hierarchy working | Decay to piano + reverb; ink stamp −14dB at 29.4s; silence in the last 0.2s |

## Production summary

Fonts load from one Google Fonts request (Newsreader ital/wght, JetBrains Mono 400/500/700, Noto Serif SC 400/500/700/900; measured 800–1500ms), gated by `document.fonts.ready`. The 10 palette colors are CSS variables (`--paper` … `--terra-deep`). BGM: generate a 30s minimal-cinematic piece (sample prompt: 60bpm, single piano notes, sparse arpeggio, low cello drone, subtle sub-kick, swelling strings at climax, decay to silence, no vocals) or source from royalty-free libraries; minimum 30s, 44.1kHz, −16 LUFS integrated. SFX come from the skill's 37 preset files under `assets/sfx/` (ui/cinematic/foley/melodic), mapped per cue in the production detail file.

Screenshot QA before recording, via Playwright with `?t=NN`: t=0.5, 2.5, 3.8, 5.0, 7.0, 8.4, 10.5, 13.5, 16.5, 19.0, 21.5, 23.4, 25.0, 27.5, 28.5, 29.9 — each frame checked for canvas overflow, correct tracking/leading, anti-slop pass, and legible signature details. Render silent master with `scripts/render-video.js` (30s, 25fps, 1920×1080; libx264, yuv420p, 12Mbps ≈45MB, high profile, slow preset), optionally interpolate to 60fps; add BGM at −18dB, mix SFX cues with ffmpeg `adelay`/`amix`, AAC 192k, and verify the audio stream with ffprobe (aac, 44.1/48kHz, stereo, 30.0s).

Deliverables: `v5-final.mp4` (~50MB, with audio), `v5-final-60fps.mp4` (~80MB), `v5-final.gif` (<8MB), `v5-final-silent.mp4`, `v5-poster.png` (t=28.5 frame), director's notes, `v5-six-forms.html` source, `v5-shot-list.csv`. Estimated effort: HTML implementation 4–6h, keyframe QA 1h, recording 5–10min, BGM 30min, SFX/mix 2–3h, derivatives and delivery ~25min — 8–11h total.

## Detail Files

- `launch-film-30s-visual-audio-system.md` (same folder) — complete palette/type/grid tables, easing and duration dictionaries, chrome specs with diagrams, BGM layer curve, SFX dictionary with types and volumes, anti-slop checklist. Open with `muse.read` when implementing the visual or audio system, or checking a spec the summary compresses.
- `launch-film-30s-storyboard.md` (same folder) — shots 01–07 at full spec: per-shot visual, type, animation timings, audio, chrome state, anti-slop notes, and rationale. Open with `muse.read` when building or reviewing Act I and the first capabilities.
- `launch-film-30s-storyboard-2.md` (same folder) — shots 08–13: the two NEW capabilities, convergence, slogan reveal, and sign-off at full spec. Open with `muse.read` when building or reviewing the climax and ending.
- `launch-film-30s-production.md` (same folder) — complete font link, CSS variables, BGM prompt and sourcing, SFX file mapping, QA frame list, render/mix commands, deliverables, time estimate. Open with `muse.read` when producing, rendering, or mixing the film.
