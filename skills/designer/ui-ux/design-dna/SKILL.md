<!-- Copied into Agent Skill Vault. Source: bundle Analyst (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: design-dna
description: Membedah "DNA desain" sebuah situs, app, atau brand (struktur informasi, layout, tipografi, warna, komponen, motion, tone copy, aksesibilitas) menjadi prinsip dan token yang bisa dipakai ulang untuk produk sendiri. Gunakan setiap kali owner menyebut DNA desain, membedah/menganalisa desain situs atau app lain, mencari gaya visual, membuat design system atau token, menyamakan tampilan produk, audit konsistensi desain, atau membandingkan beberapa referensi desain, meski tidak memakai kata "DNA".
---

# Design DNA

Tujuan: mengubah "kelihatannya bagus" menjadi **aturan yang bisa dibuktikan dan dipakai ulang**.
DNA = sekumpulan keputusan desain yang konsisten dan menjelaskan kenapa sebuah produk terasa seperti dirinya.

## Batas etika (baca dulu)

Pelajari **prinsip dan pola**, jangan menyalin **aset** (logo, ilustrasi, foto, teks, kode
pihak lain). Output harus berupa DNA **produk owner sendiri** yang terinspirasi, bukan klon.
Setiap token turunan harus berbeda secara sengaja dari referensi (lihat Langkah 4).

## Mode

- **A. Bedah referensi** — dari 1–5 URL/screenshot, ekstrak DNA mereka.
- **B. Audit produk sendiri** — ekstrak DNA yang sebenarnya ada, cari inkonsistensi.
- **C. Bandingkan** — beberapa referensi, cari pola bersama vs pembeda.
- **D. Rakit DNA baru** — dari brief (audiens, 3 kata sifat) + hasil A/C.

## Langkah

### 1. Kumpulkan bukti
Minta URL atau screenshot (desktop + mobile, halaman beranda, halaman inti, satu halaman dalam).
Jika bisa membuka halaman: baca HTML/CSS (variabel CSS, font, warna dari `:root`) atau
ukur gaya dari browser. Jika tidak bisa: minta screenshot dan **tandai nilai yang diperkirakan**
(bukan terukur). Catat tanggal dan URL tiap bukti.

### 2. Ekstrak sembilan lapis
Isi lembar `references/dna-template.md`. Untuk tiap lapis, tulis **apa**, **bukti**, dan **kenapa (hipotesis)**:

1. **Strategi & posisi** — siapa dilayani, janji utama, apa yang sengaja ditinggalkan.
2. **Struktur informasi & navigasi** — hierarki halaman, label menu, jumlah pilihan, jalur ke aksi utama.
3. **Layout & grid** — lebar kontainer, kolom, ritme jarak, kepadatan, titik patah responsif.
4. **Tipografi** — keluarga huruf, skala ukuran, bobot, tinggi baris, peran tiap gaya.
5. **Warna** — palet, peran (latar, teks, aksen, status), rasio kontras terukur.
6. **Komponen & pola** — tombol, kartu, form, nav, status kosong/galat; bentuk (radius, bayangan, garis).
7. **Motion & interaksi** — durasi, easing, apa yang bergerak dan kenapa, respons hover/tekan/fokus.
8. **Suara & copy** — sapaan, panjang kalimat, kata favorit, kata yang dihindari, gaya CTA.
9. **Aksesibilitas & performa** — kontras, target sentuh, fokus keyboard, bobot halaman.

### 3. Sintesis jadi 5–7 prinsip DNA
Bentuk tiap prinsip: **Pernyataan** (satu kalimat tegas) · **Bukti** (di mana terlihat) ·
**Berlaku saat** · **Boleh dilanggar saat**. Contoh bentuk: "Satu aksi utama per layar. Bukti: beranda hanya
punya satu tombol berwarna aksen. Dilanggar saat: halaman perbandingan harga."
Prinsip tanpa bukti dibuang.

### 4. Terjemahkan ke produk sendiri
- Tulis token (CSS variables atau JSON): warna dengan peran, skala tipografi, skala jarak, radius, bayangan, durasi motion.
- Sebutkan **minimal tiga perbedaan sengaja** dari referensi (warna aksen sendiri, huruf sendiri, bentuk sendiri) supaya bukan klon.
- Pastikan satu sumber kebenaran token. Setelah ini, J7/J8/J9 wajib memakai token yang sama.

### 5. Uji
- Kontras teks ≥ 4,5:1 (teks besar ≥ 3:1), target sentuh memadai, fokus keyboard terlihat.
- Bandingkan hasil dengan brief: apakah 3 kata sifat brand terbaca dari tampilan, bukan hanya dari teks?
- Jalankan audit pedoman UI (web-design-guidelines) bila terpasang.

## Output
`DNA-[nama].md` mengikuti `references/dna-template.md`, ditambah berkas token. Akhiri dengan:
**Fakta terukur · Perkiraan · Rekomendasi · Hal yang perlu diputuskan owner**.

## Kesalahan yang harus dihindari
- Menilai selera ("elegan", "bersih") tanpa bukti terukur.
- Mengambil satu halaman sebagai mewakili seluruh produk.
- Menyalin palet/huruf/copy mentah dari referensi.
- Menumpuk dua pengarah visual dalam satu produk.
- Lupa menyatakan bahwa angka dari screenshot adalah perkiraan.
