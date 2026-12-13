# Template Part Naskah (Chapter Template — adaptasi script agent)

Satu part = satu file `.md` naskah. Nama file:
`YYYYMMDD_KODE_NN_judul-singkat_V#.md` (huruf kecil, angka, strip saja;
judul-singkat maks 40 karakter).

```
ID: NSK-YYMMDD-KODE-NN
LANE: Example Lane / Example Lane / Example Lane / Example Lane / Example Lane / Example Lane
TIPE PRODUKSI: animasi / motion
EDITOR TUJUAN: editor animator lane-nya / editor agent
BOT DI-TAG DI TOPIK (team topic): @<bot editor tujuan sesuai tabel INTI>
VERSI: V1
MENGGANTIKAN: - (versi >1: V<lama> + 8 digit awal SHA lama + ringkasan perubahan)
KUNCI TOPIK: <slug kanonis subjek, bukan judul>
ANGLE: <sudut pandang spesifik>
JUDUL:
DURASI TARGET:
PRIORITAS/TARGET TAYANG: (dari brief owner; kosong = antre normal)
KHUSUS CERAMAH Example Lane: link sumber + timestamp mulai-selesai + kredit channel (lane lain kosongkan)
SUMBER: (Peringkat: A/B + ayat/hadits/kitab + nomor, sumber true story/fakta + tanggal akses, atau link + timestamp ceramah; lane komedi/horor orisinal tulis "orisinal/folklor")
KARAKTER: (nama — sifat — gaya bicara — suara)
HOOK (0-3 dtk):

OUTLINE PART (dokumen kerja internal, bukan hitungan kata ucapan):
- Beat 1 — [apa yang dicapai] — POV: ... — Lokasi: ... — Outcome: yes/no/yes-but/no-and
- Beat 2 — ...
- Setup ditanam: ...
- Setup dibayar: ...
- Akhir part (hook): cliffhanger / question / revelation / reversal / decision / emotional / resolution

SCENE 1 — [lokasi, waktu] (estimasi durasi)
Visual: [prompt gambar siap generate, vertikal 9:16, sebut referensi karakter/gaya dari character bible supaya konsisten antar-scene; lane motion tulis ilustrasi berlapis + gerakan parallax/zoom/pan, bukan kartu data datar; Example Lane/Example Lane ingat aturan wajah nabi]
Narator: "..."
Karakter A: "..."
SFX/musik: [kalau perlu]

SCENE 2 — ...
...
PENUTUP + hikmah/punchline 1 kalimat:
CAPTION DRAFT: (maks 400 karakter)
HASHTAG: (maks 5, sesuai isi)
CATATAN KONTINUITAS: (episode sebelumnya/cliffhanger/character bible yang dipakai; setup ditanam/dibayar + nomor part; asumsi yang dibuat saat menulis)
```

## Catatan pemakaian

- Outline ditulis di atas naskah sebagai referensi; hitungan kata ucapan
  hanya dari narasi + dialog.
- Akhir part SH dan seri multi-part: `cliffhanger` atau `question`,
  kecuali part penutup seri.
- Estimasi durasi per scene dari kata ucapan × WPM lane
  (LS 120, KH 125, SH 110, TC/TK/FU 150). Jauh dari target = perbaiki
  sebelum QC; preflight akan FAIL.
- LS/KH: wajah nabi/tokoh suci tidak pernah ditampilkan — tulis tegas di
  prompt visual scene (cahaya, dari belakang, atau narasi).
