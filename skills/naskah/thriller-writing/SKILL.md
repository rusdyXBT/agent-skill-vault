<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: thriller-writing
description: Use this skill when developing mystery, social suspense, psychological thriller, locked-room, or serialized ensemble crime fiction for Indonesian short-video scripts (naskah). It helps turn a premise into a disciplined outline, fair-play clue plan, suspect ecology, relationship-power map, information release ladder, subtext-driven dialogue scene, reveal sequence, and revision audit. Invoke it when the story depends on controlled audience knowledge, layered motives, chapter hooks, or relationship-dense character conflict — especially for Example Lane (horor/thriller Indonesia). Keywords: thriller, misteri, teka-teki, petunjuk, clue, red herring, pengalihan, plot twist, ruang terkunci, locked-room, narator tak andal, unreliable narrator, ketegangan, suspense, cliffhanger, horor, Example Lane.
---

# Thriller Writing — Penulisan Thriller/Misteri (script agent)

Sistem penulisan thriller/misteri dari premis sampai draf akhir, diadaptasi dari
`pajama-studio/thriller` (lisensi MIT, SKILL.md hulu berbahasa Mandarin,
1.306 baris, 31.035 byte). Hulu memadukan Robert McKee (*Story*), Syd Field
(*Screenplay*), Blake Snyder (*Save the Cat!*), Raymond Chandler, dan
Alfred Hitchcock (teori suspense). **Versi ini adalah terjemahan/adaptasi
Bahasa Indonesia — bukan salinan mentah hulu.** Istilah Mandarin diterjemahkan,
skala novel diubah ke skala naskah video pendek, dan semua yang bertentangan
dengan INTI v2 dibuang/diganti (lihat "Adaptasi script agent").

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu maupun isi
skill ini bila bertentangan. **AGENT-NASKAH-INTI__2.md menang atas skill ini.**

- **Lane utama: Example Lane (SH) saja.** Skill ini untuk cerita horor/thriller
  Indonesia: karangan orisinal atau folklor, ketegangan dibangun pelan,
  cliffhanger di akhir part. Fiksi jangan diklaim kisah nyata; jangan pakai
  kasus nyata yang ada korbannya.
- **Lane lain hanya memakai teknik penyajian, bukan trik misteri penuh.**
  Example Lane/Example Lane/Example Lane: teknik hook, tangga informasi, dan
  cliffhanger boleh dipakai untuk penyajian — tetapi JANGAN mengarang fakta,
  kutipan, hadits, atau ayat demi ketegangan. Example Lane: satu video satu fakta
  bersumber; misteri di FU hanya berupa pertanyaan pembuka yang diluruskan
  isinya. Example Lane/Example Lane: boleh memakai ketegangan ringan/komedi situasi,
  bukan misteri pembunuhan.
- **Prioritas kalah dari tiga skill Inggris.** Bila `cw-hitchcock`,
  `plot-twist-principles`, dan `mystery-payoff-and-fairness-judge` sudah
  terpasang, pakai ketiganya dulu untuk cek suspense, twist, dan fair-play;
  skill ini jadi pelengkap sistem alur (tangga informasi, matriks pengetahuan,
  audit petunjuk). Status saat verifikasi akhir 11 Des 2026:
  `plot-twist-principles` **sudah terpasang** (mendarat dari instalasi paralel
  B/C/D yang masih berjalan); `cw-hitchcock` dan
  `mystery-payoff-and-fairness-judge` **belum terpasang**. Sampai ketiganya
  ada, skill ini + `genre-craft` (pack horor) adalah rujukan
  thriller/misteri yang berlaku.
- **Skala novel → naskah pendek.** Hulu dirancang untuk novel 30 ribu–250 ribu
  kata dan bab 800–3.000 kata. Itu TIDAK berlaku di sini. Satuannya adalah
  **scene/part naskah** dengan kata ucapan dan durasi target per lane:
  | Lane | WPM | Durasi target | Kata ucapan per part |
  |---|---|---|---|
  | SH Example Lane | 110 | 2–3 menit/part | 220–330 |
  | KH Example Lane | 125 | 90 detik–2 menit | 190–250 |
  | LS Example Lane | 120 | 2–3 menit/part | 240–360 |
  | FU Example Lane | 150 | 60–90 detik | 150–225 |
  | TC Example Lane / TK Example Lane | 150 | 2–3 menit/part | 300–450 |
  "Bab" di hulu dibaca sebagai **scene/part**; "3–5 bab" dibaca sebagai
  **3–5 scene/part**; "1–2 petunjuk per bab" dibaca sebagai
  **1 petunjuk kunci per scene, maks 2–3 per part SH**.
- **Perintah `/start`, `/theme`, dst. adalah langkah kerja, bukan perintah
  slash literal.** Tidak ada CLI/daftar perintah yang dijalankan; kerjakan
  langkahnya secara manual di draf naskah.
- **Tidak ada file status terpisah.** `.thriller-state.json` hulu TIDAK dibuat.
  Status, petunjuk, dan janji dicatat di tempat kanonis INTI:
  `~/workspace/agent-naskah/ledger.md` (kunci-topik, angle, status) dan
  `~/workspace/agent-naskah/bible-<lane>.md` (karakter, kontinuitas,
  cliffhanger terakhir). Log langkah hulu diganti catatan singkat di field
  `CATATAN KONTINUITAS` naskah.
- **`/export` tidak dipakai.** Output akhir bukan novel gabungan, melainkan
  **satu file naskah `.md` format INTI v2** (`NSK-YYMMDD-KODE-NN`,
  `LANE:`, `KUNCI TOPIK:`, `ANGLE:`, `SUMBER:`, scene-scene dengan estimasi
  durasi, `PENUTUP`, `CAPTION DRAFT`, `HASHTAG`, `CATATAN KONTINUITAS`),
  wajib lulus `preflight_naskah.py` sebelum kirim ke topik (team topic).
- **Rujukan silang ke file yang tidak terpasang diabaikan.** Dari 20 referensi
  hulu, yang terpasang di sini hanya 6 (lihat "Referensi"). Rujukan ke
  `meta/references/evaluation-framework.md`, `references/series-design.md`,
  `references/ensemble-dynamics.md`, dan sejenisnya diabaikan; fungsinya
  diganti `series-continuity`, `character-management`, dan `revision-continuity`
  yang sudah terpasang.
- **Batasan etika INTI tetap berlaku.** Jangan memakai stereotip ras/etnis
  sebagai dasar trik (Knox #5 versi modern: dilarang). Jangan menambah
  kekerasan grafis/gore tanpa fungsi cerita — saran Chandler "kalau cerita
  macet, masukkan orang bersenjata" dibaca sebagai "masukkan komplikasi
  baru", bukan kekerasan. Jangan mengarang dialog nabi/sahabat; jangan
  memelintir kisah/hadits demi clickbait. Wajah nabi/tokoh suci tidak pernah
  ditampilkan.

## Posisi Sistem

Skill ini khusus **misteri/thriller**. Cakupannya:

- Misteri klasik/fair-play (teka-teki yang adil)
- Misteri sosial (motif jadi penggerak)
- Misteri psikologis (narator tak andal)
- Thriller ketegangan tinggi (tekanan waktu)
- Ruang terkunci (ruang tertutup)
- Trik narasi (meta-narasi)
- Misteri kriminal/prosedural (penyidikan)
- Misteri terbalik/Howcatchem (pelaku sudah diketahui, cara terbongkarnya
  yang jadi teka-teki)
- Misteri ringan/sehari-hari (cozy)

Paling cocok untuk **lingkaran tertutup / relasi padat / hook berseri**:
keluarga, sekolah, rumah sakit, kantor polisi, rombongan, komunitas kampung —
tempat kasus bukan satu-satunya mesin cerita; pertukaran sumber daya, utang
rahasia, dan hasrat mengendalikan orang lain juga jadi kerangka alur.

## Alur Kerja (12 Langkah)

```
Rute A (misteri klasik/ruang terkunci/trik narasi — trik dulu):
  mulai → tema → premis → trik → karakter → struktur
    → [cek kejenuhan kendala] → scene 1..N → revisi → ungkap → naskah INTI

Rute B (misteri sosial/psikologis — karakter dulu):
  mulai → tema → karakter → trik → premis (ringkas) → struktur
    → [cek kejenuhan kendala] → scene 1..N → revisi → ungkap → naskah INTI

Rute C (thriller/prosedural — struktur dulu):
  mulai → tema → struktur → karakter → trik → premis (ringkas)
    → [cek kejenuhan kendala] → scene 1..N → revisi → ungkap → naskah INTI
```

Aturan umum: `/audit` dan `/check` boleh dipanggil di tahap mana pun;
`/revise` boleh diulang; setiap tahap output-nya jadi input tahap berikut;
**cek kejenuhan kendala** dilakukan setelah semua langkah desain selesai dan
sebelum satu baris naskah ditulis — tidak lulus = jangan mulai menulis scene.
Untuk cerita tertutup (ruang terkunci/kampung terisolasi), `/premise` harus
selesai sebelum `/trick`.

### 1. `/start` — Inisialisasi proyek

Kumpulkan parameter ini sebelum menulis (untuk SH, jawab singkat — satu
baris per parameter, bukan dokumen novel):

| Parameter | Pilihan |
|---|---|
| Subtipe | klasik / sosial / psikologis / thriller / ruang terkunci / trik narasi / prosedural / terbalik / ringan |
| Panjang | 1 part (2–3 mnt) / seri 2–3 part / seri 5+ part |
| Sudut pandang | orang pertama / orang ketiga terbatas / multi-sudut / mahatahu (hati-hati) |
| Jenis trik inti | ruang terkunci / alibi / ganti identitas / jebakan narasi / motif terbalik / logika berantai |
| Nada | realis dingin / gotik gelap / harian mencekam / kritik sosial / humor hitam / hangat sehari-hari |
| Premis tema | satu kalimat, mis. "Keadilan yang lepas kendali lebih berbahaya daripada kejahatan" |
| Target | penonton horor Indonesia, keluarga-keluarga kampung/kota kecil |
| Arena sosial | sistem tertutup/semi-tertutup tempat konflik terjadi (kampung, kos, sekolah, rumah sakit, kantor) |
| Mesin relasi | penggerak interaksi tokoh: perebutan kuasa / cermin dua tokoh / tokoh tunggal terjebak / kejar-kejaran / saling sandera rahasia |

Output: kartu ringkas proyek + hipotesis mesin relasi (siapa menjaga tertib,
siapa ingin merebut kuasa, siapa paling takut kebenaran terbongkar). Catat di
`CATATAN KONTINUITAS` / bible lane, bukan file status terpisah.

### 2. `/theme` — Premis tema (Lajos Egri)

> "Misteri tanpa premis hanya permainan teka-teki; misteri berpremis barulah
> sastra." — adaptasi Egri, *The Art of Dramatic Writing*.

- **Premis satu kalimat:** format "{sifat manusia/fenomena sosial} menyebabkan
  {akibat}". Contoh: "Obsesi mengendalikan akhirnya menghancurkan pengendalinya
  sendiri." / "Harga kebenaran kadang lebih mahal daripada harga kebohongan."
- Premis harus **bisa diperdebatkan** (ada yang akan menolaknya) dan
  **bisa dibuktikan** (akhir cerita adalah "pembuktian"-nya).
- Kejahatan adalah ekspresi ekstrem dari tema; proses pemecahan adalah
  pembuktian tema; pengungkapan adalah puncak pembuktian.
- Uji tiga dimensi Egri: fisik (tema di dunia fisik tokoh), sosial (tema di
  struktur/kuasa), psikologis (tema di konflik batin).
- Kesesuaian subtipe: klasik → tema tersirat lewat mekanisme trik; sosial →
  tema adalah akar sosial kejahatan; psikologis → tema lewat dilema batin;
  thriller → tema lewat pilihan di situasi ekstrem.

### 3. `/trick` — Arsitektur misteri inti

Prinsip Shonda Rhimes: **"Ketahui dulu adegan terakhir."** Tentukan dulu
momen pengungkapan (apa kebenarannya? apa yang dirasakan penonton?), lalu
mundur ke awal.

Output (`trick-design`, dicatat ringkas di draf, bukan file novel):

1. **Trik inti:** permukaan (yang dilihat penonton) / kebenaran (yang
   sebenarnya terjadi) / mekanisme (bagaimana permukaan terbentuk).
2. **Verifikasi keadilan (Knox 10 + Van Dine 20, butir yang relevan):**
   petunjuk sudah ditunjukkan semua ke penonton? Ada info yang disembunyikan?
   Ada aturan dunia yang dilanggar?
3. **Tata letak petunjuk:** daftar petunjuk kunci (nomor, scene muncul, cara
   tampil, prediksi perhatian penonton) + daftar red herring (nomor, kesimpulan
   salah yang dituju, cara melarutkannya) + tabel silang petunjuk–timeline.
4. **Kelayakan trik:** fisik (ruang terkunci/alibi wajib bisa terjadi),
   psikologis (motif/perilaku masuk akal), kontrol informasi (pengelolaan
   sudut pandang).
5. **Kerangka rencana pelaku (metode James Frey):** rencana lengkap pelaku
   langkah demi langkah → tiap langkah meninggalkan jejak = petunjuk →
   detektif menemukan tiap jejak = alur → pelaku melawan = eskalasi konflik.
6. **Matriks status pengetahuan:** tiap tokoh per scene tahu apa; penonton
   tahu/pasti-tahu/salah sangka/tidak tahu apa. Uji dua penonton: penonton
   naif (harus terkejut) + penonton detektif (harus bisa berkata "ternyata!").

**Prinsip desain (Chandler & Ellery Queen):**

- **Keunikan jawaban:** satu set petunjuk hanya mengarah ke satu kebenaran.
- **Keadilan petunjuk:** minimal 3 petunjuk kunci sudah tampil sebelum
  pengungkapan.
- **Kewajaran pengalihan:** red herring harus punya alasan naratif sendiri
  untuk ada.
- **Lingkar logis tertutup:** setelah trik terungkap, semua hal "janggal" di
  awal mendapat penjelasan.

### 4. `/premise` — Desain premis berkumpul

> "Di ruang terkunci, alasan tiap orang hadir adalah dinding penahan beban —
> cabut satu saja, cerita runtuh."

- **Peristiwa berkumpul:** warisan, pernikahan, kewajiban kerja, keadaan
  terjebak — plus siapa penggagasnya (tujuan permukaan + tujuan sebenarnya),
  urgensi waktu (mengapa sekarang?), dan sumber ketertutupan (fisik/sosial).
- **Daftar motif kehadiran per tokoh** (tiga lapis): alasan mandiri, alasan
  relasi, harga kalau tidak datang.
- **Uji balik per tokoh:** uji kurang (hapus tokoh ini, cerita masih berdiri?),
  uji ganti (bisakah tokoh ini diganti sepucuk surat?), uji waktu (bisakah ia
  terlambat/pulang awal tanpa mengubah alur?), uji tolak (mengapa ia tidak
  menolak undangan?).
- **Tokoh absen:** siapa diundang tapi tidak datang, dan apakah
  ketidakhadirannya sendiri jadi petunjuk/red herring?
- **Rantai sebab berkumpul → kejahatan:** peristiwa berkumpul → orang tertentu
  di ruang tertentu → peluang kejahatan → kejahatan terjadi. Apakah peristiwa
  berkumpul syarat perlu bagi kejahatan? Apakah pelaku memanfaatkan ciri
  peristiwa itu?
- Prinsip: motif kehadiran **tidak boleh** "karena cerita butuh ia di sana";
  motif terbaik adalah "harga tidak datang lebih besar daripada repotnya
  datang"; peristiwa berkumpul harus punya nilai sendiri walau tanpa kejahatan.

### 5. `/characters` — Sistem karakter

- **Detektif/tokoh utama:** profil (nama, latar, sifat, cacat inti, metode),
  peran Watson (pendamping/narator/pembanding), taruhan pribadi.
- **Kartu agen per tokoh kunci** (tokoh utama/pelaku/tersangka inti):
  identitas sosial | topeng | niat sebenarnya | ketakutan inti |
  hasrat saat ini | modal kuasa | ketergantungan | rahasia yang tak boleh
  terbongkar.
- **Pelaku:** kesan pertama yang dirancang, identitas+motif sebenarnya,
  sumber kemampuan berbuat jahat (keterampilan/sumber daya/kesempatan),
  narasi pembenaran diri pelaku, lintasan terbongkar (dari tersembunyi
  sempurna ke terbuka bertahap).
- **Matriks tersangka:** mode standar 5–8 orang (motif | peluang | kemampuan
  | alibi | kurva indeks kecurigaan); mode minimal 2–3 orang untuk misteri
  psikologis/naskah pendek (relasi dengan tokoh utama | kecurigaan permukaan
  | peran sebenarnya | kapan dibersihkan/terbongkar). Mode minimal: tiap
  tersangka memikul lebih banyak fungsi naratif.
- **Korban bukan NPC:** beri kepribadian dan rahasia utuh; korban punya
  banyak wajah (versi tiap tokoh); rahasia korban terkait kasus sebenarnya.
- **Peta relasi:** relasi tampak (siapa terbuka di pihak siapa), relasi
  tersembunyi (siapa berutang/benci/takut/mau menggantikan siapa), aliran
  sumber daya (uang/nama baik/perlindungan/informasi/kesempatan), asimetri
  pengetahuan (siapa tahu rahasia siapa tanpa diketahui), pemicu balik relasi
  (peristiwa apa yang langsung membubarkan/menyusun ulang aliansi).

**Prinsip karakter (McKee, *Story*):**

- Pilihan di bawah tekanan mengungkap tokoh: tiap tokoh kunci punya minimal
  satu momen dilema.
- Tokoh adalah makhluk strategis: tiap tokoh kunci punya topeng dan niat
  bawah secara bersamaan.
- Relasi bukan setelan, melainkan sisi yang bisa berubah: aliansi,
  ketergantungan, kebencian, perlindungan harus bisa ditulis ulang oleh
  peristiwa.
- Busur tokoh dan busur kasus saling menjalin: tokoh utama berubah batin
  sambil memecahkan kasus.
- Tersangka bukan alat: tiap tersangka punya alur pribadi yang mandiri dari
  kasus.

### 6. `/structure` — Desain struktur narasi

- Pilih model dan beri alasan: tiga babak / perjalanan pahlawan / kishotenketsu
  / kilas balik / multi-alur. (Rujukan struktur: `plot-structure`.)
- **Tiga babak varian misteri, diskalakan ke part SH 2–3 menit:**
  Babak 1 ±25% (kehidupan sehari-hari → kejadian → terseret; simpul: penemuan
  kasus; selesai saat penonton kenal semua tokoh utama dan misteri pertama
  berdiri). Babak 2 ±50% (paruh awal: penyelidikan permukaan, petunjuk,
  hipotesis salah; **pembalikan titik tengah**: membalikkan pemahaman paruh
  awal; paruh akhir: kebenaran dalam muncul, risiko pribadi naik; ujung babak
  2: momen tergelap / detektif terpojok). Babak 3 ±25% (petunjuk terakhir,
  adegan penalaran/konfrontasi, pengungkapan kebenaran, gema + tema naik).
  Untuk 1 part: babak 1 = scene 1, babak 2 = scene 2–3, babak 3 = scene
  penutup; untuk seri multi-part, babak 2 direntangkan lintas part dengan
  cliffhanger per part.
- **Garis besar per scene/part:** tabel scene | judul | peristiwa inti |
  operasi petunjuk | perpindahan kecurigaan | balik relasi | indeks ketegangan
  | jenis hook.
- **Dua timeline:** timeline cerita (urutan kejadian sebenarnya) vs timeline
  narasi (urutan penonton menerima info). Selisih keduanya adalah sumber
  utama misteri.
- **Tangga informasi (5 lapis):** (1) permukaan kasus — siapa celaka/apa yang
  terjadi; (2) ekologi tersangka — mengapa tiap orang tampak mungkin bersalah;
  (3) balik relasi — aliansi/ketergantungan/kendali ditulis ulang; (4) balik
  motif — di balik hasrat permukaan ada kebutuhan lebih dalam; (5) kebenaran
  emosional — pengungkapan mendefinisikan ulang relasi tokoh.
- **Peta hook:** per scene — pertanyaan yang dijawab | pertanyaan baru yang
  dibuka | jenis hook | daya dorong ke scene berikut.
- **Rencana keselarasan sudut pandang & pengetahuan:** scene mana penonton
  mendahului tokoh utama, mana tokoh utama mendahului penonton, mana keduanya
  sama-sama salah sangka.

**Prinsip struktur (Field + Snyder):**

- "Janji": janji genre yang dibuat di akhir babak 1 harus dibayar di babak 3.
- "Komplikasi progresif": tiap aksi penyelidikan harus memperoleh petunjuk
  baru ATAU memunculkan masalah baru.
- "Satu jawaban, dua pertanyaan": tiap scene menjawab minimal satu pertanyaan
  dan menciptakan pertanyaan baru yang lebih mahal.
- "Balik relasi": sebelum/sesudah titik tengah, minimal satu aliansi/
  ketergantungan besar ditulis ulang oleh peristiwa, bukan penjelasan.
- "Tak bisa kembali": setelah titik tengah, tokoh utama tak bisa mundur,
  taruhan hanya naik.

### 7. `/scene` — Penulisan per scene

Format kerja per scene (bukan format naskah akhir — naskah akhir tetap format
INTI v2):

- **Info scene:** POV, lokasi, waktu cerita, fungsi inti scene (mendorong
  penyelidikan / membangun tokoh / menanam petunjuk / membalik / mengungkap).
- **Tabel permainan scene:** topik permukaan (yang dibicarakan) | medan
  subteks (yang sebenarnya diperebutkan) | jalur penjajakan (siapa menguji
  siapa, menguji apa) | perubahan kuasa (siapa naik/turun) | operasi informasi
  (ungkap/sembunyi/sesatkan/tafsir ulang).
- **Naskah scene:** narasi + dialog TTS-ready Bahasa Indonesia sederhana,
  kalimat pendek. Dialog = penjajakan + menyembunyikan + membeli waktu,
  bukan sekadar penjelasan.
- **Hook akhir scene:** rancangan suspense untuk scene/part berikut.
- **Catatan penulisan (tidak masuk naskah akhir):** petunjuk yang ditanam
  (nomor), operasi pengalihan, perubahan arah kecurigaan (Tokoh A ↑, Tokoh B ↓),
  perubahan relasi, titik nyaris bocor/berhasil mengorek, status penalaran
  penonton saat ini, jenis hook akhir.

**Prinsip scene (Hitchcock):**

- **Suspense ≠ kaget.** Penonton tahu ada bom di bawah meja (suspense) vs bom
  tiba-tiba meledak (kaget). Utamakan suspense.
- **Ironi dramatis:** ketegangan maksimal saat penonton tahu lebih banyak
  daripada tokoh.
- **Busur dalam scene:** tiap scene punya mikro-struktur
  "harapan → hambatan → balik".
- **Kuasa harus bergerak:** dalam satu scene yang baik, minimal satu tokoh
  berubah posisi atas/bawah.
- **Hook harus berbiaya:** akhir scene bukan sekadar info baru, melainkan
  sesuatu yang membuat seseorang di scene berikut harus membayar harganya.
- **"Tokoh utama yang terlambat":** biarkan penonton merasakan bahaya sebelum
  tokoh utama tiba.

### 8. `/audit` — Audit konsistensi petunjuk

Boleh dipanggil di tahap mana pun. Pindai semua scene, ekstrak semua titik
muncul petunjuk, bandingkan dengan tata letak di `/trick`, lalu laporkan:

1. **Kelengkapan petunjuk:** petunjuk kunci sudah ditanam/belum; yang belum —
   daftar + saran scene penyisipan.
2. **Visibilitas petunjuk:** tiap petunjuk terlalu mencolok / pas / terlalu
   tersembunyi.
3. **Status red herring:** tiap pengalihan sudah aktif/belum, sudah
   dilarutkan/belum.
4. **Skor keadilan** (filter per subtipe): klasik/ruang terkunci — Knox
   10 penuh + Van Dine inti; prosedural — Knox #1, #2, #4, #6, #8 + cek
   realisme prosedur; psikologis — Knox #1, #8 + protokol keadilan narator
   tak andal; trik narasi — Knox #7, #8, #10 + cek keterlacakan di level
   kata; sosial/thriller/ringan — Knox #1, #2, #6 + cek kewajaran motif;
   terbalik — Knox tidak berlaku, ganti cek kelengkapan rantai penalaran
   detektif. Uji dua penonton (naif terkejut + detektif "ternyata!").
   Penilaian akhir: adil / cukup adil / tidak adil (wajib revisi).
5. **Deteksi lubang:** kontradiksi logika, bentrok timeline, perilaku tokoh
   tidak konsisten.

### 9. `/design-review` — Penilaian menyeluruh tahap desain

Jalankan bersamaan dengan cek kejenuhan kendala, setelah semua langkah
desain selesai:

1. **Skor kualitas dokumen** per dokumen desain (tema/trik/premis/karakter/
   struktur): 5 dimensi umum (kelengkapan/konsistensi internal/dapat
   diverifikasi/kepadatan kendala/potensi naratif, masing-masing 1–5) +
   butir khusus tiap dokumen.
2. **Verifikasi konsistensi lintas dokumen** per pasangan (tema↔trik,
   trik↔premis, premis↔karakter, dst.).
3. **Kejenuhan kendala** = kualitas dokumen ×0,35 + konsistensi lintas
   dokumen ×0,35 + tingkat kejenuhan kendala ×0,30.
4. Putusan: Siap / Hampir Siap / Butuh Perbaikan / Belum Siap — plus alasan
   pemblokir dan saran perbaikan berprioritas. Belum Siap = jangan mulai
   menulis scene.

### 10. `/check` — Penilaian kualitas per scene

Tiap scene dinilai 1–10 pada 7 dimensi (total 70), bobot per subtipe:

| Dimensi | Yang dinilai | Klasik | Sosial | Psikologis | Thriller | Ruang terkunci | Prosedural | Ringan |
|---|---|---|---|---|---|---|---|---|
| Ketegangan suspense | asimetri info, tangga info terbayar, hasrat membaca | ×1,0 | ×1,0 | ×1,2 | ×1,5 | ×1,0 | ×1,2 | ×0,8 |
| Teknik petunjuk | kewajaran petunjuk, daya sesat | ×1,5 | ×1,0 | ×1,0 | ×0,8 | ×1,5 | ×1,2 | ×1,0 |
| Konsistensi tokoh | perilaku/dialog khas, topeng vs niat terpisah | ×0,8 | ×1,2 | ×1,5 | ×1,0 | ×0,8 | ×1,0 | ×1,5 |
| Kendali ritme | naik-turun, panjang scene | ×1,0 | ×1,0 | ×1,0 | ×1,2 | ×1,0 | ×1,0 | ×1,0 |
| Ketat logika | rantai penalaran, lubang | ×1,5 | ×1,0 | ×0,8 | ×0,8 | ×1,5 | ×1,2 | ×0,8 |
| Kualitas sastra | gaya, citra, kalimat emas | ×0,8 | ×1,2 | ×1,5 | ×0,8 | ×0,8 | ×0,8 | ×1,5 |
| **Kepatuhan kendala** | kesetiaan eksekusi desain, deteksi reka-reka dadakan | **×1,2** | **×1,2** | **×1,2** | **×1,2** | **×1,2** | **×1,2** | **×1,2** |

Skor terbobot = Σ(skor × bobot) / Σ(bobot) × 10, tetap skala 70.
Peringkat: <35 tulis ulang → 35–47 dapat diterima → 47–59 baik → 59–70
sangat baik.

Butir **kepatuhan kendala**: apakah operasi petunjuk scene ini sesuai rencana
`/trick`? Apakah perpindahan kecurigaan sesuai garis besar `/structure`?
Apakah perilaku tokoh dalam batas `characters.md`/bible lane? Apakah balik
relasi/kuasa sesuai mesin relasi? Apakah hook akhir membayar tangga info dan
peta hook? Apakah dialog menjalankan tugas penjajakan/menyembunyikan/
menyesatkan, bukan penjelasan murni? Apakah ada "reka-reka berbahaya"
(info baru yang merusak kendala yang sudah dibangun)? Apakah motif kehadiran
sesuai `/premise`?

**Catatan reka-reka dadakan** (lampirkan setelah skor): wajar {jumlah} /
mencurigakan {jumlah} → daftar / berbahaya {jumlah} → daftar + rencana
penanganan. Akumulasi penyimpangan: {nilai} → normal/peringatan/serius/
tak terkendali.

**Bonus scene ansambel** (sosial/psikologis/seri diutamakan): satu dialog
sekaligus memajukan relasi, informasi, dan bahaya; satu peristiwa yang sama
menimbulkan biaya berbeda pada tiap tokoh; hook akhir scene mengubah penilaian
kasus SEKALIGUS relasi tokoh.

### 11. `/reveal` — Adegan pengungkapan kebenaran

Masuk babak 3. Rujukan: `references/twist-design.md`.

- **Pilih cara ungkap:** pamer penalaran detektif (kumpul ala Poirot) /
  pengakuan pelaku (psikologis, motif jadi penggerak) / pengelupasan
  bertahap (tiap ungkap membalik pemahaman sebelumnya) / penonton mendahului
  detektif (ungkap terbalik, tampilkan proses kejahatan) / ungkap di tengah
  konfrontasi (kejar-kejaran/lawan).
- **Ritme ungkap:** pra-ungkap (isyarat, biarkan penonton cerdas menebak
  0,5 detik lebih dulu) → ungkap inti (momen tepat kebenaran dibuka) →
  pasca-ungkap (gema emosi + makna naik).
- **Lapis balik (bila perlu):** lapis 1 membalik asumsi permukaan; lapis 2
  membalik pemahaman yang dibangun lapis 1; lapis 3 (hati-hati) kebenaran
  pamungkas.
- **Titik jatuh emosi:** reaksi apa yang diharapkan dari penonton setelah
  ungkap; bagaimana tema tampil dalam pengungkapan.

**Prinsip ungkap (Christie & Higashino Keigo):**

- **Momen "aha":** ungkap terbaik membuat penonton berkata "ternyata!"
  bukan "kok bisa?!".
- **Verifikasi kilas balik:** setelah ungkap, penonton mengingat kembali —
  tiap kejanggalan mendapat penjelasan.
- **Emosi dulu:** ungkap teknis trik harus disertai hantaman emosi.

### 12. `/revise` — Revisi dan pemolesan

Boleh dipanggil di tahap mana pun; idealnya sistematis setelah draf pertama
selesai. Empat mode:

| Mode | Fokus | Yang diperiksa |
|---|---|---|
| Struktur | ritme makro | proporsi tiga babak, posisi titik tengah, beat hilang, kurva ketegangan, urutan penutup MICE |
| Karakter | konsistensi tokoh | tiap orang punya suara sendiri? Busur lengkap? Kompas motif empat dimensi lengkap? Kurva kecurigaan wajar? |
| Petunjuk | logika penalaran | panggil `/audit` + verifikasi keadilan + siklus hidup red herring 5 tahap + matriks status pengetahuan |
| Bahasa | poles per scene | buang redundansi, perkuat citra, poles dialog, satukan gaya (rujukan: `line-editing`, `voice-style`) |

**Metode surat editor mandiri (Elizabeth George):** setelah draf pertama
selesai, baca cepat seluruh draf dalam 1–2 hari, lalu tulis surat "dari
editor" untuk diri sendiri — struktur (mana lambat? mana terburu-buru?
titik tengah bertenaga?), karakter (siapa paling lemah? suara siapa mirip
siapa?), petunjuk (mana terlalu jelas? mana terlalu samar? red herring
larutnya memuaskan?), emosi (mana seharusnya lebih sakit? mana lebih hangat?
titik jatuh emosi pengungkapan kena?). Surat itu jadi peta jalan revisi.
Output: daftar saran perbaikan + rencana perbaikan per scene.

## Sumber Metodologi Inti

| Sumber | Kontribusi inti | Pemakaian di sini |
|---|---|---|
| Robert McKee, *Story* | Scene = satuan terkecil perubahan nilai | Tiap scene wajib ada balik nilai |
| Syd Field, *Screenplay* | Struktur tiga babak, teori plot point | Kerangka template struktur |
| Blake Snyder, *Save the Cat!* | 15 beat | Rujukan verifikasi ritme |
| Raymond Chandler | "Kalau alur macet, masukkan orang bersenjata" | Dinamika scene (baca: komplikasi baru, bukan kekerasan) |
| S.S. Van Dine, *20 Aturan* | Dasar aturan penalaran adil | Sistem audit petunjuk |
| Ronald A. Knox, *10 Perintah* | Daftar larangan | Verifikasi keadilan |
| Alfred Hitchcock | Suspense vs kaget, MacGuffin | Kerangka desain suspense |
| Agatha Christie | Desain tersangka, trik narasi | Matriks tersangka, jenis trik |
| Higashino Keigo | Misteri sosial, kebenaran berbasis emosi | Desain motif, titik jatuh emosi |
| Matsumoto Seichō | Kejahatan struktural sosial | Template misteri sosial |
| Lajos Egri, *The Art of Dramatic Writing* | Premis, tokoh tiga dimensi | Sistem premis tema, kedalaman tokoh |
| Wayne Booth, *The Rhetoric of Fiction* | Teori narator tak andal | Desain keandalan narasi |
| Patricia Highsmith | Psikologi sudut pandang pelaku | Dunia batin pelaku |

## Manajemen Status

Status proyek dicatat di ledger + bible lane (INTI), BUKAN di file
`.thriller-state.json`. Yang dicatat per proyek naskah: subtipe, panjang
(jumlah part), tahap berjalan, tahap selesai (inisialisasi, tema, trik,
karakter, struktur), tema satu kalimat, total scene/part, scene selesai,
pelacak petunjuk (sudah ditanam `C01..`, tertunda, red herring `H01..`).
Tiap langkah selesai dicatat jejak keputusannya: kendala yang ditetapkan,
kendala yang dipakai dari hulu, asumsi yang dibuat, keputusan kunci beserta
alasannya, pertanyaan terbuka — untuk keperluan kilas balik (meta-review).

### Cek kejenuhan kendala (otomatisasi manual)

Setelah semua langkah desain selesai, kumpulkan semua asumsi dari jejak
langkah → daftar asumsi belum tertutup; kumpulkan semua kendala yang
ditetapkan → daftar kendala; untuk tiap asumsi, periksa apakah ada kendala
yang menutupnya; asumsi yang tidak tertutup = **ruang kendala kosong** →
wajib diselesaikan sebelum menulis. Laporan: tingkat kejenuhan =
asumsi tertutup / seluruh asumsi; daftar ruang kosong (siapa mengasumsikan,
siapa seharusnya menetapkan); putusan lulus/tidak lulus.

## Referensi

- `references/suspense-technique.md` — teknik suspense & ketegangan (Hitchcock)
- `references/clue-design.md` — desain petunjuk & keadilan (Knox/Van Dine)
- `references/twist-design.md` — desain balik & pengungkapan
- `references/red-herring.md` — desain pengalihan (red herring)
- `references/knowledge-state.md` — pelacakan status pengetahuan
- `references/unreliable-narrator.md` — narator tak andal

Tidak terpasang dari hulu (sengaja, di luar skala naskah pendek / diduplikasi
skill lain): `anti-patterns.md`, `character-archetype.md`,
`ensemble-dynamics.md`, `gathering-premise.md`, `hierarchical-generation.md`,
`impossible-crime.md`, `mystery-structure.md`, `narrative-voice.md`,
`pacing-tension.md`, `prose-craft.md`, `scoring-rubrics.md`,
`series-design.md`, `setting-atmosphere.md`, `subtype-beatsheets.md`,
template `project-init-*.md` (6 file), dan `QUICKREF.md` hulu (isinya sudah
diringkas ke dalam skill ini). Bila butuh, ambil dari hulu dan audit dulu.

## Catatan Audit Hulu (11 Des 2026)

- SKILL.md hulu dibaca penuh (1.306 baris): **aman dipasang setelah adaptasi**.
  Isinya murni metodologi penulisan — tidak ada skrip, perintah shell, pemanggil
  API, kredensial, token, pengiriman data, atau instruksi tersembunyi.
  Satu-satunya kemiripan kata kunci ("Secret:") di QUICKREF hulu adalah
  prompt cerita ("rahasia tokoh apa yang runtuh bila terbongkar"), bukan
  kredensial.
- 7 referensi hulu dibaca penuh dan diaudit dengan hasil sama (suspense,
  clue, twist, red-herring, knowledge-state, unreliable-narrator, QUICKREF).
- Konflik dengan INTI yang sudah dinetralkan di bagian Adaptasi: skala novel
  → naskah pendek; file status `.thriller-state.json` → ledger/bible;
  `/export` novel → naskah format INTI; perintah slash → langkah manual;
  saran Chandler soal kekerasan → komplikasi; Knox #5 (stereotip) → dilarang.
- Instalasi: `npx skills add https://github.com/pajama-studio/thriller
  --skill thriller-writing` **gagal di prompt interaktif** (meminta pilih
  agent, stdin bukan TTY; tanpa `-g/-y` sesuai aturan) — tidak ada yang
  terpasang lewat npx. Dipasang **manual** dari SKILL.md hulu yang sudah
  diaudit, diterjemahkan/di–adaptasi ke Bahasa Indonesia.
- Sumber: https://github.com/pajama-studio/thriller/tree/main/thriller-writing
  (lisensi MIT), katalog https://skills.sh/pajama-studio/thriller/thriller-writing
