# Character Template (script agent)

Pakai template ini saat membuat entri karakter baru — di bible lane
(karakter tetap lane) atau di bagian karakter dalam naskah (karakter khusus
satu naskah/seri).

```yaml
---
name: "{Nama Lengkap}"
role: {protagonist|antagonist|supporting|minor|narrator|deuteragonist}
status: {alive|deceased|unknown|missing|cut}
# born: {YYYY-MM-DD atau YYYY}  (opsional; tanggal atau tahun dalam kalender cerita bila ada)
# died-in: {part-NN}  (hanya karakter deceased)
aliases:
  - "{Alias 1}"
pronunciation: "{opsional, mis. SEER-sha}"
voice-words:
  - "{kata atau frasa yang sering dipakai}"
voice-avoid:
  - "{kata yang tidak akan pernah diucapkan}"
relationships:
  - character: {karakter-lain-kebab}
    type: {tipe-relasi}
locations:
  - {lokasi-kebab}
tags:
  - {tag-1}
  - {tag-2}
arc: {tema-arc-karakter}
arc-type: {change-positive|change-negative|flat}
lie: "{Keyakinan salah yang dipegang karakter}"
truth: "{Keyakinan yang akan membebaskannya}"
ghost-wound: "{Luka masa lalu yang membuat lie terasa benar}"
---
```

`pronunciation`, `voice-words`, dan `voice-avoid` bersifat opsional.
`died-in` hanya untuk yang sudah meninggal: hapus tanda komentarnya dan isi
nomor part untuk kematian, dan biarkan tidak ada untuk karakter yang hidup.
Field `lie`, `truth`, `ghost-wound`, dan `arc-type` adalah milik skill
`theme-craft`. Set `died-in` (dengan `status: deceased`) saat karakter mati
di dalam cerita, supaya kemunculan di part berikutnya bisa ditandai salah;
biarkan tidak ada untuk karakter yang meninggal sebelum cerita dimulai, dan
cantumkan mereka di `mentions` saja. Kemunculan anumerta dalam flashback,
ingatan, atau rekaman masuk ke `mentions` part/scene, bukan `characters`.
`status: cut` mempertahankan entri karakter yang sudah dihapus dari cerita.

## Adaptasi script agent

- **BELUM DIKUNCI = kosong.** Bila bible lane menandai sifat, desain,
  gaya bicara, atau profil suara sebagai BELUM DIKUNCI, biarkan field
  terkait kosong dan tulis `BELUM DIKUNCI` — jangan diisi karangan.
  Ini berlaku untuk: pencerita/maskot Example Lane; desain, sifat detail,
  gaya bicara, dan suara Toink; desain, sifat detail, dan gaya bicara
  Example Lane.
- **Tokoh suci (LS/KH):** bagian Appearance TIDAK BOLEH mendeskripsikan
  wajah nabi/tokoh suci. Tulis di prompt scene: cahaya, dari belakang,
  atau narasi. Jangan mengarang dialog mereka sebagai kutipan; parafase
  narator boleh, kutipan langsung wajib bersumber (surah+nomor ayat /
  perawi+kitab+nomor hadits sahih/hasan, sumber A/B).
- **Lane motion (KH/SH/FU):** tidak ada karakter tetap; field
  `voice-words` / `voice-avoid` tidak dipakai. "Charon", "Enceladus",
  dan "Puck" adalah nama suara TTS, bukan karakter — jangan dibuatkan
  template karakter untuk mereka.
- `chapter-NN` hulu dibaca sebagai `part-NN` naskah script agent.

## Appearance

Deskripsi fisik: bentuk tubuh, tinggi, ciri pembeda, pakaian khas, cara
membawa diri. (Larangan wajah tokoh suci di atas tetap berlaku.)

## Personality & Traits

Sifat inti, temperamen, kebiasaan, kebiasaan khas. Apa yang membuatnya
mudah diingat dalam sebuah scene.

## Backstory

Peristiwa penting yang membentuknya. Hanya yang relevan dengan cerita.

## Motivations & Goals

Apa yang menggerakkannya. Apa yang ia inginkan (tujuan eksternal) dan apa
yang ia butuhkan (tujuan internal). Bagaimana keduanya bertentangan.

## Location References

Tempat-tempat penting yang terikat dengan karakter ini. Jaga daftar ini
tetap sinkron dengan `notable-characters` di file lokasi.

## Voice & Speech Patterns

Cara ia bicara: tingkat kosakata, panjang kalimat, tic verbal, dialek,
nada. Sertakan 2–3 contoh dialog yang menangkap suaranya — hanya bila
gaya bicara itu sudah dikunci di bible lane.

Contoh:

> "I didn't come here to make friends. I came here because someone has to clean up this mess."

## Character Arc

- **Starting state:** Keadaan awal secara emosional/psikologis
- **Key turning points:** Apa yang mengubahnya
- **Ending state:** Keadaan akhirnya (atau proyeksi akhir)

Panduan arc-type (set `arc-type` di frontmatter; framing lie/truth
mengikuti aliran Weiland):

- **Change-positive:** Arc klasik. Karakter bergerak dari lie ke truth —
  tiap titik balik meretakkan lie sedikit lagi sampai klimaks memaksa
  pilihan antara keyakinan lama dan keyakinan baru. `ghost-wound` adalah
  peristiwa masa lalu yang membuat lie terasa benar; rujuklah setiap kali
  lie muncul kembali.
- **Change-negative:** Arc tragis. Karakter berpegang pada lie dan
  menggandakannya di tiap titik balik. Lacak spiralnya: tiap penolakan
  terhadap truth merugikan lebih besar dari sebelumnya, sampai lie menang
  dan akhirnya lebih buruk dari awal.
- **Flat (steadfast):** Karakter sudah memegang truth dan tidak perlu
  berubah. Jangan beri beat pertumbuhan — tulis ujian keteguhan
  (tests-of-steadfastness): momen ketika memegang truth merugikan dirinya,
  dan ia tetap memegangnya. Arc-nya diukur dari bagaimana ia mengubah
  dunia di sekitarnya, bukan dari bagaimana ia berubah.

## Antagonist Design

File antagonis memakai template yang sama — set `role: antagonist` dan
beri kedalaman yang sama dengan protagonis. Lawan yang layak:

- **Percaya dirinya benar.** Antagonis bertindak dari logikanya, nilainya,
  dan lukanya sendiri — bukan dari keinginan menjadi jahat. Bila kamu
  tidak bisa menulis pembelaannya, ia penjahat karton.
- **Lebih kuat dalam satu dimensi.** Sumber daya, skill, pengetahuan,
  posisi, keyakinan — protagonis harus tumbuh atau berpikir lebih cerdas
  untuk menang. Lawan yang lebih lemah dari hero tidak menghasilkan
  ketegangan.
- **Mengemukakan counter-premise.** Antagonis mewujudkan nilai yang
  berlawanan dengan cerita. Arc-nya adalah cermin gelap dari arc
  protagonis.
- **Bisa memikul cerita.** Rancang rencananya seolah ia protagonis dari
  plotnya sendiri: tujuan, rencana, eskalasi, apa yang dirugikan oleh
  gangguan protagonis. Bila perlawanannya runtuh tanpa keterlibatan hero,
  ia pasif — tulis ulang.

Bila antagonis sebenarnya adalah sebuah sistem, budaya, atau institusi,
personifikasikan: beri kekuatan itu sebuah wajah — orang spesifik yang
mewujudkan dan menegakkannya. Pembaca berdebat dengan seseorang, bukan
dengan abstraksi.

## Timeline

Peristiwa hidup penting dalam urutan kronologis:

| When | Event | Relevance |
|------|-------|-----------|
| | | |
