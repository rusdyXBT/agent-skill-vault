<!-- Copied into Agent Skill Vault. Source: bundle Dossier (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: bb-program-parser
effort: medium
description: "Parse halaman program bounty secara umum (Immunefi, self-hosted, HackerOne, Bugcrowd, Intigriti) untuk mengekstrak angka kunci: max reward realistis, cara bayar, fee, scope, tanggal launch, tanggal audit terakhir, KYC. Dipakai sebelum [ANALISA]/F0, saat angka program harus diambil dari halaman resmi. Aturan keras: angka tidak ditemukan = HOLD, bukan karangan; sumber + tanggal cek dicatat per angka."
---

# bb-program-parser — Parse Halaman Program Bounty

Skill karya tim (Tim Bug Bounty Discord, v4.5.4). Dipakai Muse saat screening/F0 dan
Dossier saat cross-check — setiap kali angka program harus diambil dari halaman resmi.

## Kapan dipakai

- Screening harian: tiap kandidat yang lolos saringan awal harus di-parse dari halaman
  resmi programnya sebelum skor §3.1 dihitung.
- Link owner: sebelum [ANALISA] ditulis.
- Cross-check Dossier: saat memverifikasi angka kunci [ANALISA] (lihat
  a cross-check step).
- JANGAN dipakai untuk: membaca agregator (Bounty Operator, bugbounty.fyi, Sorona,
  Bounty Caller) sebagai sumber angka — agregator hanya penunjuk, bukan sumber.

## 7 field yang diekstrak (wajib semua)

| # | Field | Yang dicari | Bila tidak ditemukan |
|---|---|---|---|
| 1 | Max reward realistis | Critical tertinggi yang REALISTIS (bukan headline): tabel reward × % cap program, cadangan payout / TVL | HOLD — jangan pakai headline |
| 2 | Cara bayar | Mata uang (USDC/USDT/ETH/token proyek), on-chain vs bank, dompet yang diterima | HOLD — jangan asumsikan USDC |
| 3 | Fee + KYC | Fee platform, KYC wajib/tidak, syarat identitas, batas payout | HOLD — jangan asumsikan tanpa fee/KYC |
| 4 | Scope | Aset in-scope (repo/kontrak/URL + commit/blok), out-of-scope eksplisit | HOLD — jangan berburu tanpa scope tertulis |
| 5 | Tanggal launch program | Kapan program dibuka / kontes dimulai–berakhir | Catat "tidak tercatat" + alasan; bukan HOLD bila program jelas aktif |
| 6 | Tanggal audit terakhir | Audit terakhir + siapa auditor + tautan laporan | HOLD bila tidak ada audit dan tidak ada delta yang bisa dipetakan (lihat langkah 0b) |
| 7 | Aturan program | Duplikat, disclosure, laporan yang ditolak, severity yang tidak dibayar | Catat ringkas; bila aturan melarang permukaan yang mau diburu = SKIP permukaan itu |

## Field map per platform

- **Immunefi** (program/kontes): tabel Rewards (per severity) → field 1; bagian
  Scope (repo + commit + nSLOC) → field 4; "Program details"/"Rewards" (pool,
  split formula, KYC) → field 2–3; halaman scope (tanggal kontes, audit lama) →
  field 5–6; "Rules"/"Out of scope" → field 7.
- **HackerOne**: halaman policy program: tabel bounty → field 1; "Scope" → field 4;
  "Program details" (cara bayar, KYC) → field 2–3; "Recent reports"/disclosed →
  field 6 (dedup) + bukti bayar (lihat payout verification).
- **Bugcrowd**: program brief: "Rewards" → field 1; "Targets"/"Scope" → field 4;
  "Program details" → field 2–3; "Out of scope" → field 7.
- **Intigriti**: halaman program: tabel bounty → field 1; "Scope" → field 4;
  "Payout"/"KYC" → field 2–3.
- **Self-hosted** (situs resmi proyek / SECURITY.md / docs): cari tabel reward,
  bagian scope, dan aturan di halaman program atau `SECURITY.md` repo; bila tidak
  ada halaman program khusus, pakai pengumuman resmi proyek (blog/X resmi) +
  catat sumbernya — JANGAN pakai agregator sebagai pengganti.

## Prosedur

1. Buka halaman RESMI program (bukan agregator). Bila halaman tidak bisa dibuka
   (maintenance/404), catat + HOLD — jangan parse dari cache agregator.
2. Ekstrak ke-7 field di atas, SATU PER SATU. Per field catat: nilai + SUMBER
   (URL persis) + TANGGAL CEK. Tanpa sumber + tanggal cek, angka itu tidak ada.
3. Hitung max REALISTIS (field 1): batas bawah range, pool dibagi perkiraan jumlah
   temuan valid, tanpa angka tetap = HOLD. Terapkan lantai owner $1.000 (Critical
   realistis < $1.000 = SKIP, kecuali veto owner).
4. Bila satu field tidak ditemukan setelah dicari di halaman resmi + dokumen
   tertautnya: tulis "TIDAK DITEMUKAN — HOLD" + apa yang sudah dicari. JANGAN
   mengarang, JANGAN menebak dari agregator, JANGAN memakai angka dari ingatan.
5. Tulis hasil parse ke [ANALISA] (bagian angka kunci) + F-NOTES §0 (sumber per angka).
   Dossier memverifikasi ulang tiap angka dari sumber yang sama
   (a cross-check step langkah 2).

## Larangan

- Jangan mengarang angka yang tidak ditemukan — HOLD lebih baik daripada angka palsu.
- Jangan memakai angka agregator sebagai sumber (Bounty Caller/Bounty Operator/
  bugbounty.fyi/Sorona hanya penunjuk program, bukan bukti angka).
- Jangan mengasumsikan cara bayar, fee, atau KYC — ketiganya harus tertulis di
  halaman resmi atau dinyatakan TIDAK DITEMUKAN.
- Jangan parse dari ingatan/sesi lama — halaman program berubah; cek ulang live
  setiap kali (kecuali verifikasi ulang antrean, lihat the sweep aggregator).
