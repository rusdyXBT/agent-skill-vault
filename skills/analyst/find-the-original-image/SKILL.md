<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: find-the-original-image
description: "Reverse image search lewat Yandex, Google Lens, Bing Visual Search, TinEye, dan Baidu untuk menemukan publikasi pertama sebuah gambar — siapa yang mempublikasikan duluan, kapan, dan dengan caption apa. Dipakai untuk memverifikasi gambar klaim viral sebelum dijadikan bahan naskah Example Lane dan Example Lane, dan untuk mengecek apakah sebuah gambar adalah stok, repost, atau hasil daur ulang. Minimal 3 mesin per pencarian; video dicari lewat keyframe. Tanpa API key, tanpa dependensi, tanpa login. DILARANG dipakai untuk face-search siapa pun — terutama mencari wajah nabi/tokoh suci (INTI v2: wajah nabi/tokoh suci tidak pernah ditampilkan)."
license: MIT
compatibility: "Agent AI apa pun yang bisa memakai web search dan membaca halaman web. Tanpa web access skill ini hanya bisa menjelaskan metodenya; semua verdict tetap belum terverifikasi."
metadata:
  title: "Find the Original Image"
  category: "Verification"
  requires: "none"
  data-needed: "None"
  homepage: "https://github.com/useosint/skills"
  author: "UseOSINT (diadaptasi untuk script agent)"
  version: "1.0.0-script agent"
---

# Find the Original Image — Cari Publikasi Pertama Gambar

Tujuannya hampir tidak pernah sekadar "menemukan kecocokan". Tujuannya adalah
**menemukan publikasi paling awal dan membaca halamannya**. Kecocokan hanya
memberi tahu gambar itu ada di tempat lain; halaman paling awal memberi tahu
fotografernya, tanggalnya, caption-nya, dan nama-namanya — dan itulah yang
dipakai sebagai pijakan verifikasi.

Kesalahan pemula: mengunggah satu frame penuh ke satu mesin, tidak mendapat
apa-apa, lalu menyimpulkan gambar itu tidak terindeks. Memotong (crop) ke satu
objek yang khas lalu mencari ulang sering menemukan hal yang tidak bisa
ditemukan pencarian full-frame.

## Aturan script agent (INTI v2 menang atas skill ini)

- **Pemakaian di script agent: verifikasi bahan, bukan identifikasi orang.**
  Dipetakan ke workflow **FU (Example Lane)** dan **KH (Example Lane)**: sebelum sebuah
  gambar klaim viral dijadikan bahan naskah, cari publikasi pertamanya.
  Kalau gambar ternyata lebih tua dari klaim, dari negara lain, atau dari
  konteks berbeda, naskah WAJIB meluruskannya — hook Example Lane boleh
  mengajukan klaim viral sebagai pertanyaan, isinya wajib meluruskan
  (INTI: jangan sebar hoaks, jangan klaim absolut).
- **DILARANG face-search.** Skill ini TIDAK dipakai untuk mencari wajah
  siapa pun — bukan untuk mengidentifikasi orang dari foto, bukan untuk
  melacak avatar/profil seseorang, bukan untuk mencari orang mirip. Kalau
  gambar berisi wajah, crop ke elemen non-wajah yang khas (seragam, papan
  nama, logo, kendaraan, bangunan, watermark) dan cari elemen itu.
- **DILARANG mencari wajah nabi/tokoh suci.** INTI v2: wajah nabi/tokoh suci
  tidak pernah ditampilkan — cahaya, dari belakang, atau narasi. Larangan
  ini juga berlaku untuk pencarian: jangan pernah memakai reverse image
  search (mesin umum maupun mesin wajah seperti PimEyes/FaceCheck.ID/
  Search4Faces) untuk mencari atau mengidentifikasi wajah nabi/tokoh suci.
  Mesin face-search TIDAK dipasang dan TIDAK dipakai di script agent.
- **Metode murni, tanpa dependensi/key/bypass.** Semua mesin dipakai lewat
  antarmuka web publiknya. Tidak ada API key, tidak ada akun, tidak ada
  skrip bypass anti-bot, tidak ada login ke akun orang lain. Kalau sebuah
  mesin meminta login atau memblokir, catat sebagai "mesin tidak bisa
  diakses" — jangan mengakali.
- **Minimal 3 mesin per pencarian.** Mesin-mesin ini terus-menerus tidak
  sepakat, dan ketidaksepakatan itu sendiri adalah informasi: TinEye
  menemukan salinan persis dari bertahun-tahun lalu sementara Lens hanya
  menemukan repost baru-baru ini adalah ciri khas media daur ulang.
- **Hasil dicatat seperti sumber lain.** Publikasi pertama yang ditemukan
  dicatat di field SUMBER naskah dengan tanggal akses dan peringkat A/B/C
  mengikuti INTI §7. Gambar tanpa sumber yang bisa dicek (tangkapan layar
  anonim, video tanpa rujukan) = peringkat C = tidak dipakai.
- **Jangan mengunggah gambar sensitif.** Mengunggah gambar ke mesin
  komersial berarti mengungkapkan gambar itu ke vendor tersebut. Untuk
  materi sensitif, cari memakai crop yang menghilangkan detail pengenal —
  atau jangan cari sama sekali.

## Pilih mesin sesuai gambar yang dipegang

| Gambar yang dipegang | Mulai dari | Alasan |
| --- | --- | --- |
| Pemandangan jalan di luar Amerika Utara / Eropa Barat | Yandex | Terindeks dalam konten web Rusia, Asia Tengah, Eropa Timur, Turki, dan Tiongkok yang kurang dirambah Google. |
| Produk, sampul buku, karya seni, tumbuhan, hewan | Google Lens | Pengenalan objek dan entitas, terhubung ke Shopping dan Knowledge Graph. |
| Ada teks di dalam gambar | Google Lens | Meng-OCR frame dan memungkinkan pencarian dari string hasil ekstraksi. Sering kali teksnya adalah jawabannya dan pencarian gambarnya tidak relevan. |
| Landmark atau bangunan terkenal | Google Lens | Klasifikasi landmark adalah fitur tunggal terkuatnya. |
| Satu area spesifik dari foto yang ramai | Bing Visual Search | Gambar kotak pada gambar yang diunggah lalu mesin mencari ulang hanya area itu — loop crop-and-retry tercepat. |
| Foto pers, meme, atau apa pun yang dicurigai sudah tua | TinEye | Satu-satunya mesin besar yang bisa mengurutkan dari yang terlama dan andal memunculkan salinan yang sudah dimodifikasi. |
| Konten berbahasa Tiongkok atau di-host di Tiongkok | Baidu image search | Cakupan yang tidak dimiliki mesin lain. |

Jalankan minimal tiga. TinEye menemukan salinan persis dari bertahun-tahun
lalu sementara Lens hanya menemukan repost baru adalah ciri media daur ulang.

### Apa yang sebenarnya dilakukan tiap mesin

**Yandex** mencocokkan berdasarkan kemiripan visual. Halaman hasilnya
mengelompokkan "situs yang memuat gambar ini" secara terpisah dari "gambar
mirip" — hanya kelompok pertama yang merupakan bukti. Yandex mentolerir crop,
rotasi, dan rekompresi berat lebih baik daripada yang lain. (Yandex juga
memiliki komponen kemiripan wajah yang kuat — komponen itu TIDAK dipakai di
script agent; pakai hanya kelompok "situs yang memuat gambar ini".)

**Google Lens** sudah bergeser dari pencocokan duplikat seluruh gambar ke arah
"ini apa, dan apa yang bisa saya jual". Untuk kerja provenans, pakai opsi
yang menampilkan daftar halaman yang memuat gambar, bukan carousel
kecocokan visual, dan perkirakan ia akan mengembalikan foto yang mirip
secara visual tapi tidak berhubungan seolah-olah itu kecocokan.

**Bing Visual Search** berada di antara keduanya. Alat pilih-areanya adalah
alasan memakainya: tanpa siklus unduh, crop, unggah ulang.

**TinEye** berbasis crawl dan relatif kecil — banyak gambar mengembalikan nol
hasil, dan ketiadaan di TinEye tidak membuktikan apa-apa. Yang tidak bisa
dilakukan mesin lain: pencocokan duplikat persis dan hampir-persis dengan
kemampuan mengurutkan dari yang terlama, serta deteksi salinan yang di-crop,
diubah warna, atau diberi watermark, yang akan ditampilkan berdampingan
dengan input.

## Metode

1. **Perbaiki input.** Ambil salinan resolusi tertinggi yang bisa didapat —
   file-nya sendiri, bukan tangkapan layar dari file itu. Tangkapan layar
   menambah resize dan rekompresi yang menghabiskan kecocokan. Jangan
   mengubah apa pun dulu; catat metadata yang terlihat seadanya.
2. **Full frame, semua mesin.** Murah, kadang langsung dapat.
3. **Crop dan cari ulang.** Ini langkah dengan hasil tertinggi di seluruh
   skill. Fingerprint satu frame penuh didominasi latar; crop rapat ke
   tanda pengenal non-wajah — papan nama, logo, kendaraan, tato, sudut
   bangunan — dan cari tiap crop secara terpisah. Repost sering di-crop dan di-frame ulang, jadi crop
   sering cocok saat frame penuh tidak cocok.
4. **Balik horizontal (flip).** Mirroring adalah cara rutin menghindari
   pencocokan otomatis dan artefak rutin dari rekaman layar dan repost
   video. Balik lalu jalankan ulang mesin yang sama.
5. **Preprocess lalu coba lagi** untuk input berkualitas rendah — upscale,
   denoise, koreksi level.
6. **Untuk video**, ekstrak keyframe dan cari keyframe itu sebagai still.
   Cari satu frame dari awal, tengah, dan akhir, plus frame apa pun yang
   memuat papan nama atau objek khas. Satu keyframe yang kena biasanya
   yang memecahkan kasus video.
7. **Urutkan dari yang terlama.** Di TinEye, urutkan dari yang terlama.
   Lalu perlakukan tanggal itu sebagai batas atas (ceiling), bukan jawaban,
   dan lanjut ke langkah 8.
8. **Baca halaman kecocokan.** Buka halaman-halaman itu. Panen: kredit
   fotografer, agensi, caption, nama orang, tanggal di halaman, nama file
   di URL gambar (sering berbentuk `2019-04-city-event-03.jpg`), dan teks
   artikel di sekitarnya. Di sinilah petunjuknya berada.

## Menetapkan publikasi pertama, bukan sekadar kecocokan

Tanggal salinan paling awal yang diketahui adalah klaim tentang cakupan
pencarianmu, bukan tentang dunia. Untuk mengeraskannya:

- Periksa tanggal halaman kecocokan terhadap arsip web (mis. Wayback
  Machine) — tangkapan pertama arsip atas URL itu membatasi kapan halaman
  itu benar-benar ada, dan tanggal tampil di halaman bisa dimaju- atau
  dimundurkan oleh CMS-nya.
- Pakai operator pencarian berbatas tanggal (web search) untuk mencari
  penyebutan teks yang lebih awal tentang peristiwa atau caption yang sama.
- Cari gambar yang sama pada resolusi yang lebih besar. Versi terbesar
  biasanya paling dekat dengan sumber; salinan kantor berita akan lebih
  besar daripada repost-nya di media sosial. Urutan "gambar terbesar" di
  TinEye berguna di sini.
- Periksa pustaka stok yang jelas. Foto yang dikreditkan ke tiga peristiwa
  berita berbeda di tiga negara adalah stok, dan "aslinya" adalah halaman
  lisensi.
- Watermark dan slug agensi di dalam frame mengalahkan indeks apa pun.
  Crop watermark-nya dan cari itu saja.

## Mesin khusus wajah: TIDAK dipakai

PimEyes dan FaceCheck.ID merayapi web terbuka untuk wajah dan mencocokkan
berdasarkan kemiripan biometrik. Mereka menemukan orang yang tidak akan
ditemukan mesin umum. Mereka juga membawa risiko nyata:

- Template wajah adalah **data biometrik** di bawah GDPR Pasal 9 — kategori
  khusus yang membutuhkan dasar hukum eksplisit, bukan sekadar kepentingan
  yang sah.
- Illinois BIPA dan Texas CUBI menciptakan hak gugat privat dan ganti rugi
  berdasarkan undang-undang untuk pengumpulan pengenal biometrik tanpa
  persetujuan tertulis.
- Ketentuan PimEyes sendiri memosisikannya sebagai alat untuk mencari wajah
  **milikmu sendiri** dan menawarkan opt-out. Menjalankan wajah pihak ketiga
  melaluinya melanggar ketentuan itu apa pun niatnya.

**Di script agent, mesin face-search tidak dipakai sama sekali** — tidak
PimEyes, tidak FaceCheck.ID, tidak Search4Faces, tidak komponen wajah
Yandex. Tidak untuk mengidentifikasi orang asing dari foto, tidak untuk
memberi nama pada wajah di kerumunan, tidak untuk menemukan individu privat,
dan tidak untuk mencari wajah nabi/tokoh suci. Hit face-engine — andaipun
didapat dari sumber lain — TIDAK pernah dipakai sebagai bukti; false positive
orang mirip itu umum dan mesin tidak memberi alasan yang bisa diaudit.

## Di mana ini bisa salah

- **Mirip bukan sama.** Tiap mesin mencampur "halaman yang memuat gambar
  ini" dan "gambar yang terlihat seperti ini" ke dalam satu grid visual.
  Hanya yang pertama bukti. Konfirmasi kandidat dengan membukanya dan
  membandingkan detail level piksel — posisi tangan, lipatan kain, pantulan.
- **Ketiadaan adalah kondisi default, bukan temuan.** Gambar yang tidak
  terindeks, baru diterbitkan, di balik login, dan hanya ada di aplikasi
  mengembalikan nol. "Tidak ada hasil di empat mesin" berarti gambar itu
  tidak ada di indeks-indeks itu, yang merupakan bukti lemah untuk
  orisinalitas dan bukan bukti sama sekali untuk keaslian.
- **Fotografi stok meracuni atribusi.** Headshot "CEO" yang muncul di empat
  puluh situs yang tidak berhubungan adalah model stok, dan entitas yang
  memakainya mungkin palsu — itu sendiri adalah temuan, dan temuan yang
  bagus.
- **Gambar hasil AI tidak punya asal untuk ditemukan.** Nol kecocokan plus
  ciri-ciri generatif adalah hasil yang berbeda; jangan simpulkan foto itu
  adalah karya asli yang belum diterbitkan — catat sebagai "tidak ditemukan
  asal + ciri generatif" dan jangan jadikan bahan tanpa verifikasi lanjutan.
- **Mesin menulis ulang sejarah.** Hasil tidak bisa direproduksi: indeks
  menghapus halaman, hasil berubah urutan, dan hit yang ditemukan minggu
  lalu bisa hilang. Screenshot halaman hasil dan arsipkan URL kecocokan
  saat itu juga ketika menemukannya.
- **Crop menyesatkan ke arah sebaliknya.** Crop rumput atau langit
  mengembalikan ribuan kecocokan yang yakin tapi tidak bermakna. Crop ke
  yang *tidak biasa*, bukan sekadar yang ada.
- **Kamu mungkin bocor.** Mengunggah gambar ke mesin komersial
  mengungkapkannya ke vendor itu dan bisa membuka ketertarikanmu. Untuk
  materi sensitif, cari memakai crop yang menghilangkan detail pengenal —
  atau jangan cari.

## Penilaian keyakinan

- **Confirmed original source (Terkonfirmasi)** — ada halaman yang
  mendahului semua salinan lain yang ditemukan, di-host oleh pihak asal
  yang masuk akal (fotografer, agensi, akun pemilik), dengan tanggal di
  halaman yang dikuatkan tangkapan arsip independen, dan tidak ada versi
  yang lebih besar atau lebih awal.
- **Probable (Mungkin)** — salinan paling awal konsisten di seluruh mesin
  dan host-nya masuk akal, tapi tanggalnya hanya bersandar pada klaim
  halaman itu sendiri, atau arsip tidak punya tangkapan dari periode itu.
- **Match only (Hanya kecocokan)** — bisa menunjukkan gambar itu muncul di
  URL tertentu pada tanggal tertentu. Katakan persis itu. Jangan naikkan
  menjadi "yang asli".
- **Unconfirmed (Belum terkonfirmasi)** — kemiripan visual tanpa verifikasi
  level piksel, atau hasil satu mesin yang tidak bisa direproduksi.

## Contoh kerja

Sebuah akun memposting foto ber-caption "penggerebekan polisi pagi ini,
[kota]". Full frame di Lens: tidak ada apa-apa kecuali stok polisi anti
huru-hara generik. Yandex: selusin foto polisi mirip, tidak ada yang cocok.
TinEye: tidak ada hasil — dicatat sebagai tidak informatif, karena indeks
TinEye kecil.

Crop ke patch bahu lalu cari ulang di Bing memakai region select. Patch itu
terbaca sebagai kesatuan kota dari negara yang berbeda dari yang diklaim
caption. Crop papan toko di latar, OCR lewat Lens, dan cari nama bisnis itu
sebagai teks. Dua hit, keduanya jalan di negara lain itu. Jalan buntu pada
pencarian gambar itu sendiri — tapi pivot teks itu yang menemukan.

Kembali ke Yandex dengan crop etalase: galeri berita dari tiga tahun lebih
awal, jalan yang sama, awning toko yang sama, susunan penghalang yang sama.
Fotografer dikreditkan. Arsip menunjukkan tangkapan halaman galeri itu dua
hari setelah tanggal yang tertera, yang menguatkannya.

Kesimpulan: **terkonfirmasi** gambar ini diterbitkan bertahun-tahun sebelum
peristiwa yang diklaim, di negara lain. Dikontekstualisasi ulang, bukan
direkayasa. Di script agent, hasil ini dicatat di SUMBER naskah (dengan
tanggal akses + peringkat A/B), dan naskah Example Lane/Example Lane yang memakai
gambar itu wajib meluruskan klaim viralnya.

## Pivot (di script agent)

| Yang didapat | Lanjutkan ke |
| --- | --- |
| Gambar terbukti daur ulang / konteks salah | Tulis pelurusan di naskah FU/KH; catat publikasi pertama + tanggal akses di SUMBER (peringkat A/B) |
| Klaim faktual lain di balik gambar | `fact-checker` — cek silang dua sumber independen |
| Lokasi / jalan / etalase teridentifikasi | Catat sebagai klaim lokasi yang masih perlu verifikasi, bukan fakta final |
| Halaman kecocokan sudah hilang/berubah | Cek arsip web (Wayback Machine) lewat web search |
| Teks caption, nama bisnis, slug nama file | Cari sebagai teks lewat web search |
| Diduga manipulasi atau hasil AI | Catat "tidak ditemukan asal + ciri generatif"; jangan jadikan bahan tanpa verifikasi lanjutan |
| Foto profil/avatar dipakai ulang | Catat sebagai sinyal repost/identitas daur ulang; JANGAN lanjut ke face-search |

## Sumber hulu dan catatan adaptasi

- Hulu: `useosint/skills`, skill `find-the-original-image`, lisensi MIT,
  commit `06243a5` (diakses 11 Des 2026). SKILL.md hulu diaudit penuh
  sebelum install: murni teks metode, tanpa skrip, tanpa kredensial, tanpa
  instruksi tersembunyi, tanpa exfiltrasi.
- Adaptasi script agent: diterjemahkan ke Bahasa Indonesia; bagian
  face-search hulu (Yandex wajah, PimEyes, FaceCheck.ID, Search4Faces)
  diganti larangan total; referensi silang ke skill OSINT hulu yang tidak
  dipasang (`secrets-in-file-metadata`, `read-deleted-pages`,
  `google-like-a-spy`, `geolocate-from-pixels`, `is-this-photo-real`,
  `find-anyone`, `who-owns-this-domain`, `hunt-a-handle`,
  `pattern-of-life-from-socials`, `where-was-this-taken`,
  `investigate-without-getting-made`) diganti pemetaan ke workflow
  FU/KH + `fact-checker` atau cara manual; file referensi hulu
  (`reference/preprocessing.md`, `reference/engine-matrix.md`) tidak ikut
  dipasang — isi intinya sudah ada di tabel mesin dan langkah 5 di atas.
- INTI v2 menang atas skill ini bila bertentangan.
