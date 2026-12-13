<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: script-writing
description: 'Menulis naskah sebagai rencana suara+gambar, bukan esai: tulis untuk telinga, satu napas per baris, hitung kata menjadi durasi, satu loop terbuka setiap saat. Pakai saat menulis naskah voiceover, narasi, talking-head, skit, dialog, atau naskah animasi, atau saat mengetatkan naskah yang sudah ada supaya enak diucapkan dan pas durasi. Diadaptasi untuk script agent: Bahasa Indonesia TTS-ready, WPM dan durasi mengikuti lane INTI (LS 120, KH 125, SH 110, TC/TK/FU 150), format naskah SCENE INTI.'
license: MIT
metadata:
  version: "0.1.0"
  status: alpha
  category: writing
  pack: creator-skills
---

# Script Writing

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan **menang atas isi hulu bila bertentangan**.

- **Sumber hulu:** `novincode/creator-skills`, skill `script-writing` v0.1.0 (alpha), lisensi MIT. Yang diaudit: halaman skills.sh `https://skills.sh/novincode/creator-skills/script-writing` (di-fetch penuh 2026-12-11, 36 baris: deskripsi + 8 aturan lantai + prosedur kosong). Audit: tidak ada instruksi tersembunyi, tidak ada exfiltrasi, tidak ada kredensial, tidak ada perintah berbahaya, tidak ada pemanggilan tool/CLI/jaringan. Isi teknis dipertahankan; yang diubah hanya pemetaan ke INTI di bawah ini.
- **Catatan audit — batas jangkauan:** fetch GitHub mentah (`github.com/novincode/creator-skills/.../script-writing/SKILL.md`) **tidak berhasil** — browser kena rate-limit 429 saat membuka halaman GitHub se-paket, dan `npx skills add` mentok di prompt interaktif "Select agents" (TTY, tanpa `-g`/`-y` sesuai larangan). Jadi instalasi ini manual dari teks skills.sh yang sudah diaudit, BUKAN dari file GitHub mentah. Bila kelak file GitHub berhasil diambil, bandingkan lagi: bila ada bagian `Procedure` yang lebih panjang di GitHub, tambahkan sebagai prosedur hulu di bawah Adaptasi ini setelah diaudit — jangan timpa Adaptasi.
- **Prinsip inti (wajib): "Naskah adalah rencana suara+gambar, bukan esai."** Setiap baris adalah sesuatu yang diucapkan seseorang, sesuatu yang terlihat, atau sesuatu yang terdengar — dan setiap baris harus menghasilkan detiknya. Naskah yang dibaca seperti esai = gagal, tulis ulang.
- **Input hulu → pemetaan script agent:**
  - `beat sheet (from story-craft)` → `story-craft` **sudah terpasang** di script agent dan merupakan sumber beat sheet utama; pendukung: `premise-workshop` (premis) + `plot-structure` (struktur) + `scene-craft` (scene).
  - `hook (from hook-craft)` → hook dari `hook-machine` (rubric hook 3 detik) yang sudah terpasang. Skill `hook-craft` **tidak terpasang.**
  - Kalau hanya ada ide: buat beat sheet cepat dulu — premis, 3–7 beat, titik balik (turn), ending — baru tulis naskah.
- **Tanpa `.creator/profile.md` / `.creator/taste.md`.** Tidak ada file profil kreator; suara/energi/humor mengikuti character bible lane (`~/workspace/agent-naskah/bible-<lane>.md`) + ledger (`~/workspace/agent-naskah/ledger.md`). Dial `profanity` hulu = **NOL** (family-safe mutlak, semua lane). Baca bible lane dulu sebelum menulis.
- **Aturan gaya Inggris → Indonesia, TTS-ready (INTI menang):**
  - "Write for the ear" = tulis untuk telinga Bahasa Indonesia yang diucapkan TTS: kalimat pendek, satu napas per baris, kata terkuat di akhir baris, bahasa sehari-hari yang enak didengar (bukan bahasa buku).
  - "Contractions" (Inggris) → bentuk lisan Indonesia yang wajar ("nggak", "udah", "nggak usah" dst. sesuai register lane), konsisten per lane, tetap mengikuti EYD untuk teks layar (skill `indonesia-eyd-writing-skill`).
  - "No parentheses" = tidak ada tanda kurung di baris ucapan (narasi/dialog). Tanda kurung hanya untuk arahan produksi di dalam field `Visual:` / `SFX/musik:` bila perlu.
  - TTS-ready penuh (INTI poin 8): angka, singkatan, satuan, istilah Arab ditulis cara baca ("Rp" → "rupiah", "%" → "persen", "km" → "kilometer", tahun dieja). Istilah Arab: transliterasi konsisten + arti singkat saat pertama muncul.
- **Kalibrasi ulang WPM — angka hulu DIBATALKAN.** Hulu menulis "~150 wpm conversational, ~170–180 wpm punchy Shorts, ~130 wpm calm documentary" — angka itu **tidak dipakai**. Yang berlaku adalah WPM lane INTI (kalibrasi awal, perbarui dari durasi aktual `[JADI]` editor tiap 10 naskah jadi):

  | Lane | Durasi | WPM | Perkiraan kata ucapan |
  | --- | --- | --- | --- |
  | LS Example Lane | 2–3 mnt/part | 120 | ±240–360 |
  | TC Example Lane | 2–3 mnt/part | 150 | ±300–450 |
  | TK Example Lane | 2–3 mnt/part | 150 | ±300–450 |
  | KH Example Lane (hadits/kata-kata/doa) | 60–90 dtk | 125 | ±125–190 |
  | KH Example Lane (kisah/true story) | 90 dtk–2 mnt | 125 | ±190–250 |
  | SH Example Lane | 2–3 mnt/part | 110 | ±220–330 |
  | FU Example Lane | 60–90 dtk | 150 | ±150–225 |

  Hitung kata ucapan (narasi + dialog saja, bukan arahan visual) → durasi = kata ÷ WPM lane; tulis estimasi durasi per scene. Estimasi jauh di luar target = preflight FAIL.
- **Format naskah — format INTI, bukan format produksi hulu.** Setiap beat ditulis sebagai SCENE INTI: `Visual:` (prompt gambar siap generate, vertikal 9:16, sebut referensi karakter/gaya dari bible lane; lane motion tulis ilustrasi berlapis + gerakan parallax/zoom/pan), `Narator:` / `Karakter:` (TTS-ready), `SFX/musik:`, estimasi durasi. Dilengkapi `HOOK (0-3 dtk)`, `PENUTUP + hikmah/punchline 1 kalimat`, `CAPTION DRAFT` (maks 400 karakter), `HASHTAG` (maks 5). Struktur file lengkap mengikuti `AGENT-NASKAH-INTI__2.md` (ID `NSK-YYMMDD-KODE-NN`, `LANE:`, `KUNCI TOPIK`, `SUMBER`, `CATATAN KONTINUITAS`).
- **Overlap dengan `short-form-video-script` (±50%, tetap dipasang — catat pembagiannya):**

  | Sama (overlap) | Beda |
  | --- | --- |
  | Hook 3 detik pertama paling kuat | `script-writing` = kerajinan naskah umum lintas format (voiceover, talking-head, skit, dialog, animasi); `short-form-video-script` = framework WATCH khusus video vertikal pendek 9:16 |
  | Satu loop terbuka setiap saat / open loop di tengah | `script-writing` menekankan "satu napas per baris, kata terkuat terakhir, jangan narasikan yang terlihat"; `short-form` menekankan dua jalur sound-off + sound-on dan teks layar yang membawa cerita saat mute |
  | Hitung kata → durasi, potong baris yang tidak menghasilkan detik berikutnya | `script-writing` memakai beat sheet sebagai input dan mengetatkan naskah yang sudah ada; `short-form` memakai 5 varian hook, cut-test, dan loop penutup/replay |
  | Bayar janji hook, akhiri saat cerita selesai, CTA singkat setelah payoff | `short-form` punya aturan CTA/loop/replay yang lebih rinci; `script-writing` hanya "CTA singkat setelah payoff" |

  **Rute pakai:** naskah video pendek vertikal 9:16 → kerangka pakai `short-form-video-script` (WATCH); penulisan dan pengetatan baris-per-baris (telinga dulu, satu napas, jangan narasikan visual) → pakai `script-writing` ini. Keduanya bermuara ke format SCENE INTI yang sama; bila bertentangan, INTI menang, lalu `short-form-video-script` untuk soal vertikal/retensi.
- **Fakta & sumber — aturan INTI menang atas "list sources under the script" hulu.** Fakta/klaim ditulis di field `SUMBER` format INTI dengan `Peringkat: A` atau `Peringkat: B`; peringkat C tidak dipakai. LS/KH: ayat wajib surah+nomor, teks Arab disalin dari API/mushaf bukan ingatan; hadits wajib sahih/hasan + perawi/kitab/nomor yang bisa dicek. FU: dua sumber independen + tanggal akses. Jangan pernah mengarang kutipan, ayat, hadits, angka, atau statistik. Ragu = jangan pakai.
- **CTA — jangan pakai otomatis.** CTA hulu ("short, after the payoff") hanya dipakai bila cocok dengan lane: LS/KH ajakan merenung/mengamalkan yang lembut; FU ajakan cek sumber; SH cliffhanger part berikutnya; TC/TK punchline. Dilarang: CTA/hook yang memelintir kisah/hadits/ayat demi clickbait, janji yang tidak dibayar naskah, "like & subscribe" hafalan.
- **Aturan keras INTI yang tidak boleh dilanggar skill ini:**
  - Wajah nabi/tokoh suci TIDAK ditampilkan (LS/KH): cahaya, dari belakang, atau narasi. Tulis tegas di prompt scene.
  - Fiksi SH jangan diklaim kisah nyata; jangan pakai kasus nyata yang ada korbannya. FU: satu video satu fakta; hook boleh mengajukan klaim viral sebagai pertanyaan, isi wajib meluruskan; jangan klaim absolut dan jangan sebar hoaks.
  - Hook 3 detik pertama: pertanyaan/kejadian paling kuat, bukan pembukaan datar. Rotasi hook: pola hook sama maks 2 kali dalam 7 hari per lane; kalimat pertama tidak sama dengan 10 naskah terakhir lane itu (cek ledger).
  - Anti-dobel: cek `kunci-topik` di ledger sebelum menulis; kunci topik sama di lane sama = berhenti, lapor owner.
  - Satu sesi satu lane; topik dipilih sendiri dengan cek ledger; perintah hanya dari owner.
- **Yang TIDAK dilakukan skill ini:** tidak meng-generate video/audio, tidak mempublikasikan, tidak mengirim ke Telegram (kirim hanya lewat preflight + `telegram_api.py` ke topik (team topic) setelah lulus QC), tidak menjamin viral.

## Script Writing

Naskah adalah rencana suara+gambar, bukan esai. Setiap baris adalah sesuatu yang diucapkan seseorang, sesuatu yang terlihat, atau sesuatu yang terdengar — dan setiap baris menghasilkan detiknya.

Input: beat sheet (dari `story-craft` di script agent; pendukung: `premise-workshop`, `plot-structure`, `scene-craft`) dan hook (dari `hook-machine`). Kalau hanya ada ide, buat beat sheet cepat dulu: premis, 3–7 beat, titik balik, ending.

## The floor

1. **Tulis untuk telinga.** Satu napas per baris. Kata terkuat terakhir. Bentuk lisan Indonesia yang wajar. Tanpa tanda kurung di baris ucapan.
2. **Setiap baris menambah sesuatu yang baru.** Fakta, belokan, gambar, tawa. Kalau satu baris hanya mengulang baris sebelumnya, potong.
3. **Jangan narasikan apa yang terlihat.** Kalau gambar menunjukkan tangki meledak, suara mengucapkan yang tidak bisa ditunjukkan gambar: bunyinya, angkanya, biayanya. (Di format INTI: yang terlihat masuk `Visual:`, yang diucapkan masuk `Narator:`/`Karakter:` — jangan dobel.)
4. **Pas dengan durasi.** Hitung kata ucapan. WPM mengikuti tabel lane di "Adaptasi script agent" di atas — angka hulu (~150/170–180/130) tidak berlaku.
5. **Satu loop terbuka setiap saat.** Tutup satu pertanyaan hanya setelah pertanyaan berikutnya sudah terbuka.
6. **Berhenti saat cerita selesai.** Tanpa rekap. CTA singkat dan datang setelah payoff.
7. **Fakta bisa dicek.** Kejadian, orang, dan angka nyata: cantumkan sumber di field `SUMBER` format INTI (peringkat A/B). Jangan pernah mengarang kutipan.
8. **Suara mengikuti profil lane.** Baca character bible lane (`~/workspace/agent-naskah/bible-<lane>.md`); profanity NOL, energi dan humor sesuai bible lane.

## Procedure (script agent — prosedur hulu kosong, diisi di sini)

Bagian `Procedure` hulu kosong pada sumber yang diaudit, jadi prosedur di bawah ini ditulis untuk script agent berdasarkan 8 aturan lantai di atas dan aturan INTI.

1. **Baca dulu:** bible lane + ledger (cek `kunci-topik` anti-dobel, cliffhanger/character bible terakhir). Tentukan lane, durasi target, dan WPM lane dari tabel di atas.
2. **Beat sheet cepat bila belum ada:** premis satu kalimat, 3–7 beat, titik balik, ending. Tiap beat = satu SCENE INTI. Satu beat, satu hal baru.
3. **Hook dulu:** tulis hook 0–3 detik (pertanyaan/kejadian paling kuat) dari `hook-machine`; cek rotasi hook di ledger. Hook harus dibayar naskahnya — tanpa bait-and-switch.
4. **Tulis per scene:** `Visual:` (apa yang terlihat, 9:16, referensi bible), `Narator:`/`Karakter:` (satu napas per baris, kata terkuat terakhir, TTS-ready), `SFX/musik:` bila perlu. Jangan narasikan apa yang sudah terlihat di `Visual:`.
5. **Hitung kata → durasi:** hitung kata ucapan (narasi + dialog) per scene dan total; durasi = kata ÷ WPM lane. Di luar target lane = potong atau tambah beat, jangan memaksa.
6. **Cek loop:** di setiap titik naskah harus ada satu pertanyaan terbuka. Tutup loop hanya setelah loop berikutnya terbuka. Ending = payoff, lalu CTA singkat sesuai lane (atau tanpa CTA).
7. **QC + preflight:** sumber A/B lengkap di field `SUMBER`, wajah nabi aman (LS/KH), caption draft maks 400 karakter, hashtag maks 5, lalu jalankan `preflight_naskah.py`. FAIL = perbaiki, jangan kirim.

## Output

Naskah lengkap dalam format INTI (`AGENT-NASKAH-INTI__2.md`): ID, LANE, KUNCI TOPIK, ANGLE, JUDUL, DURASI TARGET, SUMBER (peringkat A/B), KARAKTER, HOOK (0-3 dtk), SCENE 1…n (Visual / Narator / Karakter / SFX/musik / estimasi durasi), PENUTUP + hikmah/punchline 1 kalimat, CAPTION DRAFT, HASHTAG, CATATAN KONTINUITAS. Siap dibaca TTS dan dieksekusi editor tanpa menebak-nebak.
