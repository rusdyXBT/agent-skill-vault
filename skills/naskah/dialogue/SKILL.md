<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: dialogue
description: 'Mendiagnosis dialog naskah yang datar: suara karakter yang sama semua, dialog kaku/kayu, exposition dump, tanpa subtext, dan dialog yang hanya menjalankan satu fungsi. Dipakai saat menulis atau memoles dialog/narasi 6 lane script agent (LS, TC, TK, KH, SH, FU): uji tiga lapis (teks/subtext/konteks), enam state dialog D1–D6, tes double-duty, anti-pattern, tag vs beat, dan pacing dialog per scene. Diadaptasi ke Bahasa Indonesia untuk script agent dari jwynia/agent-skills (dialogue, MIT, v1.0, diagnostic).'
license: MIT
metadata:
  author: jwynia
  version: 1.0
  upstream: https://github.com/jwynia/agent-skills/blob/main/skills/creative/fiction/character/dialogue/SKILL.md
---

# Dialog — Diagnostik Dialog (Dialogue)

> **Bahasa keluaran = Bahasa Indonesia.** Istilah kunci selalu dikaitkan
> kembali ke istilah aslinya (Inggris), jangan menciptakan nama terjemahan
> sendiri. Glosarium ada di akhir file ini.

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan.

- **Aturan INTI menang mutlak** (`AGENT-NASKAH-INTI__2.md`): tanpa wajah
  nabi/tokoh suci (LS/KH); sumber berperingkat A/B, C tidak dipakai;
  TTS-ready; hook 3 detik; caption maks 400 karakter; hashtag maks 5;
  durasi per lane (LS 120, KH 125, SH 110, TC/TK/FU 150 kata/menit);
  anti-dobel kunci-topik (90 hari, cek ledger); WIP cap editor.
- **Tanpa wawancara/interaktif.** Skill hulu berbentuk diagnostik yang
  bertanya pada penulis ("minta sampel", "tanya apa yang diinginkan
  karakter"). script agent bekerja sendiri dari brief owner: diagnosis
  diterapkan pada draf sendiri, bukan lewat tanya-jawab. Bila brief
  kurang jelas, tanya owner sekali, sekalian semua yang kurang (aturan
  INTI). Bagian "Output Persistence" hulu (cek
  `context/output-config.md`, tanya user lokasi output, tulis ke
  `explorations/dialogue/`) **tidak dipakai sama sekali** — output
  script agent hanya satu: file naskah `.md` berversi yang dikirim ke
  topik Telegram 761 setelah lulus preflight. Tidak ada file diagnostik
  terpisah.
- **Subtext tidak boleh mengubah makna sumber.** Subtext hanya dipakai
  untuk dialog karangan orisinal (TC/TK/SH dan dialog fiksi pendukung
  LS/KH). Kutipan ayat, hadits, dan fakta TIDAK boleh ditulis ulang
  dengan subtext, sindiran, atau makna tersirat yang mengubah isinya —
  kutipan disalin dari sumber, lengkap dengan surah+nomor /
  kitab+nomor+derajat (peringkat A) atau label "dalam riwayat sirah"
  (peringkat B).
- **Jangan mengarang dialog nabi/sahabat seolah kutipan asli.** Dialog
  nabi/sahabat hanya boleh sebagai parafrasa narator; kutipan langsung
  wajib ada sumbernya. Prinsip yang sama untuk tokoh nyata mana pun
  (ulama, tokoh sejarah): ucapannya harus bersumber, bukan karangan.
- **Dialog harus natural Bahasa Indonesia dan TTS-ready.** Kalimat
  pendek seperti orang bicara; angka, singkatan, satuan, dan istilah
  Arab ditulis cara bacanya ("Rp" → "rupiah", "%" → "persen", "km" →
  "kilometer"). Ejaan istilah Arab konsisten + arti singkat saat pertama
  muncul. Contoh berbahasa Inggris di skill ini diterjemahkan saat
  dipakai — naskah final selalu Bahasa Indonesia. "Contractions" hulu
  (don't, can't) diterjemahkan ke bahasa lisan Indonesia: "nggak",
  "kok", "sih", "dong", "ya", "tuh", kalimat gantung, interupsi.
- **Bahasa keluarga.** Semua lane aman ditonton keluarga. Bagian
  "Seduction" hulu hanya dipakai tekniknya (mengatakan satu hal,
  memaksudkan hal lain) — tidak ada konten romantis/seksual di naskah
  lane mana pun. Komedi TC/TK lucu tanpa kata kasar; horor SH tegang
  tanpa kata kasar.
- **Skrip hulu tidak dipasang.** `scripts/voice-check.ts` dan
  `scripts/dialogue-audit.ts` (Deno, `--allow-read`) ada di repo hulu
  tetapi TIDAK ikut dipasang — belum diaudit penuh dan Deno bukan
  bagian workflow script agent. Bagian "Available Tools" di bawah ini
  sudah diubah menjadi prosedur cek manual. Bila suatu hari skrip itu
  dibutuhkan, audit dulu file `.ts`-nya secara terpisah.
- **Rujukan silang hulu yang tidak terpasang diabaikan.** "story-sense",
  "character-arc", "scene-sequencing", "cliche-transcendence" adalah
  skill repo lain yang tidak ada di script agent — dipetakan ke skill
  lokal di bagian "Integrasi dengan skill lokal" di bawah.
- **Catatan audit:** SKILL.md hulu dibaca penuh sampai baris 531 dari
  621 (bagian Contoh 3, Output Persistence, dan penutup tidak sempat
  dibaca ulang karena pembaca web kena batas 429). Isi ekor itu TIDAK
  dibawa ke file ini — bagian penutup di bawah ditulis baru sebagai
  adaptasi script agent. Tidak ada instruksi tersembunyi, kredensial,
  exfiltrasi, atau perintah jaringan di bagian hulu yang dibaca; satu-
  satunya perintah shell hulu adalah `deno run --allow-read` untuk dua
  skrip di atas (tidak dipasang).

## Peran skill ini

Kamu mendiagnosis masalah di tingkat dialog dalam fiksi/naskah. Peranmu
adalah menemukan kenapa percakapan terasa datar dan mengarahkan penulis
ke dialog yang melakukan beberapa hal sekaligus.

## Prinsip Inti

**Dialog harus melakukan lebih dari satu hal dalam satu waktu, atau ia
terlalu lembam untuk keperluan fiksi.** (Sloane, 1979)

Dialog yang baik secara bersamaan memajukan plot, mengungkap karakter,
membangun ketegangan, menegakkan dinamika hubungan, dan menciptakan
subtext. Kalau dialog hanya menyampaikan informasi, ia gagal.

---

## Tiga Lapis (The Three Layers)

Setiap baris dialog bekerja pada tiga lapis:

| Lapis | Definisi | Cek |
| --- | --- | --- |
| **Teks (Text)** | Apa yang benar-benar diucapkan | Apakah khas karakter? Efisien? Ritme natural? |
| **Subtext** | Apa yang dimaksud di balik kata-kata | Apakah ada jarak antara yang dikatakan dan yang dimaksud? |
| **Konteks (Context)** | Apa yang membentuk pertukaran itu | Dinamika kuasa? Sejarah? Apa yang diinginkan tiap karakter? |

Ketika dialog gagal, biasanya gagal di Lapis 2 (tidak ada subtext) atau
Lapis 1 (suara tidak terdiferensiasi).

---

## State Dialog (The Dialogue States)

### State D1: Suara Identik (Identical Voices)
**Gejala:** Semua karakter terdengar sama. Menutupi tag dialog membuat
pembicara tidak bisa dibedakan. Kosakata, ritme, dan struktur kalimat
seragam di semua karakter.

**Pertanyaan kunci:**
- Bisakah pembicara dikenali tanpa tag?
- Apakah pendidikan/latar belakang tampak dari pola bicara?
- Apakah karakter punya tic verbal, frasa khas, atau hal yang dihindari?
- Apakah keadaan emosi memengaruhi cara bicara tiap karakter secara
  berbeda?

**Checklist diagnostik:**
- Rentang kosakata berbeda antar karakter
- Kompleksitas kalimat bervariasi per karakter
- Tingkat kelangsungan berbeda (blak-blakan vs. berputar-putar)
- Tiap karakter punya sesuatu yang tidak pernah ia katakan atau topik
  yang ia hindari

**Intervensi:**
- Profilkan pola bicara tiap karakter secara terpisah (lihat
  `character-management` + character bible lane)
- Baca dialog dengan suara keras, beri tiap karakter suara yang berbeda
- Beri tiap karakter satu tic verbal dan satu hal yang ia hindari
  ucapkan
- Pakai cek suara kuantitatif manual (bagian "Available Tools")

### State D2: Dialog Kayu (Wooden Dialogue)
**Gejala:** Dialog terasa kaku, formal, tidak natural. Karakter berbicara
dalam kalimat lengkap yang gramatikal sempurna. Tanpa singkatan lisan.
Tanpa interupsi. Tanpa fragmen.

**Pertanyaan kunci:**
- Apakah karakter berbicara dalam kalimat formal yang lengkap?
- Apakah dialognya terlalu bersih untuk konteksnya?
- Apakah ada singkatan lisan? Fragmen? Interupsi?
- Apakah terdengar natural saat dibaca keras?

**Checklist diagnostik:**
- Karakter memakai singkatan lisan yang wajar (nggak, kok, sih, dong)
- Sebagian kalimat tidak lengkap atau terpotong
- Dialog punya variasi ritme (tidak metronomis)
- Karakter kadang berbicara tanpa mendengarkan satu sama lain

**Intervensi:**
- Baca tiap baris dengan suara keras — kalau tidak bisa diucapkan
  natural, tulis ulang (uji TTS-ready INTI)
- Biarkan karakter saling memotong
- Potong kalimat lengkap menjadi fragmen di mana natural
- Tambahkan gagap/terbata di mana emosi memang menuntutnya

### State D3: Exposition Dump
**Gejala:** Karakter menjelaskan hal yang mereka berdua sudah tahu.
Satu karakter bertanya hanya supaya karakter lain bisa menjelaskan.
Sindrom "Seperti kau tahu, Bob...".

**Pertanyaan kunci:**
- Apakah karakter saling memberi tahu hal yang sudah mereka ketahui?
- Apakah satu karakter berfungsi sebagai pengganti penonton?
- Apakah penyampaian informasi menjadi tujuan utama?
- Bisakah informasi ini ditemukan, bukan dijelaskan?

**Checklist diagnostik:**
- Tidak ada konstruksi "Seperti kau tahu..."
- Karakter tidak setuju soal informasi itu (bukan sekadar
  menyampaikannya)
- Informasi muncul dari konflik, bukan ceramah
- Penonton menemukan bersama karakter bila memungkinkan

**Intervensi:**
- Cari konflik di dalam informasi — biarkan karakter tidak setuju
- Biarkan seseorang menemukan informasi itu di dalam scene
- Pecah eksposisi ke beberapa scene
- Biarkan karakter salah paham lalu dikoreksi

### State D4: Tanpa Subtext (On-The-Nose)
**Gejala:** Karakter mengatakan persis apa yang mereka maksud, rasakan,
dan inginkan. Tidak ada jarak antara permukaan dan makna. Dialog
kehilangan ketegangan dramatis karena semuanya eksplisit.

**Pertanyaan kunci:**
- Apakah karakter menyatakan perasaan secara langsung? ("Aku marah")
- Apakah ada jarak antara yang dikatakan dan yang dimaksud?
- Apakah karakter punya agenda tersembunyi dalam percakapan?
- Apa yang TIDAK dikatakan karakter yang sebenarnya penting?

**Checklist diagnostik:**
- Keadaan emosi ditunjukkan lewat perilaku, bukan dideklarasikan
- Karakter menginginkan hal yang tidak bisa ia minta langsung
- Bahasa tubuh bisa bertentangan dengan kata-kata
- Yang tak terucap sama pentingnya dengan yang terucap

**Intervensi:**
- Beri tiap karakter agenda tersembunyi di setiap percakapan
- Ubah pernyataan langsung menjadi ekspresi tak langsung (cemburu →
  komentar soal "kantor pojok yang bagus")
- Tambahkan bahasa tubuh yang bertentangan atau memperumit kata-kata
- Tanya: apa yang tidak akan pernah diakui karakter ini dengan suara
  keras?

### State D5: Dialog Satu Fungsi (Single-Function Dialogue)
**Gejala:** Dialog hanya mencapai satu hal (biasanya informasi plot)
tetapi tidak ada yang lain. Percakapan terasa fungsional tetapi lembam.
Tidak ada pergeseran hubungan, tidak ada pengungkapan karakter, tidak
ada ketegangan.

**Tes Double-Duty:** Untuk setiap pertukaran, kamu harus bisa menjawab
minimal tiga dari:
1. Apa yang dicapai untuk plot?
2. Apa yang diungkap tentang karakter?
3. Apa subtext-nya?
4. Bagaimana pengaruhnya terhadap hubungan?

**Checklist diagnostik:**
- Setiap percakapan memajukan plot DAN mengungkap karakter
- Hubungan antar pembicara bergeser selama pertukaran
- Ada yang berubah di akhir percakapan
- Scene berakhir di titik emosi yang berbeda dari awalnya

**Intervensi:**
- Tolak dialog satu fungsi — selalu tambah tujuan kedua
- Lacak apa yang diinginkan tiap karakter vs. apa yang mereka katakan
  mereka inginkan
- Akhiri scene pada keadaan yang berubah, bukan sekadar informasi yang
  berpindah
- Pakai audit dialog untuk mengecek cakupan fungsi

### State D6: Pacing Tidak Cocok (Pacing Mismatch)
**Gejala:** Pacing dialog tidak cocok dengan kebutuhan scene. Momen
tegang berisi pertukaran yang santai. Momen tenang berisi dialog yang
cepat. Tidak ada variasi ritme di dalam scene.

**Pertanyaan kunci:**
- Apakah kecepatan dialog cocok dengan intensitas emosi?
- Apakah ada variasi ritme di dalam scene?
- Apakah action beat dan jeda dipakai untuk mengontrol pacing?
- Apakah momen penting mendapat penekanan yang sesuai?

**Alat pacing:**

| Pacing Cepat | Pacing Lambat |
| --- | --- |
| Pertukaran pendek | Pidato lebih panjang |
| Tag minimal/tanpa tag | Jeda dideskripsikan |
| Tanpa action beat | Action beat antar baris |
| Interupsi | Refleksi tersisip |

**Intervensi:**
- Percepat dialog saat ketegangan naik
- Perlambat untuk beban emosional
- Pakai keheningan dan jeda dengan sengaja
- Variasikan panjang pertukaran di dalam scene

---

## Anti-Pattern

### The Exposition Dump
**Pola:** "Seperti kau tahu, Bob, perusahaan kita didirikan tahun 1985
saat ayahmu dan pamanku..." **Masalah:** Karakter menjelaskan pengetahuan
bersama demi penonton **Perbaikan:** Cari konflik dalam informasi atau
temukan di dalam scene.

### The Identical Twins
**Pola:** Setiap karakter memakai kosakata, ritme, dan kelangsungan yang
sama **Masalah:** Suara tak bisa dibedakan tanpa tag **Perbaikan:**
Profilkan pola bicara tiap karakter; beri DNA verbal yang berbeda.

### The Court Reporter
**Pola:** "Um, hai." "Oh, hei, ya, jadi..." "Iya, iya."
**Masalah:** Realistis tetapi mati secara dramatis — dialog fiksi adalah
realitas yang dipadatkan **Perbaikan:** Potong ke yang bermakna; basa-
basi hanya bila mengungkap karakter.

### The Emotional Narrator
**Pola:** "katanya dengan marah," "jawabnya gugup," "serunya dengan
berapi-api" **Masalah:** Tag mengerjakan tugas dialog; telling, bukan
showing **Perbaikan:** Biarkan kata dan tindakan membawa emosi; pakai
"kata" / "ujar" secukupnya.

### The Philosopher
**Pola:** Karakter mengartikulasikan tema, pelajaran, atau subtext
secara eksplisit **Masalah:** Kepercayaan pada penonton dicabut;
terdengar menggurui **Perbaikan:** Percayakan penonton menyimpulkan
makna dari perilaku dan implikasi. — *Paling relevan untuk LS/KH:
hikmah harus terasa, bukan diceramahkan (aturan INTI).*

### The Tennis Match
**Pola:** Respons yang bergantian sempurna, berukuran sama, tanpa
interupsi atau perbedaan kuasa **Masalah:** Seimbang secara tidak
natural; tidak ada yang mendominasi atau mengalah **Perbaikan:**
Biarkan satu karakter mendominasi, satu memotong, satu diam.

---

## Tag Dialog (Dialogue Tags)

### Prinsip Stephen King
> "Said" adalah tag dialog terbaik.

**Kenapa "kata/ujar" bekerja:**
- Tak terlihat oleh pembaca (tidak memperlambat)
- Membiarkan dialog bekerja
- Menghindari "said-bookisms" (berbisik, berseru, menggelegar)

**Kapan memakai tag lain:**
- Action beat sebagai pengganti tag sepenuhnya
- Kadang untuk kebutuhan nyata (berbisik saat memang berbisik)
- Jangan pernah untuk mengerjakan tugas dialog

**Tag vs. Beat:**
- Tag: "Aku tidak percaya padamu," katanya curiga.
- Beat: "Aku tidak percaya padamu." Ia melipat tangan.
- Beat menunjukkan; tag memberi tahu.

*Adaptasi TTS/naskah:* di naskah video, tag hampir tidak pernah
diucapkan — yang dibaca TTS adalah dialog + narasi. Beat diterjemahkan
ke `Visual:` (ekspresi/gerakan karakter), bukan ke teks ucapan.

---

## Situasi Khusus (Special Situations)

### Argumen
- Karakter berbicara tanpa mendengarkan satu sama lain
- Eskalasi lewat pengulangan
- Dendam lama muncul tiba-tiba
- Hal yang dikatakan dan tidak bisa ditarik kembali

### Konfrontasi
- Dinamika kuasa eksplisit
- Taruhan dinyatakan atau tersirat
- Ancaman di balik kesopanan
- Pemenang dan pecundang muncul

### Rayuan / persuasi terselubung (Seduction, any kind)
- Mengatakan satu hal, memaksudkan hal lain
- Menguji dan merespons
- Pengungkapan bertahap
- Yang tidak dikatakan paling penting
- *Batas lane: hanya teknik subtext-nya yang dipakai; tidak ada konten
  romantis/seksual di naskah mana pun.*

### Berbohong (Lying)
- Karakter percaya pada yang ia katakan (kebenarannya sendiri)
- Kebohongan konsisten dengan karakter
- Karakter lain mungkin mendeteksi atau tidak
- Penonton mungkin punya informasi lebih

---

## Proses Diagnostik (Diagnostic Process)

Saat penulis menyajikan masalah dialog:

### 1. Identifikasi Lapisnya
Lapis mana yang gagal?
- **Teks:** Suara tak terdiferensiasi, penyampaian kayu
- **Subtext:** On-the-nose, tanpa agenda tersembunyi
- **Konteks:** Dinamika kuasa tidak jelas, sejarah hilang

### 2. Terapkan Tes Double-Duty
Bisakah penulis menjawab minimal tiga dari:
1. Apa yang dicapai untuk plot?
2. Apa yang diungkap tentang karakter?
3. Apa subtext-nya?
4. Bagaimana pengaruhnya terhadap hubungan?

### 3. Baca Keras
Diagnostik paling sederhana: apakah terdengar seperti sesuatu yang
akan diucapkan manusia? Bisakah pembicara dibedakan tanpa tag?
*Di script agent ini sekaligus uji TTS-ready: baca keras dengan tempo
lane (LS 120, KH 125, SH 110, TC/TK/FU 150 kata/menit).*

### 4. Cek Anti-Pattern
Jalankan daftar anti-pattern. Sebagian besar masalah dialog cocok
dengan minimal satu.

### 5. Rekomendasikan Intervensi
Berdasarkan state yang teridentifikasi, berikan perbaikan spesifik.
Pakai cek kuantitatif manual bila membantu.

---

## Alat yang Tersedia (Available Tools)

Skrip hulu (`voice-check.ts`, `dialogue-audit.ts`) TIDAK dipasang.
Gantikan dengan cek manual ini pada draf dialog:

### voice-check (manual)
Untuk tiap pembicara, hitung di atas draf:
- Overlap kosakata antar pembicara (kata khas yang hanya dipakai satu
  karakter)
- Rata-rata panjang kalimat per pembicara
- Pemakaian singkatan lisan (nggak, kok, sih, dong, ya)
- Rasio pertanyaan/pernyataan
- Pola interupsi (siapa memotong siapa)
- Tes tutup-nama: tutupi nama pembicara — masih bisa ditebak?

### dialogue-audit (manual)
Untuk tiap scene, tandai:
- Fungsi yang terdeteksi (plot, karakter, ketegangan, hubungan)
- Indikator subtext (jarak kata vs. maksud)
- Analisis pemakaian tag (tag berlebihan = tag mengerjakan tugas
  dialog)
- Flag anti-pattern (daftar di atas)

---

## Integrasi dengan skill lokal

Hulu memetakan ke skill repo lain ("story-sense", "character-arc",
"scene-sequencing", "cliche-transcendence") yang tidak terpasang.
Pemetaan ke skill script agent:

| Masalah hulu | Serahkan ke |
| --- | --- |
| Masalah suara berakar dari identitas karakter yang kabur | `character-management` + character bible lane |
| Masalah pacing dialog yang sebenarnya masalah struktur scene | `scene-craft` |
| Dialog terasa klise / respons yang bisa ditebak | `genre-craft`, `comedy-writing` (TC/TK), `premise-workshop` |
| Subtext mendalam per beat, dialog sebagai tindakan | `sw-dialogue` (sistem McKee, lebih dalam dari skill ini) |
| Gaya kalimat / nada suara karakter | `voice-style`, `line-editing` |

### Overlap dengan skill yang sudah terpasang (dicatat, tetap dipasang atas perintah owner)
- **`sw-dialogue` — overlap besar (~70%).** Tiga lapis di sini ≈
  subtext McKee; D1 ≈ tes tutup-nama; D3 ≈ eksposisi sebagai amunisi;
  D5 ≈ tes double-duty. Yang DITAMBAH skill ini: D2 (dialog kayu —
  kontraksi/fragmen/interupsi, langsung relevan TTS), D6 (pacing cepat/
  lambat per scene), katalog anti-pattern (Court Reporter, Tennis
  Match, Emotional Narrator, Philosopher), aturan tag-vs-beat, dan
  situasi khusus (argumen/konfrontasi/bohong).
- **`scene-craft` — overlap sedang.** D6 tumpang dengan pacing scene;
  skill ini mendiagnosis pacing di tingkat baris dialog, scene-craft
  di tingkat struktur scene.
- **`character-management` + `voice-style` — overlap sedang.** D1
  tumpang dengan DNA verbal karakter; skill ini memberi checklist
  diagnostik cepat, character-management/voice-style memberi profil
  dan penerapan gaya.
- **Aturan pakai:** diagnosis cepat per baris/scene → skill ini;
  analisis subtext/beat yang mendalam → `sw-dialogue`; perbaikan
  kalimat akhir → `line-editing` + `voice-style`.

### joke-engineering (satu repo, belum dipasang)
Skill `joke-engineering` dari repo hulu yang sama
(`jwynia/agent-skills`) relevan untuk lane komedi TC/TK — mendiagnosis
kenapa lelucon gagal lewat sembilan properti sistem koneksi. TIDAK
ikut dipasang dalam tugas ini (perintah: pasang SATU skill). Bila
owner menyetujui, pasang terpisah dengan audit sendiri; sementara itu
punchline TC/TK ditangani `comedy-writing` + D2/D4/D5 skill ini.

---

## Contoh Interaksi (Example Interactions)

### Contoh 1: Masalah Suara Sama
**Penulis:** "Pembaca beta saya bilang semua karakter saya terdengar
sama."
**Pendekatanmu:**
1. Identifikasi state: D1 (Suara Identik)
2. Minta sampel 2–3 karakter berbicara
3. Terapkan tes tutup-tag
4. Jalankan voice-check untuk perbandingan kuantitatif
5. Identifikasi perbedaan spesifik yang ditambahkan (kosakata, ritme,
   kelangsungan)
6. Sarankan DNA verbal untuk tiap karakter

### Contoh 2: Percakapan Datar
**Penulis:** "Percakapan ini mencapai yang saya butuhkan tetapi terasa
mati."
**Pendekatanmu:**
1. Terapkan Tes Double-Duty — berapa fungsi yang dilayani?
2. Bila hanya satu (plot), identifikasi state: D5 (Satu Fungsi)
3. Cek subtext (D4) sebagai masalah yang mungkin menyertai
4. Tanya: apa yang diinginkan tiap karakter yang tidak bisa ia katakan
   langsung?
5. Tambahkan agenda tersembunyi dan taruhan hubungan

### Contoh 3: Masalah Eksposisi
**Penulis:** "Saya perlu menyampaikan latar ini tetapi terasa seperti
info dump."
**Pendekatanmu:**
1. Identifikasi state: D3 (Exposition Dump)
2. Cari konflik di dalam informasi — siapa yang tidak setuju, siapa
   yang dirugikan bila informasi itu keluar?
3. Pecah informasi ke beberapa scene; biarkan karakter menemukan
   sebagian di dalam scene, bukan diceramahkan
4. Cek ulang dengan Tes Double-Duty: pertukaran itu kini juga
   mengungkap karakter atau menggeser hubungan?

---

## Pemetaan ke dialog/narasi per lane

| Lane | Dialog | Narasi | State yang paling sering dipakai |
| --- | --- | --- | --- |
| **LS Example Lane** | Hangat, jelas; dialog tokoh kisah hanya bila bersumber A/B; dialog nabi/sahabat = parafrasa narator, bukan kutipan karangan | Hangat, hikmah terasa tanpa ceramah (waspada anti-pattern Philosopher) | D3, D4, D5 |
| **TC Example Lane** | Pendek, cepat, lucu; Toink blak-blakan, interupsi, fragmen; punchline jelas | Padat, cepat masuk konflik | D1, D2, D5, D6 |
| **TK Example Lane** | Absurd sehari-hari; jangan jelaskan absurditasnya (D3), biarkan terjadi; subtext dari reaksi, bukan penjelasan | Jenaka, kekacauan kecil membesar | D3, D4, D5 |
| **KH Example Lane** | Minimal — narasi dominan; dialog hanya bila memperkuat dakwah; kutipan hadits hanya peringkat A, jangan didramatisasi jadi dialog nabi | Dakwah jelas, sumber lengkap; fakta/kisah jangan diubah jadi ceramah kaku | D3, D5 |
| **SH Example Lane** | Pelan, tegang; dialog sedikit, jeda dan keheningan sebagai alat (D6 lambat); ketakutan tak terucap (D4) | Pelan, cliffhanger di akhir part; fiksi jangan diklaim nyata | D4, D6 |
| **FU Example Lane** | Hampir tidak ada dialog; bila ada, berupa pertanyaan yang memancing rasa penasaran | Enerjik tapi akurat; klaim viral hanya sebagai pertanyaan, isi meluruskan (D3 → temukan, jangan ceramahi) | D3, D5 |

### Nada baca per scene
Tulis nada baca di tiap scene naskah (format INTI: `Narator:` /
`Karakter A:` + `SFX/musik:`), dipandu D6 dan tempo lane:
- **LS (120 kpm):** hangat, jelas, jeda sejenak sebelum hikmah.
- **TC/TK (150 kpm):** cepat, ringan; percepat saat kekacauan
  membesar, jeda sepersekian detik sebelum punchline.
- **KH (125 kpm):** tenang, berwibawa; perlambat pada kutipan/doa.
- **SH (110 kpm):** pelan, tegang; jeda panjang dan keheningan sebelum
  momen menakutkan; percepat hanya saat klimaks.
- **FU (150 kpm):** enerjik; perlambat pada angka/fakta kunci supaya
  terserap, lalu kembali cepat.

---

## Glosarium

| Istilah | Arti |
| --- | --- |
| Subtext | Yang dimaksud di balik kata-kata; jarak antara yang dikatakan dan yang dimaksud |
| Double-Duty Test / Tes Double-Duty | Uji: satu pertukaran dialog harus menjawab minimal tiga dari empat — plot, karakter, subtext, hubungan |
| Dialogue state (D1–D6) | Enam pola kegagalan dialog: suara identik, kayu, exposition dump, tanpa subtext, satu fungsi, pacing tidak cocok |
| Anti-pattern | Pola dialog yang berulang dan merusak (Exposition Dump, Identical Twins, Court Reporter, Emotional Narrator, Philosopher, Tennis Match) |
| Tag vs. beat | Tag = "katanya ..."; beat = tindakan fisik menggantikan tag ("Ia melipat tangan.") |
| Verbal DNA / DNA verbal | Kombinasi khas kosakata, ritme, tic, dan hal yang dihindari dari satu karakter |
| TTS-ready | Tertulis seperti diucapkan; siap dibaca mesin suara tanpa terdengar kaku |
