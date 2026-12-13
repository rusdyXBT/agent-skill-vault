<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# YouTube Audience Insights

> **Adaptasi script agent — instalasi 2026-12-11.**
> Sumber: https://github.com/sergebulaev/youtube-skills (`skills/yt-audience-insights/SKILL.md`),
> commit `4588d16044`, branch main, diakses 2026-12-11. Lisensi MIT.
> Hanya skill `yt-audience-insights` yang dipasang dari repo itu — 8 skill lain di
> repo yang sama (title-optimizer, description-writer, hook-scripter, thumbnail-brief,
> community-post-writer, content-planner, repurposer, channel-optimizer) SENGAJA TIDAK
> dipasang karena di luar izin dan kebutuhan naskah.
> Folder skill hulu hanya berisi `SKILL.md` (instructions-only, tanpa script/lib) —
> tidak ada kode yang ikut terpasang. Rute install: MANUAL dari SKILL.md yang sudah
> diaudit, karena `npx skills add sergebulaev/youtube-skills --skill yt-audience-insights`
> mentok di prompt interaktif "Select agents" (stdin bukan TTY) dan flag `-y`/`-g`
> dilarang dipakai.
>
> **Adaptasi wajib untuk script agent (aturan AGENT-NASKAH-INTI__2.md menang bila
> bertentangan):**
>
> 1. **INTI menang atas semua aturan suara/voice upstream.** Referensi upstream
>    "Global voice rules: see root `SKILL.md`" TIDAK berlaku — root bundle tidak
>    dipasang. Aturan suara, kebenaran sumber, dan format naskah ikut INTI v2.
> 2. **Skill ini hanya analisis, bukan penulis naskah.** Output-nya adalah laporan
>    audiens + kandidat ide naskah. Penulisan naskah tetap lewat alur INTI
>    (premise-workshop / idea-generation untuk pematangan ide, lalu tulis naskah
>    dan preflight). Skill ini tidak mengirim apa pun ke Telegram dan tidak
>    mem-publish apa pun.
> 3. **Pertanyaan berulang 3x+ = kandidat naskah berikutnya.** Ambang upstream
>    (langkah 3) dipertahankan dan ditegaskan: tiap pertanyaan/tema yang muncul
>    3 kali atau lebih dicatat sebagai kandidat judul naskah (bahasa Indonesia),
>    dipetakan ke lane yang paling cocok (LS/TC/TK/KH/SH/FU), lalu dicek ke
>    ledger anti-dobel (`~/workspace/agent-naskah/ledger.md`) sebelum diusulkan
>    sebagai naskah — topik yang sudah pernah ditulis tidak diusulkan ulang.
> 4. **Pelengkap yt-retention, bukan penggantinya.** `yt-retention` memberi ANGKA
>    drop-off (di detik berapa penonton pergi); skill ini memberi ALASAN (kenapa
>    mereka pergi / apa yang mereka minta) dari komentar. Bila ada export retensi
>    video yang sama, silangkan keduanya: cliff di retensi + keluhan/pertanyaan
>    di komentar = perbaikan naskah yang paling konkret.
> 5. **Tanpa key tetap jalan.** Tanpa YouTube API key, analisis berjalan dari
>    komentar yang ditempel atau file CSV export yang diserahkan owner/editor.
>    Jangan pernah meminta kredensial mentah. Mode otomatis via YouTube Data API
>    v3 (gratis, kuota 10.000 unit/hari) BUTUH KEPUTUSAN OWNER — key belum dibuat,
>    jangan dibuat sendiri. Selain itu `lib.YouTubeClient` yang dirujuk upstream
>    tidak ikut terpasang (bukan bagian folder skill), jadi mode API juga butuh
>    read layer tersendiri bila owner nanti menyetujuinya.
> 6. **Superfans disapa di balasan komentar, bukan di naskah.** Komentator berulang
>    dicatat untuk dibalas dengan menyebut nama. Jangan memasukkan nama/handle
>    komentator ke dalam isi naskah.
> 7. **Sentimen kritis-spesifik diutamakan, jangan disembunyikan.** Keluhan yang
>    spesifik adalah perbaikan naskah paling berharga; tampilkan apa adanya.
> 8. **Bahasa Indonesia.** Laporan dan kandidat judul naskah berbahasa Indonesia.
> 9. **Rujukan ke skill upstream yang tidak dipasang diganti padanan script agent:**
>    `yt-hook-scripter` → `hook-machine` / `short-form-video-script`;
>    `yt-content-planner` → `premise-workshop` / `idea-generation`;
>    `yt-community-post-writer` dan `yt-channel-optimizer` → tidak dipasang,
>    jangan dirujuk sebagai langkah lanjutan.
> 10. **Privasi komentator.** Komentar YouTube adalah data publik, tapi jangan
>     mengumpulkan atau menyebar data pribadi komentator di luar yang tampil di
>     komentar itu sendiri, dan jangan mengirim data komentar ke pihak ketiga.

Turn a video's comment section into a read on your audience: who is showing up, what they keep asking, who your repeat fans are, which comments deserve a reply or a pin, and what is working in your niche right now.

One honest limit up front: YouTube keeps the list of who **liked** a video private (only the aggregate count is public). So the engagement signal here is **commenters**, not likers. On YouTube the comment section is the richer signal anyway: it carries the questions, the objections, and the content ideas.

## When to use

- "Who commented on my video / analyze my comments"
- "What are people asking me / what should my next video be"
- "Who are my repeat viewers"
- "What is trending in [niche] on YouTube right now"

Not for drafting a community post or writing a title — those skills are not installed in script agent. This skill produces an audience report and next-script candidates; script writing follows the INTI flow.

## Setup (free, optional)

The read layer uses the official **YouTube Data API v3**, which is free: enable it at `https://console.cloud.google.com/apis/library/youtube.googleapis.com`, create an API key, and set `YOUTUBE_API_KEY`. Free quota is 10,000 units/day (a comments or stats call is 1 unit) which covers ~100,000 comments a day.

**Adaptasi script agent: key BELUM dibuat dan pembuatannya butuh keputusan owner — jangan buat key sendiri, jangan minta kredensial mentah.** `lib.YouTubeClient` upstream tidak ikut terpasang, jadi mode API belum bisa jalan otomatis di sini.

No key yet? Paste the comments (or a CSV export) and the skill runs the same analysis on what you give it. **Ini mode default script agent sampai owner memutuskan soal key.**

## Input

- A video URL (or your channel, for a recent-videos sweep)
- Optional: the goal (content ideas / community management / competitor scan)
- Without a key: pasted comments or a CSV export supplied by the owner/editor

## Output

1. **Audience snapshot** - commenter count, top comments by likes, reply-worthy questions
2. **Themes** - the recurring questions and topics, ranked (each is a next-video candidate)
3. **Superfans** - repeat commenters across your recent videos, worth a reply by name
4. **Action list** - which comments to reply to, which to pin, which to turn into a video
5. **Niche pulse** (optional) - what is trending in your category right now
6. **Kandidat naskah berikutnya (tambahan script agent)** - tiap tema 3x+ dipetakan ke lane (LS/TC/TK/KH/SH/FU) sebagai kandidat judul bahasa Indonesia, lengkap dengan status cek ledger (sudah pernah / belum pernah ditulis)

## Steps

1. **Load the comments.** With a key: call `lib.YouTubeClient().fetch_video_comments(video_url, max_results=100, order="relevance")`. Falls back to pasted comments if no key. (Adaptasi script agent: mode tempel/CSV adalah mode default; mode API belum tersedia sampai owner memutuskan key + read layer.)
2. **Rank the top comments.** Sort by like_count and reply_count. The high-like comments are what the room agrees with; the high-reply ones are where the conversation is.
3. **Extract themes.** Cluster the comments into recurring questions and topics. Each distinct question that shows up 3+ times is a content idea, name it as a potential title. (Adaptasi script agent: ambang 3x+ ini WAJIB — tema di bawah 3x bukan kandidat naskah, cukup dicatat sebagai sinyal lemah. Tiap kandidat dipetakan ke satu lane dan dicek ke ledger anti-dobel sebelum diusulkan.)
4. **Find superfans.** Pull comments across the channel's recent videos (`fetch_channel_stats` for the channel, then per-video comments) and flag authors who appear on multiple videos. These get a reply by name. (Adaptasi script agent: sapa di balasan komentar saja; jangan masukkan nama komentator ke naskah.)
5. **Read sentiment.** Group into positive / question / critical. Critical-but-specific comments are the most useful; surface them, do not bury them.
6. **Build the action list.** For each: reply now (a real question with traction), pin (best social proof or a correction), or bank as a video idea. Route reply drafts through the relevant writer. (Adaptasi script agent: "bank as a video idea" = masukkan ke daftar kandidat naskah langkah Output-6; penulisan naskahnya lewat alur INTI, bukan di sini.)
7. **Optional niche pulse.** `fetch_trending(region_code, category_id)` for what is currently most-popular in the category, as a format and topic scan.
8. **Deliver the report** in the Output shape above, with the raw top comments attached.
9. **Silangkan dengan yt-retention bila ada (tambahan script agent).** Bila tersedia export retensi video yang sama, cocokkan cliff/slide retensi dengan tema komentar: keluhan atau pertanyaan yang berulang di sekitar detik cliff adalah perbaikan naskah prioritas pertama.

## What the read layer exposes

| Method | Returns |
| --- | --- |
| `fetch_video_comments(video, max_results, order)` | top-level comments: author, channel URL, text, likes, reply count, time |
| `fetch_video_stats(video)` | title, channel, views, likes, comments |
| `fetch_channel_stats(channel)` | subscribers, video count, total views (self or competitor) |
| `fetch_trending(region_code, category_id)` | most-popular videos in a niche (1 quota unit, no search cost) |

(Adaptasi script agent: tabel ini mendeskripsikan API upstream; tanpa key + read layer, keempat method di atas digantikan input tempel/CSV.)

## Hard rules

- Be honest that this reads **commenters, not likers** (likers are private on YouTube). Do not imply a full engager list.
- Never invent a comment, a count, or a theme. If the data is thin, say so.
- A theme is only a content idea if it actually recurs; do not promote a one-off comment to a trend.
- Respect the free quota: prefer `mostPopular` over `search` (search costs 100 units); batch comment pulls.
- **INTI menang bila bertentangan.** Aturan suara upstream (root `SKILL.md`) tidak berlaku di script agent.
- **Skill ini tidak menulis naskah, tidak mengirim ke Telegram, tidak mem-publish.** Hasilnya adalah laporan + kandidat ide untuk alur penulisan INTI.
