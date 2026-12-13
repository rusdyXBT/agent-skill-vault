<!-- Copied into Agent Skill Vault. Source: bundle OwO (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Clipper Skill — Bikin Video Vertikal (Shorts) + Video Harian Anak

## ⭐ v6 — CLIPPER SAJA, ANALISA TREN DULU (21 Nov 2026)

**Fokus skill ini sekarang: CLIPPER SAJA.** Clip = potong + edit footage yang
sudah ada (gameplay ML/GTA/Roblox/Minecraft/FF/CoC, trailer resmi, stream/VOD)
jadi clip pendek vertikal yang rame. **Animasi berat DILARANG** — karakter
animasi dari nol (primitif Blender, SVG gerak, foto digeser) sudah terbukti
gagal (Milo v1/v2/v3 + kucing 3D primitif = kentang, 21 Nov 2026). Yang
BOLEH: edit footage + teks animasi + subtitle + beat-sync + transisi +
zoom + slow-mo + reaction-cam overlay.

**LANGKAH 0 — ANALISA TREN DULU, SEBELUM EDIT APA PUN.** Jangan asal pilih
game atau format. Setiap kali bikin clip baru:
1. Buka YouTube Trending Indonesia (youtube.com/feed/trending) + TikTok
   Discover + ScrollSonar gaming (scrollsonar.com/trends/niches/gaming) +
   Mellow Hub (mellow.world/hub/blog/trends-this-week).
2. Catat 5–10 video clipper teratas minggu ini: game apa, format apa, hook
   detik pertama apa, durasi berapa, suara apa, kenapa rame.
3. Pilih format + game dari data itu. Ikutin FORMAT-nya, jangan copas isinya.
4. Data tren 21 Nov 2026 (contoh — WAJIB cek ulang tiap clip baru): GTA 6
   mendominasi (@gta_6.2026 20,4 jt views/4 hari, #gta6; @jcupp_33 GTA 5
   reaction 12,3 jt; Windah Basudara GTA 6 3,7 jt) · Roblox (@goopie.yt
   5,1 jt; @gamechanger_off 4 jt; #robloxfyp) · ML ("Namatin ML tapi Saber
   Only" 258K, +11K/jam) · CoC (spekulasi TH19 + Blizzard Axe) · Format
   menang: satu tugas di beberapa level side by side · series bernama +
   nomor episode · training arc · livestream survival clip + reaction-cam
   (15–40 detik, 1 stream 3 jam = 4–6 clip) · hook detik pertama (payoff
   di-flash dulu, dikasih 10–20 detik kemudian) · original sound (7 dari
   10 clip gaming teratas pakai suara asli) · durasi 15–40 detik, vertikal
   1080x1920, 30fps.
5. **Footage HARUS legal:** gameplay sendiri, trailer resmi, atau potongan
   pendek transformatif (klip singkat + komentar/reaksi/edit sendiri).
   JANGAN re-upload video orang lain utuh — copyright strike + bounty
   ditolak. Kalau ragu, pakai footage sendiri atau trailer resmi.

## ⭐ ATURAN EMAS — SKILL YANG KEPAKE WAJIB DIPAKE (21 Nov 2026)

**Kalau sebuah skill dari 20 repo di bawah ini KEPAKE buat video yang lagi
dibikin, skill itu WAJIB dipake — ga boleh di-skip dengan alasan "opsional".**
Kolom "Prioritas" di tabel 20 repo sudah diupdate: tidak ada lagi alasan
"opsional" buat skill yang kepake. Alasan aturan ini: video GTA 6 (clipper-01)
kehilangan WhisperX (subtitle), librosa (beat-sync), dan Remotion (teks
animasi) karena ketiganya dikira "opsional" — padahal semuanya kepake buat
clip. Jangan ulangi kesalahan itu.

**Cara menentukan "kepake":** JANGAN tentuin manual — jalanin
`scripts/clipper-skill-selector.py <clip|animasi-2d|animasi-3d>` SEBELUM
build. Tool itu yang tentuin skill wajibnya (otomatis, bukan tebakan).
64-tool-selector HANYA milih submit-tools (106) — skill clipper (20 repo)
BUKAN bagiannya, jadi kalau cuma jalanin 64, skill clipper ga kepilih
otomatis. Itu kenapa video GTA 6 kehilangan WhisperX/librosa/Remotion.
**Urutan wajib sebelum build video apa pun:**
`clipper-skill-selector.py <tipe> --check` → install yang BELUM → baru build.

### MAPPING — skill wajib per tipe video

| Tipe video | Skill WAJIB | Skill JANGAN |
|---|---|---|
| **Clip** (edit footage jadi Short, misal bounty clipper) | 01 motion-design (pacing/timing) · 14 Remotion (teks animasi) · 17 Openverse (musik/SFX) · 18 librosa (potongan ikut beat) · 19 WhisperX (subtitle) · 20 FFmpeg (export) | 07 Blender, 08 Three.js, 15 Manim (itu buat animasi dari nol, bukan edit footage) |
| **Animasi 2D** (karakter digambar, gerak di layar) | 01 motion-design · 13 GSAP atau 14 Remotion (gerakan) · 16 Lottie (elemen vektor) · 17 Openverse · 18 librosa · 20 FFmpeg | 07 Blender, 08 Three.js (itu 3D) |
| **Animasi 3D** (karakter 3D, gaya Pixar) | 01 motion-design · 07 Blender (SATU-SATUNYA jalan 3D di sini — lihat bawah) · 17 Openverse · 18 librosa · 20 FFmpeg | 13 GSAP, 16 Lottie (itu 2D) |

### ⭐ ATURAN "BUKAN FOTO" — animasi itu KARAKTER GERAK, bukan gambar digeser

- **DILARANG:** gambar diam (foto/AI image) yang cuma di-zoom, di-pan, atau
  di-slide. Itu BUKAN animasi — itu slideshow. Video Milo v1 dan v2 GAGAL
  karena ini.
- **DILARANG:** gambar 2D (SVG) yang cuma digeser/rotate/scale sebagai satu
  kesatuan. Itu juga BUKAN animasi beneran. Video Milo v3 (SVG) GAGAL karena
  ini — karakternya datar, bukan 3D.
- **WAJIB:** karakter DIBANGUN dari bentuk (SVG 2D atau primitif 3D), dan
  TIAP BAGIAN bergerak SENDIRI: kaki jalan gantian, ekor goyang, mata kedip
  + membesar, badan squash & stretch, kepala muter pas jatuh, partikel
  meledak. Kalau karakternya ga punya bagian yang gerak sendiri, itu bukan
  animasi — ULANG dari nol.
- **Animasi 3D = Blender.** AI video generator ke-block di region ini
  (HTTP 403, permanen — jangan dicoba lagi). Three.js/WebGL GA JALAN di
  headless (WebGL context gagal dibuat, sudah dicoba angle + swiftshader).
  Jadi satu-satunya jalan animasi 3D di sini: **Blender (repo #07)**,
  render headless dengan Workbench (software, tanpa GPU). Blender 4.2
  di-install dari download.blender.org (bukan apt — apt ga ada paketnya),
  butuh lib EGL/GL (`sudo apt install libegl1 libgl1 libglvnd0 libx11-6
  libxi6 libxrender1 libxext6 libxfixes3 libxkbcommon0`).
  Workflow Blender: bangun karakter dari primitif (sphere/cone/cylinder),
  keyframe tiap 5 frame (jalan, jongkok, lompat parabola, jatuh, partikel,
  pusing, ketawa), render 1080x1920 30fps, lalu tambah audio sinkron
  dengan ffmpeg. Contoh lengkap: `~/workspace/makefun/clipper-test/build_milo_3d.py`.
  **⚠️ PELAJARAN 21 Nov 2026 — KARAKTER PRIMITIF JELEK:** karakter kucing
  yang dibangun dari primitif (bola/kerucut/silinder) HASILNYA KAYAK
  KENTANG — mulut nutupin muka, warna coklat kusam, proporsi hancur
  (bukti: screenshot user 20:37 WIB). **JANGAN pakai karakter primitif
  buat animasi karakter.** Blender di sini BOLEH dipakai buat: gerakan
  kamera, objek sederhana (bola mantul, kotak, partikel), teks 3D, dan
  adegan tanpa karakter. Buat KARAKTER, jalannya: model 3D beneran (file
  .blend/.glb dari sumber berlisensi) ATAU animasi 2D (SVG/Lottie).
  Jangan pernah kirim karakter primitif ke user — itu buang waktu.

## Asal skill ini (baca dulu)

Skill ini dibangun dari DUA sumber:

1. **20 repo Motion Studio dari post X @okapi_fukugyo** (status 2122626196949311747) —
   daftar repo + ringkasan + instalasi praktis ada di bawah. Semua URL sudah
   diverifikasi 21 Nov 2026: **20 hidup semua (HTTP 200)** (lihat tabel verifikasi).
2. **Workflow clipper a bounty platform yang TERBUKTI** — bounty gta6-clipper-01 ($500):
   video 28 detik vertikal 1080x1920, dipotong dari trailer resmi dengan ffmpeg,
   hook ledakan 0–3 detik, pitch 6 detik sebagai overlay (bukan takeover 12 detik),
   voice sendiri, verify dengan ffprobe. Pola potong + crop + teks + audio di skill
   ini diambil dari `build_clip.sh` / `build_clip_v2.sh` yang sudah jalan.

Skill ini BUKAN salinan post X. Kalau isi post berubah, update tabel repo di bawah.

## Kapan pakai skill ini

- Ada **bounty clipper** (bikin clip video buat views) — pakai skill ini di tahap
  BUILD, SETELAH 64-tool-selector + analisa top 1 (lihat "Integrasi bounty clipper").
- Mau bikin **video harian YouTube anak-anak** — 3 video/hari, 1 arc cerita.
- Mau motong **long video jadi clip pendek** vertikal (OpusClip-style).

## 20 repo Motion Studio — ringkasan + kapan dipakai + status

Alur standar dari post: **Skill → Adegan → Gerakan → Suara → Selesai**.

| # | Repo | Gunanya | Kapan dipakai | Prioritas | Status 21 Nov 2026 |
|---|------|---------|---------------|-----------|--------------------|
| 01 | motion-design-skill — LottieFiles | Timing, easing, 12 prinsip Disney (file skill teks buat agent) | SEMUA video — aturan gerak dasar | **WAJIB** | 200 hidup |
| 02 | Motion — motiondivision/motion | Gerakan pegas (spring) + transisi layar (library JS) | Animasi web/React | Opsional | 200 hidup |
| 03 | Remotion Skills — remotion-dev/skills | Skill resmi buat video dengan Remotion | Video via Remotion | Opsional | 200 hidup |
| 04 | hairline — hairline.lucasmarkes.com/skills · GitHub lucasmarkes/hairline | Ide/SVG jadi garis sketsa bergerak | Intro garis/sketsa | Opsional | 200 hidup |
| 05 | anatomy — skills.wheresryan.sh/anatomy · GitHub wheresryan22/anatomy | Mesin/mekanisme jadi ilustrasi 3D | Video penjelasan mesin | Opsional | 200 hidup |
| 06 | anatomy-reveal — GitHub annnguyentt/anatomy-reveal-skill | Diagram perakitan produk + video | Video penjelasan produk | Opsional | 200 hidup |
| 07 | Blender — blender/blender | Rigging 3D + animasi karakter | Animasi 3D | **WAJIB buat animasi 3D — satu-satunya jalan 3D di sini (AI video ke-block, WebGL headless gagal)** | 200 hidup |
| 08 | Three.js — mrdoob/three.js | Adegan 3D + teknik kamera (WebGL) | Adegan 3D | **JANGAN — WebGL ga jalan headless di sini (sudah dicoba, gagal)** | 200 hidup |
| 09 | react-three-rapier — pmndrs/react-three-rapier | Fisika nyata di 3D | Fisika 3D | **BERAT** | 200 hidup |
| 10 | react-postprocessing — pmndrs/react-postprocessing | Blur cahaya, bokeh, nuansa film | Polish visual 3D | **BERAT** | 200 hidup |
| 11 | three.quarks — Alchemist0823/three.quarks | Jejak partikel + efek | Efek partikel 3D | **BERAT** | 200 hidup |
| 12 | Tweakpane — cocopon/tweakpane | Sesuaikan parameter live (panel GUI) | Tuning animasi | Opsional | 200 hidup |
| 13 | GSAP — greensock/GSAP | Timeline animasi (gratis, web) | Animasi HTML/web | **WAJIB buat animasi 2D** | 200 hidup |
| 14 | Remotion — remotion-dev/remotion | Mesin pembuat video dengan React | Video via kode React | **WAJIB buat clip (teks animasi) + animasi 2D (butuh Node 18+)** | 200 hidup |
| 15 | Manim — ManimCommunity/manim | Animasi penjelasan, rumus, ilustrasi (Python) | Video edukasi (angka/huruf bergerak) | Opsional | 200 hidup |
| 16 | Lottie — airbnb/lottie-web | Pemutaran animasi vektor ringan (JSON) | **Video harian anak — animasi ringan** | **WAJIB** | 200 hidup |
| 17 | Openverse API — api.openverse.org/v1/ | Efek suara + musik gratis, tanpa API key | SEMUA video — musik/SFX | **WAJIB** | 200 hidup |
| 18 | librosa — librosa/librosa | Deteksi ketukan lagu, sinkron gerakan dgn musik (Python) | Sinkron gerakan ke beat | **WAJIB — semua video pakai musik** | 200 hidup |
| 19 | WhisperX — m-bain/whisperX | Timing subtitle otomatis | Subtitle otomatis | **WAJIB buat clip (subtitle)** | 200 hidup |
| 20 | FFmpeg — FFmpeg/FFmpeg | Ekspor + konversi video/audio | **SEMUA video — tulang punggung export** | **WAJIB** | 200 hidup |

### Stack prioritas (yang ringan + langsung kepake)

- **WAJIB install dulu:** FFmpeg + motion-design-skill + Lottie + Openverse + librosa.
- **Kalau bisa Node.js:** Remotion + remotion-dev/skills + GSAP + Motion.
- **Kalau bisa Python berat:** Manim, WhisperX.
- **Animasi 3D:** Blender (satu-satunya jalan — AI video ke-block region,
  Three.js/WebGL ga jalan headless). JANGAN pakai Three.js di sini.
- **JANGAN dipaksakan di HP kentang / mesin lemah:** react-three-rapier,
  react-postprocessing, three.quarks (3D berat, GB-an, render lambat).
  Catat sebagai opsional, bukan wajib.

### Cara install praktis

```bash
# FFmpeg (wajib) — cek dulu, kebanyakan mesin sudah ada:
ffmpeg -version || sudo apt install -y ffmpeg

# motion-design-skill (wajib, cuma file teks):
git clone --depth 1 https://github.com/LottieFiles/motion-design-skill.git
# baca SKILL.md di dalamnya sebelum bikin animasi apa pun

# Lottie (wajib buat video harian anak) — file animasi JSON, diputar ringan:
# pakai lottie-web (npm i lottie-web) atau lottieFiles player; file .json kecil.

# Openverse (wajib, tanpa API key, tanpa daftar):
curl "https://api.openverse.org/v1/audio/?q=happy&license_type=commercial&page_size=5"
# unduh mp3 yang lisensinya bebas, simpan di folder audio/ proyek.

# librosa (sinkron beat, Python):
pip install librosa

# GSAP (animasi web, gratis):
npm install gsap

# Remotion (opsional, butuh Node 18+):
npx create-video@latest
# skill resminya: git clone --depth 1 https://github.com/remotion-dev/skills.git

# WhisperX (opsional, subtitle otomatis — berat, model diunduh sekali):
pip install whisperx

# Manim (opsional, edukasi):
pip install manim
```

## Alur kerja standar — Skill → Adegan → Gerakan → Suara → Selesai

1. **Skill** — pilih repo/skill yang dipakai buat video ini (minimal:
   motion-design-skill buat prinsip gerak + FFmpeg buat export). Tulis di plan.
2. **Adegan** — susun daftar adegan: tiap adegan = apa yang terlihat, durasi
   (detik), teks di layar, transisi. Total durasi = target (Short ≤ 60 detik).
3. **Gerakan** — animasi tiap adegan: timing + easing (12 prinsip Disney dari
   motion-design-skill: squash & stretch, anticipation, staging, slow in/out,
   arcs, secondary action, dll). Potongan cepat ~2 detik per shot (bukti clipper:
   potongan 6 detik terasa lambat; ~2 detik terasa hidup). Lottie buat elemen
   vektor ringan, GSAP/Remotion kalau via kode.
4. **Suara** — musik/SFX dari Openverse (gratis, tanpa key), narasi/voice sendiri
   (jelas, jangan pelan), sinkron gerakan ke ketukan (librosa), subtitle
   (WhisperX atau tulis manual di plan — manual lebih cepat + akurat).
5. **Selesai** — export FFmpeg 1080x1920 30fps, lalu VERIFY (scripts/verify_clip.py):
   resolusi, durasi, audio ada, faststart. Gagal verify = jangan upload.

## Cara bikin Short dari NOL (konsep → naskah → visual → voice → edit → verify)

1. **Konsep (1 kalimat):** apa yang bikin orang BERHENTI scroll? Tulis hook-nya.
   Contoh terbukti: "Lucia nembak lewat ledakan, 0–3 detik, teks 'THIS IS GTA 6.'"
2. **Naskah/pitch:** tulis kalimat voice + teks layar per segmen (lihat templates/naskah-episode.md).
   Aturan pitch: MAKSIMAL 6 detik sebagai overlay di atas aksi yang jalan terus.
   JANGAN takeover 12 detik (itu yang bikin v1 clipper terasa seperti iklan).
3. **Visual/frame:** kumpulkan sumber visual (footage resmi / animasi Lottie /
   gambar sendiri). PROBE dulu: potong frame contoh, lihat, baru pakai.
   Jangan pakai footage yang sudah dipakai entry lain di board yang sama.
4. **Voice:** rekam/Tulis narasi sendiri, jelas, tempo cepat. Simpan mp3.
   Voice masuk di detik pitch (delay = detik mulai pitch, mis. 12300 ms).
5. **Edit (ffmpeg):** pakai scripts/build_short.py + plan JSON. Pola terbukti:
   `trim → crop 9:16 tengah → scale 1080:1920 → eq saturation 1.15 contrast 1.05
   → unsharp → fps 30 → concat → drawtext (teks + box hitam 0.55) → audio
   dipotong per segmen + volume turun 0.28 saat pitch + voice di-mix`.
6. **Verify:** scripts/verify_clip.py — harus PASS semua sebelum upload/submit.

## Cara motong long video jadi clip pendek (OpusClip-style)

1. Tonton / probe long video, catat momen-momen kuat (aksi, punchline, reaksi).
2. Pilih 1 momen = 1 clip (15–60 detik). Jangan gabung 2 momen beda topik.
3. Potong dengan scripts/clip_vertical.py: `--input long.mp4 --start 48.6
   --end 51.1 --out clip.mp4` (+ `--caption "TEKS"` kalau perlu).
   Script otomatis crop tengah 9:16 → 1080x1920, saturasi/kontras naik dikit,
   unsharp, 30fps.
4. Caption/subtitle: tulis manual di plan (lebih akurat dari auto), atau
   WhisperX kalau mau otomatis.
5. Verify + beri judul yang bikin penasaran (curiosity gap), bukan judul datar.

## Sistem video harian YouTube (animasi lucu anak-anak)

Target: anak-anak. Bahasa sederhana, visual cerah, humor ringan.
**TANPA kekerasan, TANPA kata kasar, TANPA jumpscare.**

- **3 video/hari**, upload di jam BERBEDA, jarak **minimal 5 jam**.
  Contoh (CONTOH, bukan aturan kaku): 07:00, 12:00, 17:00 WIB.
  Kalau harinya padat, geser jamnya — yang penting jarak ≥ 5 jam.
- **3 video dalam 1 hari = 1 ARC cerita yang nyambung:**
  Episode 1 = setup (kenal karakter + masalah muncul),
  Episode 2 = konflik (masalah membesar, usaha gagal lucu),
  Episode 3 = resolusi (masalah selesai, punchline + pelajaran kecil).
  Judul nyambung: "… (Bagian 1/3)", "(Bagian 2/3)", "(Bagian 3/3)".
- **KONSEP + ALUR CERITA HARUS MENARIK (WAJIB):** konsep dan alur cerita
  3 video harus bikin anak penasaran + ketawa, bukan datar. Syarat menarik:
  masalahnya relatable (anak ngerti), ada kejutan/twist lucu di tengah,
  ada usaha gagal yang kocak sebelum berhasil, punchline di akhir yang
  bikin ketawa. Kalau konsepnya terasa datar/biasa aja, GANTI konsepnya —
  jangan dipaksakan.
- **KONSEP TIAP HARI HARUS BEDA (WAJIB):** tema/cerita/konsep 3 video hari ini
  harus BEDA dari hari kemarin dan hari-hari sebelumnya. Jangan ulang konsep
  yang sama (jangan hari ini "Kiko si Kucing cari ikan" besok "Kiko si Kucing
  cari ikan" lagi). 3 episode dalam 1 hari nyambung (1 arc), tapi arc besok =
  cerita baru. Sebelum bikin rencana harian, cek dulu konsep hari-hari
  sebelumnya — kalau sama, ganti.
- **Konsistensi karakter (WAJIB):** nama, warna, bentuk, ciri visual, dan suara
  karakter SAMA di 3 episode. Isi templates/karakter.md sekali per seri, jangan
  ubah-ubah tiap episode.
- **Durasi:** 30–60 detik per episode (Short). Total arc ~2–3 menit.
- **Andalan teknis:** Lottie (animasi vektor ringan) + motion-design-skill
  (12 prinsip Disney: timing/easing) + Openverse (musik/SFX gratis) + FFmpeg
  (export). Remotion kalau agent sanggup Node.js. Efek RINGAN (HP kentang).
- **IKUTI TREN (cek tiap minggu, tren berubah):** sebelum bikin rencana
  mingguan, cek apa yang lagi rame di animasi anak. Data 20 Nov 2026:
  format PALING MELEDAK = pelajaran di dalam cerita lucu (contoh PresentHunt
  — 1 karakter, 1 masalah, 1 pelajaran: safety/berbagi/sopan santun/giliran,
  24 JUTA views/hari di Shorts). Topik rame minggu itu: Dandy's World 1.0
  update (11,9 jt views), Skibidi Toilet 83 (915rb), KPop Demon Hunters Rumi
  (3,1 jt), Sonic crafts (+1715%). JANGAN jiplak karakter/topik orang —
  pakai FORMAT-nya (pelajaran dalam cerita + 1 karakter + 1 masalah +
  payoff lucu), isi ceritanya bikin sendiri. Cek tren terbaru di
  trendreport.com/trends/kids-and-animation/ sebelum rencana mingguan.

## Analisa — kenapa video-video itu menarik (pakai buat konsep harian)

Analisa dari data tren 20 Nov 2026. Ini pola yang bikin video anak ditonton
berulang + disukai ortu (jadi ditontonin lagi):

1. **1 karakter + 1 masalah + 1 payoff (PresentHunt, 24 jt views/hari):**
   Anak langsung ngerti siapa + masalahnya apa dalam 1 detik. Pelajaran
   (safety/berbagi/sopan santun/giliran) disembunyikan DI DALAM cerita lucu
   — anak ketawa, ortu senang (edukatif), video diulang-ulang. Ini format
   PALING AMAN buat video harian: tiap hari 1 masalah sehari-hari yang beda.
2. **Serial/b episode nyambung (Skibidi Toilet ep 83, Dandy's World):**
   Anak balik lagi karena penasaran lanjutannya. Makanya 3 video/hari kita
   dibikin 1 arc nyambung — penonton nunggu episode berikutnya.
3. **Karakter yang sudah disayang (Sonic, Bluey, Minecraft JJ+Mikey):**
   Jangan jiplak karakter orang — tapi tiru polanya: karakter tetap yang
   sama di semua episode, ciri visual jelas, anak kenal dari thumbnail.
4. **Visual dulu, bahasa belakangan (Oddbods, Pinkfong):**
   Gag lucu yang ngerti tanpa dialog = ditonton di semua negara. Dialog
   sedikit, ekspresi + gerakan yang bicara (12 prinsip Disney).
5. **Kejutan di 3 detik terakhir:** twist lucu / payoff tak terduga di akhir
   bikin anak nonton ulang + share. Tiap episode WAJIB ada twist akhir.
6. **Hook 1 detik pertama:** sesuatu langsung terjadi (jatuh, kaget,
   suara lucu) — jangan buka dengan logo diam / pemandangan lambat.

## Cara analisa YT dulu — konten apa yang lagi rame, lalu ikutin + bedain

WAJIB dilakukan SEBELUM bikin konsep harian / sebelum build clip. Jangan
bikin dari kepala sendiri tanpa liat YT dulu.

### Langkah 1 — Cari konten yang lagi rame di YT
- Buka YouTube Trending + Shorts feed + search kata kunci (misal "kids
  animation", "funny cartoon", "nursery rhyme") + cek
  trendreport.com/trends/kids-and-animation/.
- Catat 5–10 video yang views-nya paling tinggi minggu ini (judul,
  channel, views, durasi, tanggal upload).
- Perhatikan juga video yang views-nya NAIK CEPAT (bukan cuma yang sudah
  besar) — itu tren yang sedang berjalan.

### Langkah 2 — Analisa KENAPA video itu rame (isi tabel ini per video)
| Yang dianalisa | Yang dicatat |
|---|---|
| Hook 1 detik pertama | Apa yang langsung terjadi? (jatuh / kaget / suara lucu / pertanyaan) |
| Format | Pelajaran di cerita? Serial? Slapstick tanpa dialog? Lagu? |
| Karakter | Berapa karakter? Ciri visualnya apa? (warna, bentuk, suara) |
| Masalah | Masalah sehari-hari apa? (berbagi / antri / safety / sopan santun) |
| Struktur cerita | Setup → konflik → usaha gagal lucu → twist → punchline? |
| Durasi + pacing | Berapa detik? Potongan cepat / lambat? |
| Judul + thumbnail | Kata apa yang dipakai? Ekspresi karakter di thumbnail? |
| Yang bikin ketawa | Gag-nya apa? (jatuh / salah paham / ekspresi / suara) |

### Langkah 3 — Ikutin FORMAT-nya, BUKAN isinya
Ambil dari video rame: FORMAT + STRUKTUR + POLA-nya saja.
Contoh: format "1 karakter + 1 masalah + pelajaran di dalam cerita lucu
+ twist di 3 detik terakhir" — format ini BOLEH dipakai.
JANGAN ambil: karakternya, topiknya, ceritanya, leluconnya, judulnya.

### Langkah 4 — Bedain SEMUANYA (ceklist sebelum produksi)
Semua di bawah ini HARUS BEDA dari video yang dianalisa. Kalau ada yang
sama, GANTI:
- [ ] **Konsep** — ide dasarnya beda (masalah beda / situasi beda)
- [ ] **Karakter** — nama beda, bentuk/warna beda, sifat beda, suara beda
- [ ] **Cerita** — alur beda (setup beda, konflik beda, twist beda)
- [ ] **Setting** — tempat beda (rumah / sekolah / pasar / taman / luar angkasa)
- [ ] **Lelucon** — gag beda (jangan pakai lelucon yang sama)
- [ ] **Punchline** — akhiran beda (jangan pakai punchline yang sama)
- [ ] **Judul + thumbnail** — kata + gambar beda
Kalau 7 ceklist ini semua BEDA, konsepmu aman — format sama, isi beda.
Itu yang bikin video rame TANPA jiplak.
- **Perencanaan:** jalankan scripts/plan_day.py tiap pagi (lihat templates/rencana-harian.md).
  Tanpa rencana arc, 3 video hari itu TIDAK nyambung = gagal.
- **Upload:** judul + deskripsi + hashtag lihat templates/upload-checklist.md.
  Video HARUS public dan tetap public sampai hasil keluar (kalau bounty).

## Aturan video (berlaku buat bounty clipper DAN video harian)

- Video harus **ORIGINAL** — hasil edit/animasi sendiri, BUKAN re-upload video orang.
  Footage sumber harus legal dipakai (resmi / lisensi bebas / buatan sendiri).
- Suara/narasi **jelas** (jangan pelan, jangan pecah), musik jangan menenggelamkan voice.
- **Hook 3 detik pertama** — detik 0–3 harus sudah ada aksi / hal paling menarik.
  Jangan buka dengan logo diam / layar hitam / intro panjang.
- Durasi sesuai target: Short **≤ 60 detik**. Bounty clipper: ikut durasi di RULES bounty.
- Tanpa slow middle (bagian tengah lambat), tanpa ending statis (logo diam).
  Tutup dengan payoff (aksi / punchline), bukan layar diam.
- Potongan cepat ~2 detik per shot. Satu shot 6 detik terasa lambat.
- Teks di layar: besar, kontras, box hitam 0.55, jangan menutupi aksi utama.

## Integrasi bounty clipper (WAJIB — skill ini MEMBANTU tools, bukan menggantikan)

Kalau ada bounty clipper, urutannya SELALU begini:

1. **64-tool-selector dulu:** `python3 <submit-tools>/64-tool-selector.py <slug>`
   Tipe clip = **20 MUST-RUN**: 91-tool-version-checker dulu, 01-submit-gate-checker
   TERAKHIR. 82 tools NOT NEEDED jangan dijalankan.
2. **Analisa top 1 dulu** (10-top1-analyzer): kenapa clip top 1 paling banyak views,
   apa celahnya. Konsep video HARUS di atas top 1 — jangan bangun dari konsep sendiri
   tanpa lihat board.
3. **Build pakai skill ini** (tahap BUILD): konsep → naskah → visual → voice →
   edit ffmpeg → verify. Cek konsep dengan 65-concept-scorer (harus BUILD).
4. **Tools MUST-RUN berurutan** (21-polish-checker bandingkan vs top 1,
   87-revision-checker selama build, dst). Lapor tiap tool:
   `Ok sebentar aku jalankan [nama tool]⏳✅`
5. **01-submit-gate-checker TERAKHIR**, baru submit.
6. Tetap sesuai rules bounty: repo **LOKAL** (jangan GitHub), **upload gate**
   (user nilai video dulu sebelum upload ke YouTube), deskripsi berisi kalimat
   bounty word-for-word + play code (cek di kit RULES, jangan dari ingatan).

Skill ini dipakai di tahap BUILD saja. Gate, kuota, deadline, submit = tugas tools.
