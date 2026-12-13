<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Menulis Skill Baru

Buat skill baru dengan struktur yang benar, progressive disclosure, dan file pendukung yang dibundel. Gunakan skill ini ketika owner memintamu membuat custom skill baru, misalnya untuk workflow naskah yang berulang dan belum tercakup skill yang sudah terpasang.

**Aturan script agent (INTI menang bila bertentangan):** skill baru hanya dibuat atas perintah owner, bukan inisiatif sendiri. Audit `SKILL.md` calon skill sebelum dipakai, dan pasang hanya skill persis yang owner setujui. Jangan pernah menyimpan fakta pribadi, detail percakapan, atau isi naskah ke dalam skill, itu milik memori dan ledger, bukan skill. Aturan `AGENT-NASKAH-INTI__2.md` menang atas skill ini bila bertentangan.

**Asal-usul:** panduan ini diadaptasi dari `write-a-skill` di `https://github.com/mattpocock/skills` (lisensi MIT). Per 2026-12-11 skill tersebut sudah tidak ada lagi di `main` upstream, terbukti dari `npx skills add` yang menemukan 40 skill tanpa `write-a-skill` dan dari README upstream yang tidak lagi mencantumkannya. Isi di bawah dipertahankan dari versi lama yang sudah diaudit, dan ditulis ulang ke format Muse. Pengganti upstream-nya adalah `writing-for-agents`, yang tidak dipasang di sini karena izin owner hanya untuk `write-a-skill`.

## Kumpulkan kebutuhan dulu

- Tanyakan ke owner tugas atau domain apa yang dicakup skill ini.

- Tanyakan use case spesifik apa saja yang harus ditangani skill ini.

- Tanyakan apakah skill ini butuh script yang bisa dieksekusi atau cukup instruksi saja.

- Tanyakan materi referensi apa saja yang perlu disertakan.

- Cari dulu skill yang sudah terpasang dengan `muse.skill_search` sebelum membuat yang baru.

- Perbaiki skill custom yang sudah ada daripada membuat skill yang hampir sama, dan gabungkan skill yang bersama-sama sudah mencakup tugas itu.

## Draf skill-nya

- Buat `SKILL.md` berisi instruksi ringkas, tanpa frontmatter, karena metadata Muse tinggal di `skill.yaml` di sebelahnya.

- Buat file referensi tambahan bila kontennya sangat panjang, dan script utilitas bila ada operasi deterministik yang dibutuhkan.

- Ikuti template skill Muse di `/opt/muse/skills/custom-connector-setup/templates/skill/`, bukan mengarang format sendiri.

- Simpan skill baru di `~/workspace/custom-skills/<nama-skill>/` dengan `SKILL.md` dan `skill.yaml` di dalamnya.

- Tulis instruksi dalam bahasa Indonesia bila skill itu untuk script agent, dan tulis ke agent dalam bentuk orang kedua.

## Struktur skill

- Satu skill terdiri dari `SKILL.md` sebagai instruksi utama yang wajib ada.

- Tambahkan `REFERENCE.md` untuk dokumentasi detail bila dibutuhkan.

- Tambahkan `EXAMPLES.md` untuk contoh pemakaian bila dibutuhkan.

- Tambahkan folder `scripts/` berisi script pembantu bila dibutuhkan.

## Template SKILL.md

- Judul skill memakai `#` satu kali, lalu bagian-bagian memakai `##`.

- Awali dengan contoh kerja minimal di bagian Quick start.

- Tulis langkah-langkah proses beserta checklist untuk tugas yang kompleks di bagian Workflows.

- Tautkan fitur lanjutan ke file terpisah, misalnya `See [REFERENCE.md](REFERENCE.md)`.

- Tulis tiap instruksi sebagai bullet `-` dengan satu ide per bullet, satu sampai tiga kalimat pendek.

## Syarat deskripsi

- Deskripsi adalah satu-satunya yang dilihat agent saat memutuskan skill mana yang dimuat, jadi deskripsi harus tepat.

- Tulis deskripsi dalam kalimat ketiga, maksimal 1024 karakter.

- Kalimat pertama menjelaskan apa yang dilakukan skill ini.

- Kalimat kedua menjelaskan pemicunya, dengan pola "Gunakan ketika [pemicu spesifik]".

- Contoh baik: "Mengekstrak teks dan tabel dari file PDF, mengisi formulir, dan menggabungkan dokumen. Gunakan ketika bekerja dengan file PDF atau ketika user menyebut PDF, formulir, atau ekstraksi dokumen."

- Contoh buruk: "Membantu mengurus dokumen." Contoh ini tidak memberi agent cara untuk membedakan skill ini dari skill dokumen lainnya.

## Kapan menambah script

- Tambahkan script utilitas ketika operasinya deterministik, seperti validasi atau pemformatan.

- Tambahkan script ketika kode yang sama akan dibuat berulang kali.

- Tambahkan script ketika error butuh penanganan eksplisit.

- Script menghemat token dan lebih andal daripada kode yang dibuat ulang tiap kali.

## Kapan memisah file

- Pisahkan ke file lain ketika `SKILL.md` melebihi 100 baris.

- Pisahkan ketika kontennya mencakup domain yang berbeda-beda.

- Pisahkan ketika fitur lanjutan jarang dibutuhkan, supaya instruksi utama tetap ringkas.

- Jaga referensi hanya satu level dalam, jangan menaut berantai.

## Tinjau bersama owner

- Presentasikan draf skill ke owner sebelum dipasang.

- Tanyakan apakah draf ini sudah mencakup semua use case-nya.

- Tanyakan apakah ada yang kurang atau tidak jelas.

- Tanyakan apakah ada bagian yang perlu lebih detail atau kurang detail.

- Pasang skill baru hanya setelah owner menyetujui drafnya.

## Checklist peninjau

- Periksa deskripsi sudah memuat pemicu ("Gunakan ketika...").

- Periksa `SKILL.md` tetap ringkas, dan pisahkan ke file referensi bila sudah melewati 100 baris.

- Periksa tidak ada informasi yang cepat usang di dalam skill.

- Periksa terminologi yang dipakai konsisten di seluruh file.

- Periksa contoh konkret sudah disertakan.

- Periksa referensi hanya satu level dalam.

- Periksa tidak ada kredensial, token, kunci API, atau fakta pribadi di dalam skill.

## Cara pakai untuk script agent

- Pakai skill ini ketika workflow naskah yang berulang butuh dipadatkan jadi custom skill, misalnya pola riset, pola QC, atau pola penulisan per lane, dan owner sudah memerintahkannya.

- Jangan pakai skill ini untuk menyimpan alur kerja sekali pakai, catatan satu naskah, atau detail satu percakapan, karena itu bukan skill.

- Jangan menyimpan karakter, suara, atau kontinuitas lane ke dalam skill, itu milik character bible dan ledger.

- Jangan mengubah skill lain saat membuat skill baru, dan jangan memasang skill lain dari repo yang sama tanpa perintah owner.
