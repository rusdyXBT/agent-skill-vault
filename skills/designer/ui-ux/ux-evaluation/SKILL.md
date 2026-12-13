<!-- Copied into Agent Skill Vault. Source: bundle Analyst (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: ux-evaluation
description: Mengevaluasi UX/UI sebuah web atau app memakai heuristik usability, evaluasi berbasis tugas, uji pengguna 5 orang, dan pemeriksaan aksesibilitas dasar, lalu menghasilkan temuan berprioritas. Gunakan setiap kali owner meminta review desain, evaluasi UX, kenapa pengguna bingung atau tidak menyelesaikan alur, uji kegunaan, riset pengguna, wawancara pengguna, onboarding, atau cek sebelum merilis desain, meski tidak memakai kata "heuristik".
---

# UX Evaluation

Desain yang bagus dilihat belum tentu bisa dipakai. Skill ini memeriksa **apakah orang sungguhan
bisa menyelesaikan tugasnya**. Evaluasi ahli menemukan masalah, hanya pengguna nyata yang membuktikan.

## Input minimal
Produk/URL/screenshot, 3–5 tugas utama pengguna, audiens, platform.

## Langkah

### 1. Tentukan tugas
Tulis tugas dari sudut pengguna ("Memesan produk X", "Mengubah kata sandi"), bukan fitur.
Tiap tugas punya kondisi sukses yang jelas.

### 2. Telusuri tiap tugas (cognitive walkthrough)
Di setiap langkah tanyakan: (a) apakah pengguna tahu apa yang harus dilakukan, (b) apakah melihat
kontrol yang tepat, (c) apakah paham kontrolnya cocok, (d) apakah umpan balik menjelaskan hasilnya.
Catat tiap "tidak".

### 3. Periksa 10 heuristik usability
1. Status sistem terlihat · 2. Bahasa sesuai dunia pengguna · 3. Kontrol dan kebebasan (bisa batal/kembali)
4. Konsistensi dan standar · 5. Pencegahan galat · 6. Mengenali lebih baik daripada mengingat
7. Fleksibilitas dan efisiensi · 8. Desain minimalis, tidak berisik · 9. Membantu pulih dari galat
10. Bantuan dan dokumentasi.

### 4. Periksa aksesibilitas dasar (target WCAG 2.2 AA)
Kontras teks ≥ 4,5:1 (teks besar ≥ 3:1) · semua fungsi bisa lewat keyboard dan fokus terlihat ·
label form dan teks alternatif gambar · target sentuh cukup besar · tidak mengandalkan warna saja ·
respek pengaturan "kurangi gerak". Untuk audit mendalam pakai skill accessibility bila terpasang.

### 5. Beri tingkat keparahan
0 bukan masalah · 1 kosmetik · 2 kecil · 3 besar (menghambat tugas) · 4 katastrofik (tidak bisa selesai / berisiko).
Prioritas = keparahan × seberapa sering/banyak pengguna terkena.

### 6. Rencana uji pengguna (5 orang cukup untuk menemukan sebagian besar masalah besar)
- Rekrut 5 orang yang mirip audiens (bukan teman yang ingin menyenangkan).
- Beri tugas tanpa menjelaskan cara; minta berpikir keras; diam dan amati.
- Ukur: berhasil/gagal per tugas, waktu, jumlah salah klik, kutipan kebingungan, kepuasan singkat (mis. SUS).
- Setelah itu perbaiki yang keparahan 3–4 lalu uji ulang dengan orang berbeda.

### 7. Wawancara pengguna (bila masih menggali kebutuhan)
Tanyakan perilaku **nyata di masa lalu** ("terakhir kali kamu melakukan X, ceritakan"), bukan pendapat atau janji
masa depan ("apakah kamu akan memakai…"). Jangan mempresentasikan idemu dulu.

## Format output

```
# Evaluasi UX — [produk] — [tanggal]
Metode: walkthrough + heuristik (+ uji N orang bila ada). Batas: evaluasi ahli ≠ bukti pengguna.
## Ringkasan: 3 temuan terpenting
## Temuan (tabel): ID · Tugas/layar · Masalah · Heuristik/WCAG · Keparahan 0–4 · Bukti · Perbaikan yang disarankan
## Yang sudah baik
## Rencana uji pengguna (jika belum dilakukan)
## Keputusan untuk owner
```

## Kesalahan yang harus dihindari
- Menyebut sesuatu "membingungkan" tanpa langkah dan bukti.
- Mencampur selera dengan masalah usability.
- Menganggap evaluasi ahli sebagai pengganti uji pengguna.
- Daftar temuan tanpa prioritas.
