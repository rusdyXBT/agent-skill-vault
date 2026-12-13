# Style Sheet Guide — Panduan Lembar Gaya (script agent)

Lembar gaya per lane dicatat di bible lane
(`~/workspace/agent-naskah/bible-<lane>.md`, bagian register + nada
baca) dan, untuk seri multi-part, di `CATATAN KONTINUITAS` naskah.
Lembar gaya bersifat opsional per lane baru; cek prosa manual
membacanya bila ada.

## Frontmatter

```yaml
---
type: style-sheet
language: id
dialect: unspecified
preferred:
  - use: salat
    avoid: sholat
  - use: oke
    avoid: okay
watch-words:
  - ternyata
  - tiba-tiba
allow-words:
  - Alhamdulillah
samples:
  - NSK-261211-FU-01.md
---
```

- `type` harus `style-sheet`.
- `language` di script agent selalu `id`.
- `dialect` di script agent selalu `unspecified` (naskah Indonesia;
  pasangan ejaan Inggris seperti colour/color, grey/gray TIDAK
  berlaku). Catat varian ejaan Indonesia sebagai entri `preferred`
  mengikuti EYD (skill `indonesia-eyd-writing-skill` bila terpasang).
- `preferred` entries need a non-empty `use` and `avoid` that differ.
  Tulis satu entri per bentuk yang dihindari. Satu entri
  `preferred` yang menyebut satu kata dari pasangan dialek mengganti
  pasangan itu.
- `watch-words` may be phrases. Pencocokan tidak peka huruf besar/
  kecil pada batas huruf, jadi kata majemuk dan posesif ikut
  terhitung.
- `allow-words` membisukan kata filter, adverb, echo words,
  said-bookisms, dan pasangan dialek bawaan yang dipakai lane ini
  dengan sengaja.
- `add-words` dan `replace-words` mengubah daftar kata cek prosa
  untuk lane ini, satu entri `- list-name: word, word` per baris.
  Tambah kata hanya bila owner memintanya, lalu catat di bible lane.
  Jangan mengisi daftar dari terjemahan daftar Inggris — pakai kata
  bahasa Indonesianya sendiri.
- `samples`: naskah `JADI` yang suaranya sudah benar, tiap file
  disebut satu-satu dengan nama filenya. Jangan pernah mendaftar
  naskah yang belum disetujui owner.

## Sections

**Voice.** Jarak narasi (seberapa dekat dengan kepala karakter POV),
ritme kalimat, register (formal, polos, liris — di script agent:
register lane yang dikunci, lihat tabel di SKILL.md), dan apa yang
tidak pernah dilakukan prosa ini. Kutip dua atau tiga kalimat dari
naskah `JADI` yang terdengar persis benar; kutipan contoh
mengkalibrasi lebih baik daripada kata sifat. Untuk lane motion,
tulis juga nada baca per scene (mis. KH: hadits/doa khidmat-pelan,
kisah mengalir; SH: pelan lalu tegang naik; FU: hook cepat-tegas,
pelurusan tenang-jelas). Jangan tulis profil suara baru untuk
KH/SH/FU — suara motion sudah dikunci (Charon/Enceladus/Puck).

**Spelling And Usage.** Jelaskan pilihan ejaan (EYD) dan setiap
pengecualian. Aturan pemakaian seperti *salat* bukan *sholat*,
*oke* bukan *okay*, dan transliterasi Arab mengikuti
`transliterasi-arab.md` di `~/workspace/agent-naskah/`.

**Capitalisation.** Gelar dan pangkat (*nabi* vs *Nabi Yusuf*),
institusi, istilah ciptaan, nama Tuhan, dan arah (*Utara* sebagai
wilayah). Istilah ciptaan juga dicatat di bible lane. Kapitalisasi
mengikuti EYD.

**Hyphenation And Compounds.** Setiap kata majemuk yang sudah
diputuskan lane ini: *tanda-tangan*, *setengah-terang*,
*kata-kata* — catat bentuk bakunya menurut EYD, bukan menurut
kebiasaan Inggris.

**Numbers, Dates, And Time.** Ambang batas penulisan angka dengan
huruf, cara penulisan tanggal dan kalender, dan cara menyebut waktu.
**Aturan TTS-ready (mengikat):** angka, singkatan, dan satuan
ditulis cara bacanya — `dua ribu dua puluh enam`, `tiga koma lima`,
`lima belas menit`, `dua kilogram`, `lima persen`, `rupiah`.
Jangan tulis `Rp`, `cth.`, `dsb.`, `dll.` di narasi/dialog.

**Dialogue And Punctuation.** Tanda petik ganda untuk dialog
Indonesia (`"..."`), tanda hubung/em dash, gaya elipsis, fungsi
huruf miring, dan tag default (bahasa Indonesia: *kata*/*tanya*/
*jawab* plus action beat adalah baseline). Sertakan satu contoh
baris dialog beserta tag-nya. Tag yang mendikte cara mendengar
dialog (*bentak*, *desis*, *seru*) hanya dipakai bila disengaja dan
dicatat di sini.

**Character Voices.** Satu baris per karakter POV atau penutur utama,
ditautkan ke bible lane:

`- **Toink** — santai; kalimat pendek saat panik.`

File karakter (bible lane) tetap kanon. Untuk lane motion
(KH/SH/FU): TIDAK ada entri Character Voices untuk
Charon/Enceladus/Puck — itu suara narasi, bukan karakter.

**Watch List.** Alasan tiap watch word ada di daftar dan aturannya
(*satu per scene*, *ganti dengan kata benda konkret*).

## Extracting a voice from sample prose

Baca minimal 1.000 kata naskah `JADI` dan catat, beserta contoh:

1. Distance: perasaan disebut (*dia takut*) atau ditunjukkan lewat
   tubuh?
2. Rhythm: panjang kalimat tipikal dan kapan berubah. Cek prosa
   manual melaporkan rata-rata, terpanjang, dan sebaran per naskah.
3. Register: tingkat kosakata, kontraksi/singkatan, kata kasar,
   penanda era, dan sapaan/tingkat kesopanan.
4. Figurative language: seberapa sering, dan diambil dari domain
   apa (dunia karakter POV, bukan dunia penulis).
5. Paragraphing: blok panjang atau jeda sering; paragraf satu baris
   untuk dampak atau tidak.
6. What never appears: ketiadaan adalah bagian dari suara.

Tulis bagian Voice dari catatan ini. Bila menyangkut kanon yang
dikunci, tunjukkan ke owner sekali dalam satu pertanyaan yang sudah
dirangkum sebelum drafting lanjut — jangan wawancara berulang.
