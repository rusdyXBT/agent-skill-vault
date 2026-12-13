<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: vidiq-retention-analysis
description: Find where and why viewers leave an authorized YouTube video using vidIQ audience-retention analytics, the transcript, watched scenes when available, and comments. Use when asked about 'audience retention', 'watch time', 'where people drop off', 'my intro or hook loses viewers', or 'average view duration is low', or for pacing and structure advice on one video.
---

# vidIQ Retention Analysis

> **ADAPTASI script agent (wajib dibaca dulu — mengikat, INTI v2 menang atas skill ini bila bentrok).**
>
> - **Satu-satunya skill yang membaca kurva retensi privat tanpa export CSV.** Pelengkap skill `yt-retention` yang sudah ada (baca export CSV YouTube Studio). Pakai skill ini bila owner/editor sudah memberi akses vidIQ; pakai `yt-retention` bila yang tersedia hanya file CSV export.
> - **Mode penuh BUTUH akun vidIQ + koneksi MCP milik owner — dan itu BELUM ADA.** Jangan buat akun, jangan beli/subscribe apa pun tanpa izin owner. Tanpa akun vidIQ yang terhubung, skill ini hanya bisa bekerja dari bukti yang disuplai (angka/posisi retensi dari owner atau editor) atau kritik konten publik dengan bukti retensi dinyatakan tidak tersedia.
> - **Biaya vidIQ (perlu keputusan owner, bukan agen):** Free 150 kredit AI/bulan; Boost $19/bulan; MAX $49/bulan. Cek saldo kredit dulu sebelum sesi yang memakai kredit (`vidiq_balance` gratis) dan jangan pernah melewati anggaran yang owner tetapkan.
> - **Hanya untuk channel YouTube sendiri (6 lane script agent).** Jangan analisis channel orang lain tanpa izin; jangan sentuh data Facebook — semua halaman Facebook dipegang the lead agent, skill ini tidak punya data Facebook.
> - **Hasil analisis dipakai untuk naskah berikutnya:** temuan retensi (hook leak, cliff, slide) diteruskan ke penulisan naskah lane terkait sebagai perbaikan pacing/hook, sesuai INTI v2 (retensi sesudah tayang untuk pacing naskah berikutnya). Jangan kirim hasil ke Telegram; jangan ubah naskah yang sudah disetor tanpa brief owner.
> - **Tidak ada secret/key di file skill ini.** Kredensial vidIQ/MCP hanya lewat koneksi resmi yang owner pasang; jangan tulis token/API key di file, chat, atau naskah.
> - **Sumber hulu:** vid-io/vidiq-mcp, commit e7340e3c56874b8b36705dcd6b1087da1a752ab8, diinstal 2026-12-11. Isi di bawah ini adalah SKILL.md hulu yang sudah diaudit (tidak ada instruksi tersembunyi, exfiltrasi, atau kredensial).

Read [Live surface notes](references/live-surface-notes.md) first, even when using only supplied evidence.

Investigate retention changes with private analytics and relevant content evidence.

Treat explanations as hypotheses, not proof of why every viewer left.

## Establish authorized evidence

1. Identify video, format, and review dates; keep analysis and optional watch/poll work within scope.
2. Resolve authorized IDs with `vidiq_user_channels`. If no video is supplied, discover candidates
   with `vidiq_channel_videos`, `popular: false`, and confirmed `videoFormat: long`, `short`,
   or `live`, or with `vidiq_user_videos` and the owning `channelId` when the video is unlisted
   or private; confirm the candidate. Use `vidiq_get_videos_by_ids` and require its `channelId` to match an authorized ID before private analytics. Otherwise offer a public-content critique
   with retention evidence unavailable, or hand the video to `vidiq-video-breakdown`.
3. Request `vidiq_channel_analytics` with explicit dates, `report: "audience_retention"`,
   `filters: "video==VIDEO_ID"`, `metrics: ["audienceWatchRatio", "relativeRetentionPerformance"]`,
   and `maxResults: 100`. The equivalent `dimensions: ["elapsedVideoTimeRatio"]` still requires
   that video filter. Read `columnHeaders` before interpreting the 100-point curve.

## Interpret the curve

`audienceWatchRatio` is segment watches relative to video views; repeat viewing can exceed 1
(100%). `relativeRetentionPerformance` compares videos of similar length on a 0–1 scale:
0.5 is the median, with higher values above it and lower values below it. This is comparative
rank, not the percentage of this video's viewers; see [YouTube's metric definition](https://developers.google.com/youtube/analytics/metrics).

If requested, `totalSegmentImpressions` counts segment watches, not unique viewers or thumbnail
impressions. Report available sample/denominator context; scope any extra read needed for missing counts.

Identify material drops, recoveries, or sustained changes against surrounding observations and
relative-retention context. Use actual non-null endpoints; percentage-point change is 100 times
the ratio difference. Record endpoints, interval, magnitude, and why it warrants attention.

Do not impose universal editing cutoffs or interpolate gaps into evidence. Sparse curves, small/unknown
samples, and near-end drops lower confidence without establishing an editing fault.

## Align content only with appropriate evidence

`vidiq_video_transcript` returns untimed `transcription`. Use it for spoken themes.

For scene alignment within the requested analysis, verify the source before watching: `vidiq_video_watch` serves long-form; `vidiq_watch_shortform_content`
serves Shorts.

Verify eligibility separately for live streams or recordings. Before a watch call, read [Job lifecycle](references/job-lifecycle.md) for submission, bounded polling, and recovery.

Elapsed ratio times known duration gives an approximate analytics position, not an observed
scene timestamp. Attach scenes or timed hypotheses only when completed watch evidence supports
the alignment; scene ranges are not frame-accurate ground truth. Never attach a transcript quote
to a time range without evidence at that precision.

Without watch evidence, separate numeric zones from untimed content hypotheses. Use `vidiq_video_comments` only for useful corroboration, preferring
deidentified paraphrases;
comments are not representative of every viewer.

## Deliver

Report the scoped retention findings with actual metric values/deltas, approximate analytics
positions, watched scenes when available, hypotheses, confidence, and material sample limits.

Include requested watch job status and distinguish missing visual evidence.

When the creator requests editing advice, prioritize supported structural changes and the next
experiment; preserve what worked. Rewrite the opening or section order only when requested.
