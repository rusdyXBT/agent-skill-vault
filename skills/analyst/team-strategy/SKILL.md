<!-- Copied into Agent Skill Vault. Source: bundle Analyst (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: team-strategy
description: Menganalisa dan menyusun strategi tim, baik tim manusia maupun tim agent AI: struktur peran, RACI, kapasitas vs beban kerja, bottleneck dan handoff, ritme kerja, hak keputusan, metrik tim, dan rencana perbaikan 30 hari. Gunakan setiap kali owner menyinggung tim, pembagian kerja, siapa mengerjakan apa, tim lambat atau tumpang tindih, hiring, multi-agent, struktur organisasi kecil, OKR, sprint, atau retrospektif, meski tidak memakai kata "strategi tim".
---

# Team Strategy

Prinsip: tim yang bermasalah hampir selalu bermasalah di **sistem** (peran kabur, handoff buruk,
keputusan menggantung), bukan di orangnya. Analisa sistem. Jangan menilai kinerja individu.

## Batas
- Tidak menilai kinerja pribadi, gaji, atau pemutusan kerja. Jika diminta, arahkan ke atasan/HR dan
  tawarkan analisa **proses** saja.
- Data tentang orang adalah data sensitif: pakai seperlunya, jangan disebar.
- Tim agent AI diperlakukan sama seperti tim manusia, plus aturan: **satu pengarah per artefak,
  QA sebagai gerbang, owner memegang veto atas uang/akses/produksi**.

## Input minimal
1. Daftar anggota (nama/peran, manusia atau agent) dan jam/kapasitas.
2. Tujuan tim 1–3 bulan ke depan.
3. 1–3 keluhan nyata dengan contoh kejadian (bukan perasaan umum).
Kurang? Tanya maksimal 3 pertanyaan, sisanya jadikan asumsi berlabel.

## Langkah

1. **Tujuan dan hasil.** Tulis 3 hasil terukur yang harus dicapai tim. Tanpa ini, struktur tak bisa dinilai.
2. **Peta peran (RACI).** Untuk tiap hasil/aktivitas besar: Responsible (mengerjakan), Accountable
   (**tepat satu** yang bertanggung jawab), Consulted, Informed. Tanda bahaya: dua A, nol A, atau satu orang
   memegang terlalu banyak R.
3. **Kapasitas vs beban.** Hitung perkiraan jam tersedia vs jam yang dibutuhkan per orang/agent.
   Tandai yang >100% dan yang menganggur. Beri label perkiraan.
4. **Bottleneck & handoff.** Gambar alur kerja satu hasil dari awal sampai akhir. Tandai: titik tunggu,
   serah-terima tanpa format jelas, pekerjaan ulang, dan keputusan yang menunggu orang yang sama.
5. **Hak keputusan.** Tabel: keputusan apa → siapa memutuskan → siapa harus dikonsultasi → batas waktu.
   Keputusan yang tak punya pemilik = sumber macet.
6. **Ritme kerja.** Usulkan kadens minimum yang berguna: rencana mingguan, cek harian singkat bila perlu,
   review hasil, retrospektif berkala. Tiap pertemuan punya tujuan, durasi, dan keluaran. Hapus yang tak punya keluaran.
7. **Metrik tim (maks 4).** Pilih yang mengukur aliran, bukan kesibukan: waktu dari mulai sampai selesai,
   persentase pekerjaan ulang, jumlah keputusan menggantung, hasil terhadap target. Tulis cara mengukurnya dan titik awal.
8. **Opsi struktur.** Beri 2–3 opsi (mis. spesialis per fungsi vs tim lintas fungsi per produk vs pusat + satelit)
   dengan untung/rugi dan **kapan opsi itu salah**.
9. **Red-team.** Asumsi mana yang jika salah meruntuhkan rekomendasi? Tes termurahnya? Kapan berhenti dan balik?
10. **Rencana 30 hari.** Perubahan terkecil dulu, satu per minggu, dengan penanggung jawab dan cara menilai berhasil.

## Pola khusus: tim agent AI
- Satu agent "pengarah" per jenis artefak; agent lain memberi masukan, bukan mengubah sendiri.
- Format serah-terima baku antar agent (ringkasan, bukti, keputusan tertunda).
- Gerbang wajib: QA dan keamanan sebelum rilis; veto owner untuk uang, akses, data pengguna, production.
- Konteks bersama di satu file (`PROJECT-CONTEXT.md`) agar tak ada riset ganda.
- Batasi jumlah agent aktif: tiap penambahan agent menambah biaya koordinasi.

## Format output

```
# Analisa Tim — [nama] — [tanggal]
## Ringkasan (3 kalimat: kondisi, penyebab utama, rekomendasi)
## Fakta · Asumsi · Rekomendasi (dipisah)
## RACI (tabel)
## Kapasitas vs beban (tabel, berlabel perkiraan)
## Bottleneck (alur + titik macet)
## Hak keputusan (tabel)
## Ritme kerja & metrik
## Opsi struktur (2–3) + kapan salah
## Red-team
## Rencana 30 hari
## Keputusan yang dibutuhkan dari owner
```

## Kesalahan yang harus dihindari
- Menyimpulkan penyebab dari satu cerita.
- Menambah rapat/orang/agent sebagai jawaban default.
- Rekomendasi tanpa metrik keberhasilan.
- Menyebut angka kapasitas seolah pasti.
