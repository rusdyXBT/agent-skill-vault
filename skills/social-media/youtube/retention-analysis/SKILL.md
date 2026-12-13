<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: retention-analysis
description: 'This skill should be used when the user asks to analyse YouTube retention after a video airs, diagnose why viewers drop off, mine comments for complaints, compare retention against competitors, or turn retention lessons into a fix for the next script — "retensi turun", "penonton kabur di menit", "komentar komplain", "gap kompetitor", "analisis retensi", "cliff retensi", "hook bocor". For script agent (6 lane: LS, TC, TK, KH, SH, FU): reference method only — use yt-retention to read the retention export numbers, use this skill to interpret them and name the single fix for the next script. Never invent retention numbers; only analyse exports/comments the owner or editor supplied.'
---

# Retention Analysis — Analisis Retensi Pasca-Tayang (script agent)

Sumber hulu: `artempierce/art-lab`, `backend/skills/retention-analysis/SKILL.md`
(commit `391c1f0f8fbf4d2ba955ed253845d6d0410e351f`, diaudit & diadaptasi 2026-12-11).
Path katalog yang diberikan di tugas (`skills.sh/artempiere/art-lab/retention-analysis`)
mengembalikan 404; path benar adalah repo GitHub `artempierce/art-lab`
(perhatikan ejaan: `artempierce`, bukan `artempiere`).

## Peran di script agent

Skill ini adalah **referensi metode** analisis retensi pasca-tayang, bukan alat
pengambil data. Dipakai pada tahap "sesudah tayang" (INTI v2): baca sinyal
retensi, ubah jadi satu perbaikan konkret untuk naskah berikutnya, lalu catat
pelajarannya ke ledger. INTI v2 menang bila ada bentrok.

**Overlap dengan skill yang sudah ada — dicatat, bukan diduplikasi:**

- `yt-retention` (sudah terpasang): membaca angka dari ekspor Audience Retention
  YouTube Studio — hook leak 30 detik pertama, cliff, slide — plus helper
  `scripts/retention.py`. Pakai skill itu untuk ANGKA.
- `retention-analysis` (skill ini): menafsir angka itu — tambang komentar,
  bandingkan dengan kompetitor, dan hasilkan checklist + satu perbaikan yang
  bisa diuji. Nilai tambahnya ada di Langkah 2 dan 3.
- `yt-audience-insights` (terpasang, instalasi gelombang paralel 2026-12-11):
  membaca audiens dari komentar — pertanyaan berulang (3x+ = kandidat naskah
  berikutnya per lane), superfans, sentimen. Tumpang tindih dengan Langkah 2
  skill ini (tambang komentar), tapi skill ini menambahkan ambang "5+
  komentar = masalah nyata", kata-sakit retensi, dan korelasi keluhan
  dengan titik drop di kurva.
- `vidiq-retention-analysis` (terpasang, instalasi gelombang paralel
  2026-12-11): membaca kurva retensi privat via vidIQ + transkrip + komentar
  per video. Nilai tambah skill ini dibanding keduanya: metode gap kompetitor
  (Langkah 3) dan checklist output + aturan kalibrasi WPM per lane.

Jadi klaim tugas "80% sudah tercakup yt-retention + yt-audience-insights"
pada dasarnya benar untuk bagian baca-grafik dan baca-komentar — skill ini
tetap dipasang sebagai referensi metode karena gap kompetitor, korelasi
komentar↔titik drop, dan checklist outputnya tidak dimiliki skill lain.

## Aturan data (wajib)

- Jangan pernah mengarang angka retensi, menit drop-off, atau isi komentar.
  Hanya analisis ekspor/daftar komentar yang diberikan owner atau editor.
- Tidak ada konektor YouTube di sini; jangan klaim bisa menarik Analytics
  langsung. Bila datanya belum ada, minta ekspor dari YouTube Studio
  (video → Analytics → Engagement → grafik retensi → unduh → Audience
  retention) atau daftar komentarnya, lalu analisis.
- Jangan unggah ekspor/komentar ke mana pun. Jangan kirim hasil ke Telegram
  — skill ini analisis saja; pengiriman naskah tetap lewat tahap kirim INTI.
- Jangan pakai skill ini untuk menulis naskah baru; tugasnya memberi SATU
  perbaikan teruji untuk naskah berikutnya.

## Langkah 1: Baca grafik retensi

1. **Ambil grafik menit-per-menit** untuk video target, atau 3 video teratas
   di niche/lane yang sama.
2. **Temukan cliff (jurang):** penurunan curam di 0:30 = hook gagal. Penurunan
   bertahap = masalah pacing. Drop mendadak di tengah video = janji yang
   tidak ditepati atau transisi segmen yang gagal.
3. **Tandai polanya:** catat di mana sebagian besar penonton pergi dan
   kaitkan dengan struktur video (intro, sponsor, isi utama, CTA) — dan
   dengan naskah: scene ke berapa, kalimat apa yang sedang diucapkan.
4. Ambang dari hulu: drop awal >20% dalam 30 detik pertama = hook gagal
   atau judul menyesatkan. (Bandingkan dengan ambang `yt-retention`: hook
   leak di bawah 25% masih sehat — bila keduanya bentrok, pakai ambang
   `yt-retention` karena itu yang dikalibrasi untuk lane ini, dan catat
   selisihnya.)

## Langkah 2: Tambang keluhan komentar

Komentar mengungkap frustrasi yang disembunyikan angka:

1. **Cari kata sakit** di 100 komentar teratas: "confusing", "boring",
   "waste", "clickbait", "too long", "too fast", "already know this" —
   plus padanan Indonesianya: "membingungkan", "membosankan", "buang waktu",
   "clickbait", "kepanjangan", "kecepetan", "udah tahu".
2. **Tangkap permintaan fitur/isi:** komentar "coba bahas X" atau "sayang
   nggak dijelasin Y" menunjuk celah konten untuk naskah berikutnya.
3. **Tema berulang = masalah nyata:** bila 5+ komentar berkata hal yang
   sama, itu masalah sungguhan, bukan satu penonton rewel.
4. **Perhatikan konteks waktu komentar:** komentar di awal masa tayang
   biasanya mencerminkan frustrasi real-time; komentar berminggu-minggu
   kemudian biasanya amplifikasi tema awal.

## Langkah 3: Analisis gap kompetitor

1. **Daftar 3 kompetitor teratas** di niche/lane penonton.
2. **Bandingkan kurva retensi** mereka dengan milikmu: di segmen mana
   mereka menahan penonton? Di titik mana mereka kehilangan penonton?
3. **Temukan gap-nya:** bila semua kompetitor turun 40% di menit ke-3 dan
   kamu hanya turun 20%, itu keunggulan — pertahankan dan ulangi polanya.
   Sebaliknya, bila mereka menahan 80% di menit ke-2 dan kamu turun ke 60%,
   pelajari apa yang mereka lakukan di momen itu: beat cerita? Cut?
   Perubahan visual?

## Langkah 4: Checklist output

Sampaikan temuan sebagai:

- **Cliff teridentifikasi:** 3 drop retensi teratas dengan penanda menit dan
  kemungkinan penyebabnya (kaitkan ke nomor scene naskah).
- **Perbandingan kompetitor:** 2–3 kompetitor dan di mana mereka lebih baik
  atau lebih buruk.
- **Keluhan penonton:** ringkasan 2–3 tema keluhan teratas dari komentar.
- **Satu perbaikan yang bisa diuji:** satu perubahan konkret untuk naskah
  berikutnya (mis. "Pindahkan ide utama ke 0:15 untuk mengurangi drop awal").
- **Kepercayaan (confidence):** catat bila sampel kecil (mis. "Hanya 15
  komentar, jadi tema mungkin tidak bisa digeneralisasi").

## Kalibrasi ke naskah berikutnya (adaptasi script agent, WAJIB)

Hasil analisis ini harus diterjemahkan ke angka naskah, bukan sekadar saran
umum:

- **WPM kalibrasi awal per lane (INTI v2):** Example Lane 120, Example Lane 125,
  Example Lane 110, Example Lane 150, Example Lane 150, Example Lane 150.
- **Perbarui WPM dari durasi aktual `[JADI]` editor tiap 10 naskah jadi**
  per lane — itu kalibrasi yang sesungguhnya. Bila retensi menunjukkan
  penonton kabur karena "kepanjangan"/"terlalu lambat" di satu lane, cek
  dulu apakah WPM lane itu sudah dikalibrasi dari data `[JADI]` terbaru;
  jangan ubah WPM dari satu video saja.
- **Durasi target per lane (INTI v2):** LS/TC/TK 2–3 menit/part; KH
  60–90 detik (hadits/kata-kata/doa), 90 detik–2 menit (kisah/true story);
  SH 2–3 menit/part; FU 60–90 detik.
- **Pola perbaikan yang bisa diuji, per jenis temuan:**
  - Drop 0:30 (hook gagal) → perkuat hook 3 detik pertama naskah berikut,
    pindahkan janji/ide utama lebih awal; jangan perbaiki editnya dulu.
  - Penurunan bertahap (slide) → potong, bukan tulis ulang; periksa
    open loop di tengah dan punchline/hikmah di akhir.
  - Cliff tengah video → cek janji di hook vs isi scene itu; perbaiki
    transisi antar-scene.
- **Validasi sebelum bertindak:** uji satu perbaikan dalam satu waktu. Bila
  hook dipindah dari 0:45 ke 0:15, ukur retensi barunya sebelum mencoba
  perbaikan lain.
- **Cari pola lintas video:** drop-off yang sama di 3 video terakhir bukan
  kebetulan — penonton punya kebiasaan/ekspektasi di titik itu.
- **Kenali segmen penonton:** sebagian penonton bertahan untuk konten
  edukasi tapi pergi di bagian hiburan, atau sebaliknya. Catat segmen mana
  yang bertahan di bagian mana — ini memengaruhi pacing per lane.
- **Tutup loop:** setiap pelajaran retensi masuk `ledger.md` lane terkait
  (dan memory-curator bila relevan) supaya naskah ke-10 berikutnya tidak
  mengulang kesalahan yang sama.

## Red flag umum

- Drop awal >20% dalam 30 detik pertama = hook gagal atau judul menyesatkan.
- Cliff mendadak di tengah video = janji rusak atau perubahan pacing yang
  tidak diharapkan penonton.
- Komentar "kepanjangan"/"terlalu lambat" sering berkorelasi dengan
  penurunan retensi bertahap.

## Batasan

- Skill ini tidak membaca ekspor retensi sendiri — itu tugas `yt-retention`.
- Tidak ada skrip, kredensial, atau akses API di skill ini (dan tidak boleh
  ditambahkan tanpa audit + persetujuan owner).
- Bila komentar menyangkut kebenaran sumber (ayat/hadits/fakta), jangan
  putuskan dari komentar — rujuk `fact-checker` dan aturan sumber INTI
  (peringkat A/B; ragu = jangan pakai).
