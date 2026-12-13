<!-- Copied into Agent Skill Vault. Source: bundle Analyst (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: indonesia-context
description: Konteks pasar dan regulasi Indonesia untuk produk digital, web, app, SEO, dan marketing: WhatsApp sebagai kanal jualan/CS, metode pembayaran lokal (QRIS, transfer/VA, e-wallet), perlindungan data pribadi (UU PDP), pajak dasar penjualan digital, SEO bahasa Indonesia dan lokal, kebiasaan pengguna, musim belanja, serta penyesuaian benchmark keuangan dari AS ke rupiah. Gunakan setiap kali target pasarnya Indonesia, ada kata WhatsApp, rupiah, QRIS, Midtrans, UMKM, UU PDP, pajak, Tokopedia/Shopee, atau SEO untuk pengguna Indonesia.
---

# Indonesia Context

Skill ini adalah **lensa**: dipakai bersama kartu jobdesk lain (J2, J3, J10, J11, J12, J13) untuk
menyesuaikan hasil ke pasar Indonesia. Aturan dan harga berubah. **Semua butir hukum, pajak, tarif,
dan fitur platform di bawah adalah titik awal yang wajib diverifikasi ulang** dari sumber resmi
sebelum dipakai memutuskan. Ini bukan nasihat hukum atau pajak; untuk keputusan yang mengikat, arahkan
owner ke konsultan hukum/pajak.

## 1. Perilaku pengguna (hipotesis kerja, uji dengan data sendiri)
- Mobile-first: rancang dan uji di layar kecil dan koneksi lambat dulu; hemat bobot halaman.
- WhatsApp adalah kanal komunikasi dominan. Banyak keputusan beli diselesaikan lewat chat.
- Kepercayaan jadi penghalang: tampilkan bukti (ulasan nyata, identitas penjual, kebijakan refund, kontak jelas).
- Metode bayar dipilih pengguna, bukan penjual: kartu kredit bukan default.
- Bahasa: tentukan sapaan sesuai audiens (kamu/Anda/kakak) dan konsisten; hindari campuran yang canggung.
- Format lokal: harga "Rp 99.000", titik sebagai pemisah ribuan, tanggal hari-bulan-tahun, nomor telepon +62.

## 2. WhatsApp
- Tautan klik-untuk-chat (`https://wa.me/62…?text=…`) cocok untuk MVP: nol biaya, mudah diuji.
- Aplikasi WhatsApp Business untuk skala kecil; **WhatsApp Business Platform/API** lewat penyedia resmi
  untuk otomasi (ada template pesan, aturan opt-in, dan biaya per percakapan: cek harga terkini).
- Jangan kirim pesan massal ke nomor tanpa persetujuan: risiko akun diblokir dan pelanggaran privasi.
- Setiap otomasi WhatsApp = level 🔴 di AGENTS.md (menyentuh pelanggan nyata).

## 3. Pembayaran
- Opsi umum: QRIS, transfer/virtual account, e-wallet, kartu, gerai. Penyedia agregator lokal
  (mis. Midtrans, Xendit) mengurus banyak metode sekaligus.
- Jualan ke luar negeri: pertimbangkan Merchant of Record (mengurus pajak penjualan global) vs agregator lokal.
- Pilih **satu** jalur. Uji alur beli end-to-end di mode sandbox sebelum live. Simpan kunci di env server saja.
- Biaya per transaksi, waktu pencairan, dan syarat verifikasi bisnis: cek dokumen resmi penyedia.

## 4. Perlindungan data pribadi (UU No. 27 Tahun 2022, UU PDP)
Titik awal praktis, verifikasi ke teks resmi dan aturan turunannya:
- Kumpulkan data seminimal mungkin; jelaskan di kebijakan privasi data apa, untuk apa, berapa lama.
- Dasar pemrosesan yang jelas (umumnya persetujuan eksplisit untuk keperluan non-esensial); jangan
  centang otomatis.
- Hak pengguna: akses, koreksi, hapus, tarik persetujuan. Sediakan cara nyata melakukannya dan benar-benar menghapus.
- Kebocoran data: siapkan rencana pemberitahuan (ketentuan tenggat pemberitahuan tertulis, cek angka terkini)
  dan catat siapa yang dihubungi.
- Data sensitif (kesehatan, biometrik, keuangan pribadi, anak, dll.) punya perlakuan lebih ketat.
- Transfer data ke luar negeri (layanan analytics, email, AI) mensyaratkan pertimbangan khusus.
- Data pengguna **tidak** dikirim ke pihak ketiga (analytics, AI, log) tanpa dasar yang jelas.
- Cek apakah usaha owner wajib menunjuk pejabat pelindungan data.

## 5. Pajak dan legal dasar untuk jualan digital (verifikasi sebelum dipakai)
- Ada skema pajak khusus usaha kecil (PPh final berbasis omzet) dan aturan PPN untuk produk/jasa digital;
  tarif, ambang, dan syarat **berubah**: cek pajak.go.id atau tanyakan konsultan.
- Kebutuhan dokumen minimum situs jualan: syarat & ketentuan, kebijakan privasi, kebijakan refund/pengembalian,
  identitas penjual dan kontak. Produk digital: jelaskan lisensi pakai (pribadi/komersial) dan hak bagikan ulang.
- Aset pihak ketiga (font, foto, ikon, musik): simpan bukti lisensi. Lisensi tak jelas = jangan dipakai.
- Klaim iklan harus bisa dibuktikan. Hindari klaim hasil/kesehatan/penghasilan yang tidak bisa dibuktikan.

## 6. SEO untuk pengguna Indonesia
- Riset keyword dengan variasi: ejaan baku, bahasa sehari-hari, singkatan, dan campuran Indonesia–Inggris.
  Maksud pencarian sering berupa pertanyaan atau "harga/cara/terbaik/murah".
- Pasang Google Search Console dan verifikasi domain sebelum mengoptimalkan; pakai laporan kueri nyata
  sebagai sumber keyword berikutnya.
- Bahasa halaman `id` (atau `id-ID`); jika ada beberapa bahasa, pakai `hreflang` dengan benar.
- Bisnis lokal: Google Business Profile, NAP (nama-alamat-telepon) konsisten, ulasan nyata.
- Pencarian terjadi juga di marketplace dan platform video; untuk produk fisik/digital murah, riset
  kata kunci di sana juga. Pencarian lewat jawaban AI: struktur konten jelas, sumber kuat (J10 ai-seo).
- Kecepatan di jaringan seluler adalah faktor praktis: ukur dengan data lapangan, bukan hanya laboratorium.

## 7. Musim dan tanggal belanja
Rencanakan kampanye di sekitar momen yang relevan: awal bulan/tanggal gajian, tanggal kembar (mis. 11.11, 12.12),
Ramadan dan Lebaran, tahun ajaran baru, akhir tahun. Cek kalender tahun berjalan; jangan hafalkan tanggal.

## 8. Menyesuaikan benchmark dari AS ke Indonesia
Benchmark AS (margin SaaS, LTV/CAC, harga langganan) **tidak** dipakai langsung:
- Konversi harga ke daya beli lokal, bukan sekadar kurs; uji sensitivitas harga.
- Pertimbangkan biaya pembayaran lokal, pajak, dan margin rendah di kategori tertentu.
- Tulis semua penyesuaian sebagai **asumsi berlabel** di model keuangan (J3, J17).

## 9. Penggunaan
Setiap output yang memakai skill ini mengakhiri dengan bagian **"Perlu diverifikasi"**: daftar tarif/aturan/fitur
yang disebut, sumber resmi yang harus dicek, dan tanggal pengecekan.
