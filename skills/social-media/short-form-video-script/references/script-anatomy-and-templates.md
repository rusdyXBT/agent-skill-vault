# Anatomi naskah, pola hook & contoh kerja

> Diadaptasi untuk script agent dari `social-media-skills/skills`, skill
> `short-form-video-script`, commit `f28cef2b7067ec64e79c9d85421c022c06659e03`
> (MIT). Contoh kerja hulu ("Blunt indie founder", "Warm bookkeeping
> studio") **dihapus** dan diganti contoh lane KH dan SH dalam format
> SCENE INTI.

## Format naskah (tiga track + beat, dipetakan ke SCENE INTI)

Tulis setiap naskah sebagai beat yang selaras, bukan prosa. Setiap beat =
**[waktu] · VISUAL/SHOT · ON-SCREEN TEXT · SPOKEN**. Ini memaksa versi
mute ada dan memberi editor rencana yang bisa dieksekusi.

Dalam format INTI, setiap beat menjadi satu SCENE:

```
SCENE n — [lokasi, waktu] (estimasi durasi)
Visual: [prompt gambar siap generate, vertikal 9:16, sebut referensi
  karakter/gaya dari bible lane; lane motion: ilustrasi berlapis +
  gerakan parallax/zoom/pan]
On-screen text: [teks layar yang membawa cerita saat mute]
Narasi: [teks TTS-ready, sesuai WPM lane]
Dialog: [bila ada]
SFX/musik: [...]
```

Jumlah kata ucapan mengikuti tabel WPM lane di `SKILL.md`
(LS 120, KH 125, SH 110, TC/TK/FU 150 kata/menit).

## Pola hook yang menahan (pilih yang cocok)

| Pola | Pakai saat | Bentuk contoh |
| --- | --- | --- |
| Klaim berani | Ada kebenaran yang berlawanan dengan dugaan | "Satu kalimat ini mengubah cara orang mengingat kisah itu." |
| Celah penasaran | Topik luas / butuh suspense | "Kenapa semua orang salah paham soal ini?" |
| Problem-first | Sound-off, masalah terlihat | tunjukkan versi yang salah + teks menamainya |
| Payoff-first | Tutorial/demo | tunjukkan hasil + "ini cuma butuh 12 detik disiapkan" |
| Bernomor | How-to yang mudah dicerna | "3 hal yang memperbaiki video blur" |

Klaim berani cenderung mendorong retensi awal lebih cepat; celah penasaran
membangun suspense. Semua pola tunduk pada aturan INTI: hook harus jujur,
tanpa bait-and-switch, tanpa memelintir kisah/hadits/ayat, tanpa statistik
rekaan.

## Cut-test (setiap baris body harus melakukan satu dari tiga)

Menarik perhatian · mengajar/memajukan · atau menyiapkan payoff. Kalau satu
baris tidak melakukan ketiganya, **potong.** Filler adalah pembunuh retensi
yang sunyi.

## Membaca kurva retensi (diagnosis, lalu perbaiki)

Penurunan 0–2 detik = janji lemah (perbaiki hook/frame pertama) · tebing
tengah video = udara mati/pacing (ketatkan, tambah pattern interrupt) ·
lonjakan akhir = loop berhasil (replikasi).

## Contoh kerja A — Example Lane, hadits 60–90 detik (payoff-first)

0–3 dtk · VISUAL: ilustrasi berlapis kaligrafi sederhana, zoom pelan ·
TEXT: "Satu hadits ini mengubah cara kita meminta" · NARASI: "Ada satu
doa pendek — yang sering kita ucapkan tanpa sadar maknanya."
→ body: 3 beat pendek, teks layar memimpin tiap beat, ganti visual tiap
~3 detik · payoff: makna doa + sumber hadits (kitab + nomor, derajat
sahih/hasan, peringkat A/B) · loop: "dan itu sebabnya kalimat pertama tadi
penting." CTA: "Simpan — amalkan besok pagi."
— tanpa intro, terbaca dalam mute, payoff dibayar, kembali ke atas.
Wajah nabi/tokoh suci tidak ditampilkan: cahaya/dari belakang/narasi.

## Contoh kerja B — Example Lane, part 2–3 menit (problem-first, cliffhanger)

0–3 dtk · VISUAL: lorong gelap, satu pintu terbuka sendiri · TEXT: "Dia
tidak pernah mengetuk dua kali" · NARASI: "Malam ketiga, suara itu
kembali — tapi kali ini dari dalam kamar."
→ body: eskalasi pelan, tiap beat mengubah keadaan, teks layar membawa
ketegangan saat mute · payoff part: sumber suara terungkap sebagian ·
close/loop: "Pintu itu belum tertutup. Besok — bagian terakhir."
CTA: "Ikuti part berikutnya."
— fiksi orisinal, tidak diklaim kisah nyata; cliffhanger di akhir part.

## Jangan pernah

Buka dengan logo/"hai guys"/zoom statis lambat · bait-and-switch hook ·
mengarang statistik untuk menghentikan scroll · memadatkan satu ide besar
ke dalam satu short · mengklaim editor menambahkan native trending audio
(editor yang menambahkan di aplikasi) · melewatkan AI-disclosure pada
suara/visual AI · memperlakukan saran trending-sound sebagai terverifikasi
(editor yang mengecek di aplikasi) · memelintir kisah/hadits/ayat demi
clickbait · mengarang ayat/hadits/kutipan · menampilkan wajah nabi/tokoh
suci (LS/KH).
