# Revision Pass Checklists

Satu bagian per revision pass. Tiap bagian menjelaskan tujuan pass, cek
manual yang dijalankan, apa yang dibaca, apa yang dicari, dan file yang
diperbarui. Pilih pass di langkah 1 Revision Workflow di `SKILL.md` dan
ambil snapshot di langkah 2 sebelum menjalankan apa pun di sini: sebagian
cek menulis file (file naskah versi baru).

Tangga pass bernama dipetakan ke checklist berikut:

| Ladder pass | Checklists |
|-------------|------------|
| `structure` | [Reverse outline](#reverse-outline), [Pacing waveform](#pacing-waveform), [Removability audit](#removability-audit-darling-killing) |
| `character` | [Developmental revision](#developmental-revision), [Voice differentiation](#voice-differentiation) |
| `theme` | [Theme audit](#theme-audit) |
| `continuity` | [Continuity audit](#continuity-audit), [Reveal economy](#reveal-economy), [Fact check](#fact-check) |
| `pacing` | [Pacing waveform](#pacing-waveform) |
| `line` | [Line edit](#line-edit) |
| `copyedit` | [Copyedit](#copyedit) |
| `proof` | [Proof/polish](#proofpolish) |
| `length` (custom) | [Length pass](#length-pass) |

## Adding a pass

Beri pass baru bagiannya sendiri `##` dengan judul yang sama, dalam
urutan ini, dan tambahkan ke tabel di atas. Lewati judul yang tidak
berlaku.

```markdown
## {Pass name}

{Satu atau dua kalimat: apa yang ditemukan pass ini dan mengapa penting.}

- **Jalankan:** {cek manual, dengan apa yang dicari dari hasilnya}
- **Baca:** {file naskah/ledger/bible}
- **Cek:** {apa yang dinilai dengan membaca}
- **Perbarui:** {file yang boleh diubah pass ini}
- **Lihat juga:** {skill atau referensi pemilik versi mendalamnya}
```

Pass kustom di tangga (`fact-check`, `length`) tidak butuh bagiannya
sendiri di sini kecuali membawa prosedur sendiri.

## Continuity audit

Temukan kontradiksi, referensi usang, masalah garis waktu, backlink yang
hilang, atau hitung kata yang meleset dari durasi target lane.

- **Jalankan:** hitung ulang kata ucapan tiap scene + durasi (kata/menit
  lane: LS 120, KH 125, SH 110, TC/TK/FU 150); bandingkan ledger, bible
  lane, dan `CATATAN KONTINUITAS` naskah; cek status karakter
  (`deceased` + `died-in`) terhadap kemunculan di part sesudahnya.
- **Cek:** yang tidak bisa dinilai mesin, memakai Continuity Audit
  Checklist di `SKILL.md`.
- **Perbarui:** naskah (versi baru), bible lane, dan tiap rekaman
  dependen yang tercantum di langkah 6 Revision Workflow.

## Developmental revision

Perbaiki struktur, tujuan scene, motivasi karakter, pacing, taruhan, dan
progresi arc.

- **Jalankan:** untuk tiap karakter utama, tulis apa yang diketahuinya
  saat bertindak (dari part-part sebelumnya); gambar peta relasi dari
  bible lane.
- **Baca:** naskah target, part sebelum/sesudahnya, arc yang dimajukan,
  dan bible lane untuk cast utama.
- **Cek:** tiap scene punya tujuan, motivasi tiap karakter menjelaskan
  tindakannya, taruhan naik, tiap arc bergerak.
- **Perbarui:** naskah (versi baru), bible lane, dan plot point arc yang
  berubah.

## Reverse outline

Tarik apa yang sebenarnya dilakukan tiap part dalam satu baris per part,
tanpa melihat outline atau file arc, lalu bandingkan dengan apa yang
direncanakan di ledger/bible. Susun ulang, gabung, belah, atau potong
bila tidak cocok.

- **Baca:** tiap part naskah, urutan kronologi di bible lane, dan file
  arc yang aktif.
- **Perbarui:** urutan kronologi di bible lane dan plot point arc bila
  part berpindah, bergabung, atau terbelah. Pemindahan dilakukan manual
  (lihat Structural Edits di `SKILL.md`); jangan pernah edit baris
  ledger dengan tangan tanpa memperbarui file naskahnya juga.

## Theme audit

Periksa apakah akhir part menjawab pertanyaan nilai di awal dan apakah
tema didramatisasi lewat konsekuensi, bukan komentar. Pastikan tiap motif
yang dikenalkan di awal terbayar di akhir.

- **Jalankan:** baca premis + tema lane di bible lane dan bandingkan
  dengan naskah.
- **Baca:** premis dan tema di bible lane, part pembuka dan penutup seri.
- **Perbarui:** premis di bible lane bila draf ternyata mengajukan ide
  berbeda, tag tema arc.
- **Lihat juga:** skill `theme-craft` untuk pass mendalam.

## Pacing waveform

Petakan ketegangan per part/scene untuk menemukan zona mati: part yang
tidak menaikkan maupun memvariasikan ketegangan. Dua puncak berurutan
saling mengencerkan; bagian tengah yang datar berarti eskalasi hilang.

- **Jalankan:** buat peta ketegangan manual per scene (skala 1-5) dan
  cari peringatannya:
  - tiga hasil `yes` (tokoh berhasil) berurutan (tanpa tekanan)
  - empat unit scene atau lebih tanpa jeda/sequel (tanpa napas)
  - part yang panjangnya jauh dari median lane
  - tiga part atau lebih berurutan berakhir `resolution` (datar)
  - part yang sudah ditulis tanpa hook
- **Baca:** naskah target, perubahan keadaan tiap scene, titik klimaks
  arc.
- **Perbarui:** urutan part/scene, atau tambah eskalasi di bagian peta
  yang datar.

## Reveal economy

Periksa setiap pengungkapan dibayar oleh set-up yang ditanam dan
pengungkapan diberi jarak, bukan ditumpuk. Twist tanpa tanam dan
tumpukan pengungkapan sama-sama terasa murahan.

- **Jalankan:** buat matriks petunjuk per part (tanam -> bayar) dari
  `CATATAN KONTINUITAS` + bible lane; cari peringatan fair-play (tanam
  terlambat, payoff tanpa tanam, petunjuk yang tak bisa diperhatikan,
  red herring yang tak pernah dibantah).
- **Baca:** janji, petunjuk, dan pertanyaan di `CATATAN KONTINUITAS` +
  bible lane; tabel foreshadowing arc (hint tanpa rekaman);
  `knowledge-state` karakter di bible lane.
- **Perbarui:** status dan field part dari SATU rekaman yang memiliki
  tiap set-up (janji, petunjuk, atau pertanyaan), atau baris
  foreshadowing arc untuk hint tanpa rekaman.

## Removability audit (darling-killing)

Temukan scene yang dihapus pun tidak mengubah apa pun di part berikut:
tanpa perubahan keadaan, tanpa kausalitas, tanpa payoff. Untuk tiap
scene, usulkan perlakuan: sambungkan (beri konsekuensi), lipat ke scene
sebelah, atau potong. Tunjukkan daftar ke owner dan biarkan owner
memutuskan; lipat atau potong hanya scene yang disetujui. Lalu catat
tiap keputusan supaya tidak diperdebatkan lagi.

- **Baca:** perubahan keadaan tiap scene, bible lane,
  `CATATAN KONTINUITAS` naskah.
- **Perbarui:** perubahan keadaan scene, status janji/pertanyaan,
  urutan kronologi di bible lane.

## Length pass

Potong naskah yang kepanjangan atau tambah yang terlalu tipis sampai
target kata ucapan dari durasi lane. Tetapkan anggaran per part dan per
arc SEBELUM menyentuh prosa: memangkas tiap part dengan porsi sama
meratakan naskah, sementara anggaran mengambil kata dari bagian yang
kendur dan mempertahankannya di bagian cerita berbelok. Jalankan sesudah
`structure` dan sebelum `line`, supaya tidak ada kalimat yang dipoles
lalu dipotong. Lacak sebagai pass kustom `length` di catatan revisi.

- **Jalankan:**
  1. Hitung total kata ucapan naskah vs target dari durasi lane
     (kata/menit: LS 120, KH 125, SH 110, TC/TK/FU 150; contoh target:
     LS 2-3 menit = 240-360 kata ucapan, SH 2-3 menit = 220-330 kata,
     FU 60-90 detik = 150-225 kata). Tanpa target, sepakati dulu dengan
     owner.
  2. Hitung kata tiap part/scene; tandai part yang jauh dari median lane
     (terlalu panjang / terlalu pendek).
  3. Tetapkan anggaran. Mulai tiap part dari hitungannya dikali target
     dibagi total, lalu pindahkan kata antar-part: lindungi pembuka,
     titik belok, klimaks, dan part yang membayar janji/petunjuk; ambil
     lebih banyak dari part yang terlalu panjang, deretan sequel, dan
     part yang scenenya tidak memajukan arc. Menambah, beri kata ke
     part yang terlalu pendek, deretan scene tanpa sequel, dan arc yang
     kehilangan plot point. Jaga jumlah anggaran = target naskah, dalam
     bilangan bulat, dan jangan menulis apa pun dulu.
  4. Anggarkan tiap arc: jumlahkan kata part-part yang memajukannya dan
     bandingkan porsinya dengan bobot arc di bible lane. Subplot yang
     memakan seperempat naskah untuk satu payoff akhir adalah potongan
     pertama; arc utama yang terjepit di sedikit part adalah tempat
     penambahan.
  5. Masukkan anggaran part dan potongan yang disiratkannya ke rencana
     revisi (langkah 4 Revision Workflow di `SKILL.md`). Sesudah owner
     menyetujui, tulis tiap anggaran ke catatan revisi part itu.
  6. Sesudah tiap batch edit, hitung ulang kata ucapan + durasi dan cek
     kontinuitas, sampai total dalam toleransi yang disepakati dengan
     owner (mis. 2%).
- **Baca:** naskah target, ledger lane, bible lane, janji/pertanyaan/
  petunjuk di `CATATAN KONTINUITAS`.
- **Cek:** sepakati potongan dengan owner sebelum memotong. Tunjukkan
  anggaran dan sebut tiap subplot, scene, atau part yang diusulkan
  dipotong atau digabung, dan potong hanya yang disetujui. Potong dari
  yang terbesar dulu: subplot dan scene utuh (lihat
  [removability audit](#removability-audit-darling-killing)), lalu
  gabung scene/part yang mengerjakan hal sama, lalu padatkan (ringkas
  transit, sequel berulang, backstory, deskripsi), dan pangkas kalimat
  terakhir dengan skill `line-editing`. Sebelum memotong scene, periksa
  ia tidak menanam/membayar petunjuk atau janji, tidak mengajarkan
  karakter sesuatu yang nanti ditindaklanjuti, dan tidak membawa
  perubahan keadaan; pindahkan yang dibawanya ke scene yang bertahan.
  Tambah dengan menambah scene/sequel yang mengubah sesuatu, bukan
  dengan menggelembungkan scene yang ada.
- **Perbarui:** naskah (versi baru), anggaran kata part, janji,
  pertanyaan, dan petunjuk beserta part-nya, plot point arc, urutan
  kronologi di bible lane. Bila pass selesai, tanyakan apakah anggaran
  part dipertahankan sebagai target atau dihapus.
- **Lihat juga:** skill `plot-structure` untuk bobot arc, `scene-craft`
  untuk scene baru, `line-editing` untuk pangkasan tingkat kalimat.

## Voice differentiation

Periksa tiap penutur terdengar seperti dirinya.

- **Jalankan:** bandingkan dialog tiap karakter dengan gaya bicara +
  profil suara di bible lane. Tandai bila dua karakter terdengar nyaris
  identik, bila karakter memakai kata dari daftar hindarannya, dan bila
  kata khasnya tidak pernah muncul.
- **Perbarui:** dialog di naskah (versi baru), atau gaya bicara/daftar
  kata di bible lane bila draf menemukan suara yang lebih baik.

## Line edit

Perbaiki kejelasan, suara, ritme, dialog, dan kekhususan sensorik tanpa
mengubah fakta plot.

- **Jalankan:** baca keras naskah (uji TTS-ready: kalimat pendek, jeda
  terasa, tanpa kata yang sulit diucapkan TTS); cari kata filter,
  gugus adverbia, said-bookism, gema, ritme seragam, dan frasa berulang
  yang layak dibaca ulang.
- **Baca:** bible lane / brand-profile lane untuk suara yang tercatat.
- **Lihat juga:** skill `line-editing` untuk prosedur line edit penuh.

## Copyedit

Berbeda dengan proof/polish: tegakkan baseline gaya (EYD, tanda hubung,
kapitalisasi, penamaan, angka) dan kontinuitas detail permukaan (warna
rambut, tata letak ruangan, ejaan nama). Pass ini konsistensi mekanis,
bukan kualitas prosa; kualitas prosa milik line edit.

- **Jalankan:** perbaiki setiap ejaan yang dihindari (EYD) dan
  inkonsistensi penamaan yang ditemukan saat membaca.
- **Baca:** bible lane, glosarium/transliterasi Arab
  (`~/workspace/agent-naskah/transliterasi-arab.md` untuk LS/KH),
  file karakter dan lokasi di bible lane.
- **Perbarui:** naskah (versi baru), bible lane bila ada konvensi baru
  yang disepakati, glosarium.
- **Lihat juga:** skill `line-editing` untuk prosedur copyedit penuh
  dan skill `indonesia-eyd-writing-skill` untuk EYD.

## Fact check

Verifikasi detail dunia nyata yang diandalkan naskah.

- **Baca:** catatan riset + sumber A/B yang dipakai naskah.
- **Perbarui:** catatan riset dan statusnya, serta naskah bila
  bertentangan dengan temuan terverifikasi. Ayat/hadits dicek ke API
  yang dicatat di INTI (AlQuran Cloud, Hadis API ID, fawazahmed0);
  derajat tidak jelas = jangan pakai; sumber peringkat C tidak dipakai.
- **Lihat juga:** skill `fact-checker`.

## Proof/polish

Perbaiki masalah kecil kata, tata bahasa, pengulangan, dan format.

- **Jalankan:** baca akhir (proof) salinan final — file versi baru yang
  sudah lulus semua pass — bukan draf kerja; jalankan
  `preflight_naskah.py` sesudahnya.
- **Lihat juga:** skill `line-editing`.
