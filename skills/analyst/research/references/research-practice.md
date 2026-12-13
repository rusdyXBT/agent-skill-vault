# Research Practice — Praktik Riset (script agent)

Diadaptasi dari danjdewhurst/story-skills `research`
(`references/research-practice.md`, 194 baris, diaudit penuh 2026-12-11).
Bagian `## Adaptasi script agent` di `SKILL.md` mengikat dan menang bila
bertentangan. Tanpa story CLI; tanpa wawancara interaktif/site visit;
istilah proyek buku dipetakan ke ledger + bible lane + ID naskah
(`NSK-YYMMDD-KODE-NN`).

## Apa yang perlu dicek

Cek apa pun yang bisa ditangkap pembaca yang punya pengetahuan langsung:

- Tanggal, urutan, dan durasi peristiwa nyata
- Cara kerja sebuah pekerjaan, senjata, kendaraan, alat, atau prosedur
- Kedokteran: cedera, waktu pemulihan, obat, dan apa yang bisa
  ditahan tubuh
- Hukum dan prosedur kepolisian untuk negara dan era latar
- Geografi, waktu tempuh, cuaca, pasang surut, jam siang untuk tanggal
  itu
- Detail periode: uang, pakaian, makanan, tuturan, teknologi yang
  tersedia
- Bahasa dan nama untuk budaya, wilayah, dan era

Dunia inventif tetap meminjam fisika, biologi, dan perilaku manusia;
cek itu bila plot bergantung padanya (tapi fakta inventif itu sendiri
milik `worldbuilding`, bukan riset).

## Merumuskan pertanyaan

Ubah topik menjadi pertanyaan yang benar-benar dijawab naskah.
"Kedokteran Victoria" tidak bisa diverifikasi; "Apakah dokter bedah
London tahun 1872 memakai semprotan karbol?" bisa. Satu catatan boleh
memuat beberapa pertanyaan terkait; daftarkan tiap-tiapnya di bawah
`## Question` agar temuan bisa menjawabnya satu per satu.

## Search plan

Tulis rencana ke dalam catatan SEBELUM mencari, agar pekerjaan bisa
dilanjutkan atau diserahkan ke owner. Contoh di file ini bersifat
ilustratif: sumber, angka, dan URL menunjukkan format dan BUKAN fakta
terverifikasi.

```
## Search Plan
- Primary: Environment Agency tide tables for 2024; Severn Bore
  Trust timetable (official data)
- Secondary: Smith, *The Severn Estuary* (2020), ch. 4
```

Cari sumber primer dulu, lalu pakai sumber sekunder untuk
menafsirkannya. Catat juga jalan buntu ("tidak ada jadwal 1950-an
online; perlu permintaan arsip") agar tidak diulang.

## Menilai sumber

Utamakan, berurutan: sumber primer (rekaman, kesaksian langsung, data
resmi), sumber sekunder ahli (karya akademik, referensi profesional),
lalu referensi umum. Catat tanggal tiap sumber; praktik berubah. Bila
dua sumber tidak sepakat, catat keduanya dan tandai catatan `disputed`
sampai owner memutuskan mana yang diikuti naskah.

Sumber primer adalah bukti dari masa atau hal itu sendiri: rekaman,
diari, foto, undang-undang, manual, tempat, orang yang ada di sana.
Sumber sekunder menafsirkan sumber primer. Perlakukan ensiklopedia,
forum, dan ringkasan AI sebagai petunjuk menuju sumber nyata, jangan
pernah sebagai sumbernya.

**Padukan dengan peringkat INTI A/B/C:** temuan dipetakan ke Peringkat
A/B; peringkat C (tidak bersumber / tangkapan layar / video tanpa
rujukan / sumber saling mengutip) = tidak dipakai. FU (Example Lane) tetap
butuh 2 sumber independen + tanggal akses. Qur'an/hadits tetap riset
manual A/B: API hanya alat ambil teks, bukan bukti derajat; hadits
wajib sahih/hasan + perawi/kitab/nomor yang bisa dicek.

## Mencatat temuan

Tulis temuan sebagai pernyataan faktual singkat, masing-masing dengan
sitasinya: penulis atau institusi, judul, tanggal, dan halaman, seksi,
atau URL. Angka di bawah ini adalah placeholder ilustratif; verifikasi
nilai sebenarnya ke sumber sebelum dipakai.

```
## Findings
- The Severn bore is largest near the spring equinox, two to three days
  after a new or full moon. (Smith, *The Severn Estuary*, 2020, p. 112)
- It travels upstream at about 16 km/h. (Environment Agency tide notes,
  https://example.gov.uk/severn-bore, accessed 2026-03-02)
- > "The bore is at its best when the tide exceeds 9.5 metres at
  > Sharpness." (Severn Bore Trust timetable 2024, p. 2)
```

Kutip wording persis bila naskah bergantung padanya: istilah teknis,
regulasi, frasa periode. Jaga kutipan tetap pendek dan selalu beri
halaman atau URL. Tambahkan tiap sumber ke daftar `sources` (field
`SUMBER` naskah) juga.

## Confidence

Tetapkan `confidence` dari bukti, dan revisi saat temuan berubah:

| Confidence | Bukti |
| --- | --- |
| `high` | Sumber primer, atau dua sumber independen yang sepakat |
| `medium` | Satu sumber sekunder yang bereputasi, belum dicek silang |
| `low` | Diingat, disimpulkan, atau dari satu sumber lemah/tanpa tanggal |

Confidence terpisah dari `status`. Catatan bisa `verified` pada
confidence `medium` bila satu sumber bagusnya sudah cukup untuk cara
naskah memakai fakta itu. Tapi confidence `low` + klaim utama = jangan
pakai sebelum diverifikasi silang. Status `disputed` atau `open` pada
klaim utama = naskah TIDAK BOLEH LULUS-QC.

## Level akurasi

| `accuracy` | Arti | Sumber dibutuhkan |
| --- | --- | --- |
| `must-be-accurate` | Fakta nyata yang bisa dicek pembaca | Ya; verifikasi sebelum final |
| `blended` | Fakta nyata dicampur invensi yang disengaja | Ya untuk bagian nyatanya; catat invensi di `## Story Use` |
| `invented` | Fakta karangan demi konsistensi | Tidak; tidak pernah memicu peringatan riset terbuka |

## Risiko dan reviewer

Tetapkan `risk` bila kesalahan bisa menyebabkan bahaya nyata atau
tanggung jawab hukum:

- `legal` — hukum, pengadilan, kontrak, kewenangan polisi yang
  disajikan sebagai cara kerja
- `medical` — gejala, dosis, pengobatan, kemampuan bertahan hidup
- `weapons` — cara kerja atau pembuatan senjata
- `safety` — apa pun yang mungkin ditiru pembaca (mendaki, menyelam,
  kimia, api)
- `cultural` — penggambaran budaya, agama, komunitas, atau identitas
- `defamation` — orang atau organisasi nyata yang bisa diidentifikasi
- `technical` — rekayasa, keamanan, penerbangan, atau sistem spesialis
  lain

Catatan berisiko butuh reviewer manusia yang qualified sebelum naskah
yang memakainya final. Catat mereka di `reviewed-by`, daftar nama atau
peran (diisi manual di catatan riset). Bila ragu siapa reviewernya:
tanya owner sekali, sekalian semua yang kurang.

Riset mengumpulkan fakta dan menandai kekhawatiran; riset tidak pernah
menggantikan nasihat profesional, dan agent tidak pernah memberi
nasihat hukum, medis, senjata, atau keselamatan. Hilangkan detail
operasional yang bisa dipakai pembaca untuk mencelakai; adegan jarang
membutuhkannya. Pertanyaan defamasi dan sensitivitas dirutekan ke
owner.

## Penyimpangan yang disengaja

Fiksi boleh membengkokkan fakta. Catat tiap perubahan yang disengaja
di bawah `## Story Use` beserta alasannya ("bore digeser seminggu lebih
awal agar jatuh pada festival"). Ini mencegah fact-check berikutnya
"memperbaiki" sebuah pilihan.
