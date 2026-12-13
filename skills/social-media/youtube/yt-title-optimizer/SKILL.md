<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: yt-title-optimizer
description: "Write high-CTR YouTube and YouTube Shorts titles under 100 characters using 2026 packaging formulas (curiosity-gap, number, how-I outcome, mistake/loss, transformation, versus, third-party success story). Front-loads the click-deciding words for the 60-char mobile cutoff and returns 3 to 5 A/B variants tagged by goal for YouTube Studio Test & Compare. Use to title or rework a video. Not for the description or the thumbnail overlay. Adapted for script agent lanes: all titles in Bahasa Indonesia, honest curiosity only, never twist kisah/hadits/sirah for clickbait."
---

# YouTube Title Optimizer

> **Adaptasi script agent — instalasi 2026-12-11.**
> Sumber: https://github.com/sergebulaev/youtube-skills
> (`skills/yt-title-optimizer/SKILL.md`, 108 baris, + `references/title-checklist.md`,
> commit tree `ace74da`, diakses 2026-12-11).
>
> **Audit hulu (teks SKILL.md + title-checklist.md lengkap dibaca):** prosa murni,
> tanpa kode/skrip, tanpa perintah unduh/eksekusi, tanpa kredensial, API key, URL
> pelacak, atau instruksi tersembunyi. Tidak ada exfiltrasi. File referensi hulu
> yang dirujuk skill ini (`references/voice-rules.md`, `references/hook-formulas.md`,
> `references/algorithm-heuristics.md`) juga dibaca penuh dan bersih; skeleton
> formula Y1–Y6/Y11 di bawah disalin dari `hook-formulas.md` yang sudah diaudit.
> `references/operating-rules.md` hulu TIDAK dipasang: itu aturan bundle (menyebut
> `YOUTUBE_API_KEY` dan alur upload Publora) dan tidak relevan untuk skill ini.
>
> **Rute install:** `npx skills add https://github.com/sergebulaev/youtube-skills --skill yt-title-optimizer`
> (tanpa `-g`/`-y`/`--bypass-audit`) berhasil memilih 1 skill lalu mentok di prompt
> interaktif TTY (pilih agent tujuan: Claude Code, Codex, dst.) — sama seperti
> instalasi script agent sebelumnya. Skill ini dipasang **manual dari teks SKILL.md
> hulu yang sudah diaudit**.
>
> **Overlap (catatan):** fungsi skill ini ~70% sudah tertutup skill yang sudah
> terpasang — `hook-machine` (hook + rubrik), `copywriting` (di marketingskills:
> judul/hook/caption yang menjual), `youtube-thumbnail` (pasangan judul–thumbnail),
> dan terutama `thumbnail-title-optimizer` (5 opsi judul lintas 5 arketipe +
> skor CTR + brief thumbnail). Nilai tambah skill ini: formula Y1–Y6/Y11 yang
> eksplisit dengan skeleton + checklist per-judul + penanda varian A/B untuk
> Test & Compare. Bila bertentangan dengan skill lain, INTI menang.
>
> **Adaptasi wajib untuk script agent (aturan AGENT-NASKAH-INTI__2.md menang bila
> bertentangan):**
>
> 1. **Bahasa Indonesia.** Semua judul berbahasa Indonesia (kecuali istilah yang
>    memang dipakai penonton lane itu). Contoh skeleton hulu berbahasa Inggris
>    tetap dipakai sebagai pola, diterjemahkan ke Indonesia saat menulis judul.
> 2. **Judul boleh bikin penasaran, isi harus meluruskan (INTI).** Jangan
>    memelintir kisah, sirah, atau hadits demi clickbait. Judul tidak boleh
>    menjanjikan lebih dari yang disampaikan 30 detik pertama video — klik cepat
>    yang langsung pergi adalah penalti ranking.
> 3. **Bukan A/B testing sungguhan.** Skill ini hanya membuat varian berlabel.
>    A/B testing sungguhan adalah fitur gratis **"Test & Compare" di YouTube
>    Studio** — varian diuji di sana, bukan di sini. Jangan klaim skill ini
>    "mengetes" judul.
> 4. **Tanpa bundle hulu.** Referensi `../../references/*`, `lib/url_parser.py`,
>    dan `lib.publish(...)` hulu TIDAK ada di instalasi ini. Bila diberi URL video,
>    minta user menempel judul saat ini + apa yang sebenarnya disampaikan video.
>    Judul hasil skill diserahkan untuk Studio, bukan di-upload lewat skill.
> 5. **Batas INTI tetap berlaku.** Skill ini hanya membuat judul — caption draft
>    maks 400 karakter dan hashtag maks 5 tetap aturan INTI (bukan tugas skill
>    ini). Judul + thumbnail tidak boleh mengulang kata yang sama; untuk lane
>    Example Lane dan Example Lane: tanpa wajah nabi/orang suci di thumbnail.
> 6. **Per lane.** Sesuaikan nada dengan lane: LS Example Lane (dakwah, teduh),
>    TC Example Lane (komedi cepat), TK Example Lane (animasi), KH Example Lane (kajian/
>    ceramah), SH Example Lane (horor), FU Example Lane (fakta). Formula Y4
>    (mistake/negativity) dan Y11 (kisah sukses pihak ketiga) dilarang dipakai
>    untuk memelintir kisah nabi/sahabat/ulama atau mengarang angka.

Titles are half the click. This skill turns a topic, a draft title, or a video
idea into a shortlist of titles that earn the click honestly, then leaves the
final pick (and the A/B test) to you.

## When to use

- User says "give me title ideas for this video" / "minta ide judul"
- User has a flat or clickbait title and wants sharper, honest options
- User wants titles tied to a specific goal (CTR for browse, or search-intent)
- User wants A/B variants to drop into YouTube's Test & Compare

## Formulas this skill uses (packaging shapes, Y1-Y6, Y11)

| Code | Formula | Best for |
|---|---|---|
| Y1 | Curiosity-Gap | a surprising result whose mechanism is hidden |
| Y2 | Number / Listicle | a finite, scannable payoff |
| Y3 | How-I Outcome | a first-person result with a number and timeframe |
| Y4 | Mistake / Negativity | a costly thing the viewer is getting wrong |
| Y5 | Transformation | a before/after arc over a timeframe |
| Y6 | Versus / Comparison | two named options in tension (search-friendly) |
| Y11 | Third-Party Success Story | a named person/archetype who built a big number from zero |

Skeletons (from the audited upstream `hook-formulas.md`; translate the pattern
into Bahasa Indonesia when drafting):

- **Y1 Curiosity-Gap** — `{Surprising result or claim}. Here is what nobody tells you.`
  Tighter question form: `Why {common thing} {breaks / fails / works the opposite way you think}`
  Warning: a gap with a thin payoff is the fastest way to train the algorithm
  that your clicks are low quality. Pair with an opening that closes the loop fast.
- **Y2 Number / Listicle** — `{N} {things} that {specific payoff} (number {X} {surprised me / changed everything})`
  Example: `7 editing tricks that doubled my retention (number 4 took 10 minutes)`.
  Warning: padding to a round number dilutes the payoff. 5 real tips beat 10 weak ones.
  Corpus caveat (214-video pull, July 2026, business/creator niches): the pure
  listicle was rare among real over-performers; the number pulls harder attached
  to a money or time-invested frame (see Y3 and Y11).
- **Y3 How-I Outcome** — `How I {specific result with a number} in {timeframe}`
  Example: `How I got my first 1000 subscribers in 28 days (no ads)`.
  Odd-precision sub-variant: a non-round figure plus a tight timeframe
  (`How I Make $24,937/mo {doing X}`) reads as a real ledger, not a vibe.
  Warning: the result must be true and yours. A borrowed or inflated number
  gets called out in the comments and tanks trust.
- **Y4 Mistake / Negativity** — `Stop {common action}. You are {losing / wasting / killing} {specific thing}.`
  Example: `Stop exporting at 1080p. You are throwing away half your views.`
  Warning: do not manufacture a problem that is not real. Cynical fear-bait gets
  the click and loses the subscribe. Corpus caveat: loss-aversion titles were
  essentially absent among over-performers in the July 2026 business/creator pull
  — strong in gear/tutorial niches, not a proven general over-performer.
- **Y5 Transformation** — `I {did hard thing} for {timeframe}. Here is what changed.`
  Example: `I posted a Short every day for 30 days. Here is what actually happened.`
  Warning: "Here is what happened" with a boring middle loses retention by the
  two-minute mark. The arc has to have a real turn.
- **Y6 Versus / Comparison** — `{Option A} vs {Option B}: {the one that actually wins, or the surprise}`
  Example: `Final Cut vs DaVinci Resolve: I edited the same video in both`.
  Warning: a rigged comparison reads as sponsored even when it is not. Show the
  real tradeoff. Corpus caveat: zero versus titles appeared in the July 2026
  business/creator pull — strong in gear/software niches, niche-dependent.
- **Y11 Third-Party Success Story** — `How {named person or archetype} Built {big round number} From {Zero / Nothing} | {Untold} Story`
  Examples: `How Harsh Mariwala Built a Rs 1 Lakh Crore Brand From Zero`,
  `He Left SpaceX to Change How Homes Are Built`, `16-Year-Old CEO Built an AI Startup`.
  Warning: the number and the story have to be real and checkable. Name a real
  person or a genuinely representative archetype, not a strawman. For script agent:
  never inflate a figure or fabricate an arc for a kisah/sirah figure.

Corpus note (214-video pull, July 2026, business/creator niches, normalized by
subscriber count): Y1/Y3/Y5 were the confirmed over-performers, Y11 the
highest-frequency uncaptured pattern. Y2/Y4/Y6 read weaker in that pull — treat
them as niche-dependent, not universal winners.

## Steps

1. **Gather inputs.** The topic or rough title, the real payoff of the video, the
   target viewer, the main search phrase if any, and whether it is long-form or a
   Short. If a URL is given, ask the user to paste the current title and what the
   video actually delivers (no URL parser in this install).
2. **Decide the job.** Browse-first (lead with curiosity and emotion) or
   search-first (lead with the exact query phrase). Most videos want browse; how-
   to and comparison videos lean search.
3. **Shortlist 2 to 3 formulas** that fit the payoff, then draft.
4. **Write 3 to 5 titles.** Each one:
   - Under 100 chars, ideally 40 to 60, click-deciding words first.
   - One specific number where the claim allows it.
   - Curiosity AND a concrete noun. Never pure mystery, never a dry label.
   - Complements a thumbnail (note what the thumbnail should carry instead).
   - At most one em dash, and a title rarely wants one (a colon reads cleaner);
     no ALL CAPS, 0 to 1 emoji.
5. **Humanizer pass.** Scrub 2026 AI vocabulary (a title is one line: any
   marker such as "leverage" or "game-changer" gets replaced — in Indonesian:
   hindari kata-kata korporat/AI seperti "game-changer", "deep dive",
   "fundamental", "ekosistem", "paradigma"), break stacked or hollow
   rule-of-three, strip reveal bridges ("Here's what nobody tells you" /
   "Yang tidak pernah diceritakan siapa pun") and sincerity framing ("honestly?",
   "real talk", "jujur ya?"). Replace an excess em dash with a colon, never a period.
6. **Tag each variant** with its formula, char count, and primary goal, and flag
   the one to lead the Test & Compare with.
7. **Approval card.** Show the variants with char counts. The user picks or asks
   for another round.
8. **On approval.** Hand the chosen title over for YouTube Studio (Test & Compare
   for the A/B test). This skill does not upload or publish anything.

## Hard rules

- 100-char hard cap. Aim 40 to 60 so mobile does not truncate the payoff.
- Front-load: the words that decide the click go before any colon.
- Title and thumbnail never repeat the same words. Note the split every time.
- Curiosity must be honest. The title cannot promise more than the first 30
  seconds delivers (a fast click-away is a ranking penalty).
- Always return at least 3 variants. One title is not a recommendation.
- Run every title through `references/title-checklist.md` before the approval card.

## Anti-patterns (skill will refuse)

- Clickbait the video does not honor ("you won't believe what happened" /
  "kamu tidak akan percaya").
- ALL CAPS titles or 3+ emoji for fake intensity.
- Keyword-stuffing the title to chase search.
- More than one em dash in a title, or a dash where a colon does the job.
- Vague mystery with no concrete noun ("This changes everything" / "Ini mengubah segalanya").
- Repeating the thumbnail's words in the title.
- Twisting a kisah, sirah, or hadits to make the title more clickable; inventing
  numbers, quotes, or outcomes the video does not contain.

## Resources

- `references/title-checklist.md` - the per-title scrub and CTR fit list

## Related skills

- `youtube-thumbnail` - design the other half of the click
- `thumbnail-title-optimizer` - 5 title options across 5 archetypes with CTR scoring + thumbnail brief (heavy overlap; use when a scored set is wanted)
- `hook-machine` - script the first 3 seconds so the title's promise lands
- `copywriting` (marketingskills) - judul, hook, caption yang menjual
