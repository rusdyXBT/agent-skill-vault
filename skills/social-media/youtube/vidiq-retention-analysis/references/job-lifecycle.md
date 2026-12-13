# Job lifecycle — BELUM TERAMBIL DARI HULU

File referensi ini (`references/job-lifecycle.md`, ~724 B di hulu) **tidak berhasil
diambil saat instalasi 2026-12-11**: layanan browser mengembalikan 429 (rate limit)
dan permintaan ulang dilarang.

Sumber hulu (ambil manual saat dibutuhkan):
https://github.com/vid-io/vidiq-mcp/blob/HEAD/skills/vidiq-retention-analysis/references/job-lifecycle.md

Yang diketahui dari SKILL.md hulu: file ini menjelaskan submission, bounded polling,
dan recovery untuk watch job (`vidiq_video_watch` / `vidiq_watch_shortform_content`).

Aturan sementara sampai file ini dilengkapi: sebelum watch call, jalankan polling
terbatas (bounded, jangan polling tanpa batas), catat status job, dan bila job gagal/
hilang, laporkan status apa adanya — jangan mengarang isi scene dari kurva saja.
