<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: folklore-generator
description: 'This skill should be used when the user asks to "generate folklore", "create a belief", "invent a ritual", "generate a folk explanation", or develop cultural/mythological meaning for an observable object or phenomenon — including Indonesian short-video scripts (naskah) for Example Lane that need an ORIGINAL fictional folklore element (belief, ritual, folk explanation, expansion path). It invents NEW folklore; it is NOT a database of real Indonesian folklore and must never be presented as such.'
---

# Folklore Generator

Generate culturally-plausible folklore elements (beliefs, rituals, folk
explanations) from any observable object or phenomenon.

Sumber hulu: `sandervw/claude-fiction-kit`, skill `folklore-generator`
(https://skills.sh/sandervw/claude-fiction-kit/folklore-generator).
Teks SKILL.md hulu diaudit penuh 2026-12-11 dari cache skills.sh
(repo GitHub hulu tidak bisa di-clone: `SKILLS_GIT_AUTH_FAILED`, dan
API GitHub mengembalikan 404 untuk repo tersebut — lihat catatan di bawah).
Isi workflow di bawah mengikuti teks hulu tersebut.

## PERINGATAN KERAS — FIKSI, BUKAN FOLKLOR ASLI (WAJIB, MENGIKAT)

**Skill ini MENGARANG folklor baru. Hasilnya hanya untuk fiksi orisinal
yang DINYATAKAN fiksi — jangan pernah diklaim sebagai folklor asli,
cerita rakyat asli, kisah nyata, kepercayaan masyarakat yang benar-benar
ada, atau warisan budaya suatu daerah.**

- **Bukan database folklor Indonesia.** Skill ini tidak berisi dan tidak
  mengambil folklor Indonesia yang nyata. Semua kepercayaan, ritual, dan
  penjelasan yang dihasilkannya adalah karangan baru.
- **Jangan pakai untuk LS/KH.** Dilarang untuk Example Lane dan Example Lane:
  kisah Islami/sirah di dua lane itu wajib sumber peringkat A/B
  (Qur'an, hadits sahih/hasan, sirah muktabar) — karangan folklor tidak
  boleh masuk, tidak boleh disamarkan sebagai riwayat, dan tidak boleh
  dicampur dengan ayat/hadits. Jangan mengarang ayat/hadits.
- **Hanya SH fiksi orisinal yang dinyatakan fiksi.** Pemakaian yang
  dibolehkan hanya Example Lane, untuk cerita horor karangan orisinal,
  dan naskahnya harus menyatakan fiksi (sesuai INTI: fiksi jangan diklaim
  kisah nyata; jangan pakai kasus nyata yang ada korbannya).
- **Jangan meniru folklor yang sudah ada.** Langkah 3 skill ini memang
  menuntut kebaruan: pilih asosiasi yang paling TIDAK mirip folklor/
  kepercayaan budaya yang sudah ada. Menempel nama tokoh, tempat, ritual,
  atau kepercayaan nyata lalu mengubah sedikit tetap dilarang — itu
  menyesatkan penonton dan melanggar INTI.
- **Label di naskah:** bila memakai skill ini, field `SUMBER` naskah
  wajib tulis `orisinal/fiksi — folklor karangan, bukan folklor asli`,
  dan narasi/caption tidak boleh memakai kata "konon", "menurut
  kepercayaan masyarakat", "kisah nyata", atau sejenisnya untuk hasil
  karangan ini.
- **Aturan INTI menang mutlak** bila bertentangan dengan skill ini:
  tanpa wajah nabi/tokoh suci; sumber A/B, C tidak dipakai; TTS-ready;
  hook 3 detik; caption maks 400 karakter; hashtag maks 5; durasi SH
  110 kata/menit; anti-dobel kunci-topik (90 hari, cek ledger);
  WIP cap editor.

## Catatan instalasi (jujur soal asal file)

- SKILL.md hulu berhasil diaudit penuh (7 langkah, tanpa instruksi
  tersembunyi, tanpa exfiltrasi, tanpa kredensial, tanpa skrip/perintah
  shell, tanpa bentrok dengan INTI selain yang sudah dibatasi di
  peringatan di atas).
- File referensi hulu (`references/taxonomy-criteria.md`,
  `references/belief-creation.md`, `references/expansion-paths.md`) dan
  template (`assets/folklore-output.md`) **tidak bisa diambil**: repo
  GitHub hulu tidak bisa di-clone dan API GitHub mengembalikan 404.
  File-file di `references/` dan `assets/` di sini adalah
  **REKONSTRUKSI LOKAL script agent** — disusun dari deskripsi langkah
  di SKILL.md hulu (tujuh mekanisme, tiga kriteria, 5–8 tahap ekspansi)
  dan diberi label rekonstruksi di tiap file. Bukan teks hulu verbatim.
  Bila repo hulu bisa diakses lagi di kemudian hari, bandingkan dan
  ganti rekonstruksi ini dengan teks hulu yang sebenarnya (atas perintah
  owner).

## Workflow

*Each step's reference file must only be read AFTER the previous step's
output has been completed and presented. Do NOT batch-read reference
files. Reading a step's reference file counts as beginning that step.*

### Step 1: Load Taxonomy and Criteria

Read `references/taxonomy-criteria.md` to understand:

- The seven mechanisms by which folklore originates
- The three criteria an association must meet to become viable folklore

### Step 2: Generate Raw Associations

Given the input object/phenomenon, brainstorm 8-12 associations using
the mechanisms from Step 1. Each association must meet all three
viability criteria. Present these in a table with columns:
Property/Aspect | Mechanism Used | Association.

### Step 3: Select Candidate

From the associations, select the one that sounds **least like an
existing cultural or folklore association**. Prefer novelty over
familiarity. State the selection and briefly justify why it has
unexplored memetic potential.

### Step 4: Load Belief Creation Reference

Read `references/belief-creation.md` to understand how to transform an
association into structured folklore outputs.

### Step 5: Generate Core Outputs

Using the selected association, generate:

1. **Belief** - The core assertion people hold about the object/phenomenon
2. **Ritual** - A practice that emerges from or reinforces the belief
3. **Folk Explanation** - The "just-so story" that explains why the belief is true

### Step 6: Load Expansion Reference

Read `references/expansion-paths.md` to understand how folklore evolves
over time.

### Step 7: Write Final Output

Generate an **Expansion Path** showing how the belief might evolve
through 5-8 stages (drift, inversion, iconography, meaning loss, etc.).

Write all four outputs (Belief, Ritual, Folk Explanation, Expansion
Path) to the template at `assets/folklore-output.md`. Save the
completed file with a descriptive name based on the input object.

## Adaptasi script agent

- **Bahasa:** contoh hulu berbahasa Inggris; saat menulis naskah,
  terapkan dalam Bahasa Indonesia.
- **Pemetaan istilah:** `object/phenomenon` → objek/fenomena pemicu
  cerita SH (mis. sumur tua, cermin retak, suara gamelan tengah malam);
  `belief/ritual/folk explanation` → kepercayaan, ritual, dan
  penjelasan rakyat **fiktif** di dalam dunia cerita; `expansion path`
  → evolusi kepercayaan itu antar-part/antar-episode, dicatat di
  `CATATAN KONTINUITAS` naskah dan bible lane SH.
- **Pakai bersama:** `genre-craft` (pack horor SH), `premise-workshop`,
  `series-continuity` — folklor karangan ini adalah bahan premis,
  bukan pengganti struktur horor.
- **Batas:** satu naskah SH = satu folklor karangan saja, supaya
  penonton tidak bingung; jangan menumpuk banyak kepercayaan karangan
  dalam satu part. Cek ledger: kunci-topik tidak boleh dobel 90 hari.
