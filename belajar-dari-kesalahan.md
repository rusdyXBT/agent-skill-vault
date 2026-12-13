# Belajar dari Kesalahan

Bundle dua skill belajar dari kegagalan untuk agen Muse: EvoSkill mengubah kegagalan jadi skill baru/terperbaiki, Muse Active Learning mengatur cara mencari metode baru saat macet dan kapan metode naik jadi skill mandiri.

Loop gabungan: BUILD → TEST → LEARN → EVALUATE → IMPROVE.

---

## 1. EvoSkill

Sumber: https://github.com/sentient-agi/EvoSkill — lisensi Apache-2.0.
Framework aslinya tidak dipasang/dijalankan (butuh model provider/API key + benchmark); yang dipakai metodenya.

### Cara install

Kirim file ini ke Muse lu, bilang: "Pasang skill evoskill dari file ini."
Muse yang membuat folder skill-nya sendiri dan mengisi `SKILL.md` di bawah ini.
Sesudah itu minta bukti: nama skill terbaca di daftar skill.

Isi `evoskill/SKILL.md`:

```markdown
---
name: evoskill
description: Ubah trajectory kegagalan agen jadi skill baru/terperbaiki lewat mutasi + evaluasi held-out. Pakai sesudah task gagal berulang atau hasil tidak cocok, sebelum menyimpulkan tidak bisa.
---
# EvoSkill (adaptasi tim)
## Loop
1. Kumpulkan trajectory gagal nyata (task, langkah, titik gagal, bukti), buang secret/data pribadi.
2. Diagnosis kelas gagalnya, bukan gejala: pengetahuan hilang, urutan salah, tool salah, verifikasi lemah.
3. Usulkan beberapa mutasi skill/prompt sekaligus (bukan satu revisi nebak), tiap mutasi satu hipotesis jelas.
4. Evaluasi di kasus held-out yang tidak dipakai menyusun mutasi; bandingkan lawan versi lama, bukan lawan nol.
5. Simpan hanya mutasi yang menang di held-out; yang kalah dibuang, catat alasannya.
## Gerbang
- Perubahan skill permanen tetap lewat persetujuan owner.
- Jangan belajar dari satu kegagalan jadi aturan umum; butuh pola berulang atau bukti kuat.
- Skill hasil mutasi tidak boleh melemahkan aturan scope/keamanan/submit yang berlaku.
```

### Cara pakai

Pemicu: task gagal berulang, hasil tidak cocok, atau mau menyimpulkan tidak bisa.

1. Kumpulkan trajectory gagal nyata, buang secret/data pribadi.
2. Diagnosis kelas gagalnya.
3. Usulkan beberapa mutasi skill sekaligus, tiap mutasi satu hipotesis.
4. Evaluasi di kasus held-out lawan versi lama.
5. Simpan hanya mutasi yang menang; yang kalah dibuang + catat alasan.

Contoh nyata tim: 195 notes parkir/belum dicek diolah jadi skill `bb-belajar-gagal`, evaluasi held-out 3/3 konsisten.

---

## 2. Muse Active Learning

Sumber: https://github.com/shuo4476-ship-it/muse-active-learning — lisensi MIT.

### Cara install

1. Kirim link repo di atas ke Muse lu, bilang: "Pasang skill muse-active-learning dari repo ini." Muse yang menyalin folder `skills/muse-active-learning/` utuh ke direktori skill-nya sendiri.
2. Tambahkan isi `templates/AGENTS-snippet.md` ke `AGENTS.md` global sebagai aturan routing wajib.
3. Opsional: salin `templates/方法.md` ke `memory/方法.md` sebagai awal bank metode.

Atau kirim link repo ke Muse dan minta Muse memasangnya sendiri.

Struktur:

```text
muse-active-learning/
├── SKILL.md
└── templates/
    ├── AGENTS-snippet.md
    └── 方法.md
```

### Cara pakai

Pemicu: task macet, hasil tidak cocok, mau menurunkan standar, mau bilang tidak bisa, mau minta owner bayar atau minta info tambahan.

1. Nilai masalahnya. Bukan teknis, jawab langsung. Login/otorisasi/pembayaran urusan owner, jelaskan yang dibutuhkan.
2. Cek memory dulu, baru cari keluar. Pakai metode yang sudah dikonfirmasi owner dan masih berlaku. Belum ada, cari dari sumber paling relevan (dokumen resmi, GitHub, issues), buang secret/token/data pribadi dari query. Cek sumber, kecocokan, lisensi, izin, biaya.
3. Cara baru dipakai sesudah owner setuju. Jelaskan alasan + batasnya. Gagal/ditolak, tawarkan alternatif yang layak. Owner puas, baru catat metodenya.
4. Catat metode yang terbukti ke `memory/方法.md`, hitung pemakaian dan perbaikan.
5. Naik jadi skill mandiri hanya bila dipakai minimal 5 kali, diperbaiki minimal 2 kali, dan owner setuju.

---

## Gabungan Belajar dari Kesalahan

- Macet di task: Muse Active Learning dulu (cek memory, cari metode, owner setuju, coba, catat).
- Gagal berulang: EvoSkill (trajectory gagal jadi mutasi skill, evaluasi held-out, simpan yang menang).
- Metode terbukti dipakai 5 kali + diperbaiki 2 kali + owner setuju: naik jadi skill mandiri.
- Bukan cuma jadi note: loop jalan tiap putusan, kegagalan jadi pelajaran, skill diperbaiki, diuji lagi.

---

## 3. Skill bikin pinter + kerja bener/disiplin (ditambah 13 Des 2026)

Dipilih owner: "yg buat pinter aja, jangan yg buat bug" + kelompok
"kerja bener / disiplin". Duplikat dibuang (`muse-active-learning` dan
`memory-curator` tidak diulang). Total 11 skill, semuanya ada link publiknya.

### Tutor cara install (berlaku semua skill di bawah)

Cara paling gampang, tanpa terminal:

1. Buka chat Muse lu.
2. Kirim link skill-nya + bilang persis: **"Pasang skill ini, baca SKILL.md-nya
   dulu sebelum install, terus kasih bukti skill-nya kebaca."**
3. Muse akan clone repo, memeriksa isi skill, memasangnya ke direktori
   skill-nya sendiri, dan melaporkan bukti terpasang.
4. Kalau Muse bilang ada flag risiko eksekusi kode eksternal: berhenti,
   baca laporannya, lanjut hanya kalau lu setuju.

Cara terminal (kalau agent lu mendukung skills CLI, butuh Node.js):

```bash
npx skills add <owner/repo> --skill <nama-skill>
```

Contoh: `npx skills add obra/superpowers --skill verification-before-completion`

### Daftar, link, cara pakai

1. **verification-before-completion** — bukti dulu baru klaim.
   Link: https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md
   Install: `npx skills add obra/superpowers --skill verification-before-completion`
   Pakai: sebelum bilang beres/selesai. Tentukan cek yang membuktikan klaim,
   jalankan penuh, baca outputnya, baru klaim.
2. **verify-fix** — perbaikan terbukti jalan.
   Link: https://github.com/openai/plugins/blob/HEAD/plugins/codex-security/skills/verify-fix/SKILL.md
   Install: `npx skills add openai/plugins --skill verify-fix`
   Pakai: sesudah memperbaiki masalah. Ulangi langkah yang tadi gagal,
   tunjukkan sekarang lolos, cek tidak ada yang lain ikut rusak.
3. **debugging_and_error_recovery** — cari akar masalah.
   Link: https://github.com/addyosmani/agent-skills
   Install: kirim link repo ke Muse, minta pasang skill debugging-nya.
   Pakai: ada yang error/macet. Baca error utuh, isolasi penyebab satu-satu,
   buktikan akar masalahnya, baru perbaiki. Dilarang tambal gejala.
4. **memory-curator** — memori gak bentrok.
   Link: https://github.com/Rick-newbit/memory-curator/blob/main/SKILL.md
   Install: `npx skills add Rick-newbit/memory-curator --skill memory-curator`
   Catatan: isi skill berbahasa Mandarin, Muse yang menerjemahkan saat memakai.
   Pakai: menyimpan/membersihkan memori dan aturan. Satu aturan satu tempat,
   bentrok pakai yang terbaru, usang dihapus/ditandai, fakta jangan hilang.
5. **find-skills** — cari ilmu yang cocok.
   Link: https://skills.sh/ (directory) — repo https://github.com/vercel-labs/skills
   Install: `npx skills add vercel-labs/skills --skill find-skills`
   Pakai: butuh kemampuan baru. Cari GitHub dulu, lalu skills.sh; baca
   `SKILL.md` kandidat dan periksa sebelum install.
6. **agent-reach** — jangkauan riset luas.
   Link: https://github.com/Panniantong/Agent-Reach
   Install: kirim link repo ke Muse, minta pasang + tes satu sumber.
   Pakai: riset YouTube/GitHub/Reddit dll. Hasil tetap diverifikasi ke sumber asli.
7. **code_review_and_quality** — review kayak senior.
   Link: https://github.com/addyosmani/agent-skills
   Install: kirim link repo ke Muse, minta pasang skill code-review-nya.
   Pakai: sesudah menulis/mengubah kode. Periksa kebenaran, keterbacaan,
   keamanan, kinerja sebelum dianggap selesai.
8. **test_driven_development** — tes dulu baru kode.
   Link: https://github.com/addyosmani/agent-skills
   Install: kirim link repo ke Muse, minta pasang skill TDD-nya.
   Pakai: fitur/perbaikan yang bisa dites. Tes gagal dulu, buat lolos, rapikan.
9. **spec-to-code-compliance** — hasil cocok spek.
   Link: https://github.com/trailofbits/skills
   Install: `npx skills add trailofbits/skills --skill spec-to-code-compliance`
   Pakai: ada spek tertulis. Cocokkan hasil satu-satu lawan spek; yang belum
   cocok disebut belum.
10. **security-and-hardening** — aman secara bawaan.
    Link: https://github.com/addyosmani/agent-skills
    Install: kirim link repo ke Muse, minta pasang skill security-nya.
    Pakai: menyentuh input/akun/file/jaringan. Validasi input, hak akses
    paling kecil, rahasia tidak pernah di chat/log/file biasa.
11. **engagement-handoff** — serah terima bersih.
    Link: https://github.com/Rifteo/skills/blob/HEAD/engagement-handoff/SKILL.md
    Install: `npx skills add Rifteo/skills --skill engagement-handoff`
    Pakai: menyerahkan kerja ke agent/sesi lain. Tulis yang beres, yang belum,
    bukti, dan langkah berikutnya persis.

### WAJIB DITERAPKAN DAN DIPAKAI

Aturan owner (13 Des 2026): skill di file ini bukan pajangan.

- Tiap pemicu di atas kejadian, skill yang cocok WAJIB dipakai, bukan opsional.
- Macet/gagal: Muse Active Learning dulu, gagal berulang: EvoSkill.
- Sebelum klaim beres: verification-before-completion + verify-fix selalu.
- Skill tidak dipakai karena pemicunya tidak kejadian = wajar. Pemicu kejadian
  tapi skill dilewati = pelanggaran aturan ini.
- Perubahan permanen hasil belajar (skill baru/mutasi) tetap lewat persetujuan
  owner, sesuai gerbang EvoSkill dan Muse Active Learning.
