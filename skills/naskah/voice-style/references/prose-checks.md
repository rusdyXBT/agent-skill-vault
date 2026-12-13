# Prose Checks — Cek Prosa Manual (script agent)

Cek prosa manual menghitung; ia tidak pernah menilai. Setiap cek di
bawah menjelaskan apa yang dihitung, kapan menjadi peringatan, dan
kapan teks dipertahankan saja. Judul, komentar HTML, dan garis
pemisah scene diabaikan. Hanya prosa naskah yang dibaca. Semua
temuan bersifat anjuran — bukan perintah. **Tanpa story CLI:**
tidak ada `story prose`, `story voices`, `story validate`, atau
`story rename`; semua cek dilakukan dengan membaca.

| Check | Dihitung | Peringatan bila |
|-------|----------|----------|
| Ejaan yang dihindari | Setiap bentuk `avoid` di `preferred` lembar gaya, di mana pun di prosa | Ada kemunculan |
| Kata filter | *merasa, melihat, mendengar, memperhatikan, menyadari, bertanya-tanya, tampak, menonton, tahu, memutuskan, berpikir, merasakan* dalam narasi (padanan Indonesia dari filter words Inggris; sesuaikan dengan daftar lane bila ada) | Lebih dari 10 per 1.000 kata narasi, bila naskah sudah punya 300 kata narasi |
| Adverb | Kata dengan *secara* / *dengan ...-nya* / *dengan perlahan* yang mengiringi kata kerja dalam narasi (padanan Indonesia dari adverb *-ly*; kata seperti *hanya*, *baru* bukan adverb dan tidak dihitung) | Lebih dari 12 per 1.000 kata narasi, bila naskah sudah punya 300 kata narasi |
| Said-bookisms | Tag seperti *bentak, desis, balas, seru, cibir* dalam tiga kata pertama sesudah tanda petik tutup | Lebih dari 2 dalam satu naskah |
| Tag polos | *kata, tanya, jawab* sesudah tanda petik tutup | Tidak pernah; hanya konteks |
| Gema (echoes) | Kata 5+ huruf yang berulang dalam 30 kata, mengabaikan kata fungsi umum dan nama karakter | Tidak pernah; didaftar untuk dibaca ulang |
| Ritme kalimat | Kata per kalimat: rata-rata, terpanjang, dan sebaran (simpangan baku) | Sebaran di bawah 5 kata pada 20 kalimat atau lebih |
| Watch words | Setiap entri `watch-words` | Tidak pernah; jumlahnya didaftar |
| Frasa berulang | Urutan 4 kata di dalam satu kalimat, di seluruh naskah lane, yang tidak semuanya kata fungsi | Tidak pernah; 10 teratas dengan 3+ pemakaian didaftar |
| Nama mirip | Nama depan karakter yang sama, berbagi tiga huruf pertama, atau berbeda satu-dua edit | Ada pasangan |

## Bahasa lain

Bahasa script agent selalu `id`. Daftar kata Inggris (filter words,
adverb *-ly*, said-bookisms) TIDAK dipakai untuk naskah Indonesia —
pakai padanan di tabel atas. Bila sebuah cek dilewati karena bahasa,
lakukan cek itu dengan membaca, mencari efek yang sama dalam bahasa
Indonesia (kata kerja persepsi yang mengumumkan alih-alih
menunjukkan, adverb yang menopang kata kerja lemah, tag yang memberi
tahu penonton bagaimana mendengar satu baris). Bila owner meminta
cek yang dilewati dijalankan, atau daftar kata diubah (kata kerja
yang dipakai lane sebagai tag polos, said-bookism khas daerah),
tanyakan kata-katanya, lalu tambahkan ke lembar gaya lane di bawah
`add-words` atau `replace-words` sebagai entri
`- list-name: word, word`. Jangan pernah mengisi daftar dari
terjemahan daftar Inggris: tanyakan kata bahasa Indonesianya sendiri.

- Jangan pernah memakai `watch-words` sebagai pengganti cek yang
  hilang. Pakai `watch-words` untuk tic khas lane ini.
- Ejaan yang dihindari, watch words, ritme kalimat, dan nama mirip
  tidak bergantung pada daftar kata.

## Batas (limits)

Batas filter-word, adverb, dan said-bookism di atas adalah default
anjuran. Untuk mengubahnya bagi satu lane, catat di bible lane
(bagian lembar gaya) — bukan lewat flag CLI, karena story CLI tidak
dipakai. Entri severity yang menaikkan peringatan menjadi error tidak
ada di script agent; keputusan akhir selalu di tangan penulis +
owner, bukan angka.

## Terhadap sampel penulis (naskah JADI)

Dengan `samples` di lembar gaya (minimal 2.000 kata narasi), batas
filter-word dan adverb diambil dari prosa sampel itu sendiri, dan
lima drift tambahan diperiksa ke dua arah. Satu naskah butuh 300 kata
narasi sebelum dibandingkan.

| Drift | Peringatan bila naskah lebih jauh dari sampel sebesar |
|-------|-------------------------------------------------------------|
| Panjang kalimat | 30% dari rata-rata panjang kalimat sampel (10+ kalimat) |
| Panjang paragraf | 50% dari rata-rata panjang paragraf sampel |
| Porsi dialog | 20 poin persentase dari porsi dialog sampel |
| Filter-word | Setengah laju filter-word sampel, minimal 3 per 1.000 |
| Adverb | Setengah laju adverb sampel, minimal 3 per 1.000 |

Laporan juga mendaftar 20 kata khas sampel (kata isi yang paling
sering dipakai) dan berapa banyak yang dipakai tiap naskah. Naskah
yang memakai sedikit kata khas mungkin drift kosakatanya, atau
mungkin membahas hal baru. Baca dulu sebelum memutuskan.

## Responding

- **Kata filter** menjauhkan penonton dari karakter POV: *Dia
  melihat pintu terbuka* menjadi *Pintu terbuka*. Pertahankan bila
  tindakan mempersepsi itu sendiri yang penting (*Dia tidak mendengar
  apa-apa — dan itu yang salah*).
- **Adverb** sering menopang kata kerja lemah: *berjalan dengan
  perlahan* menjadi *menyeret langkah*. Pertahankan adverb yang
  mengubah makna, bukan yang hanya mengintensifkan.
- **Said-bookisms** memberi tahu penonton bagaimana mendengar baris
  yang seharusnya dibawa dialognya sendiri. Pakai *kata* atau action
  beat. Sebagian lane memakai palet tag lebih lebar dengan sengaja
  (komedi TC/TK); catat itu di lembar gaya dan tambahkan tagnya ke
  `allow-words`.
- **Gema** boleh bila pengulangannya disengaja (anafora, motif).
  Selain itu variasikan atau potong.
- **Ritme seragam** adalah penanda umum prosa hasil draft mesin atau
  penulis lelah. Pecah rangkaian kalimat serupa dengan fragmen atau
  kalimat panjang kumulatif di mana momennya meminta.
- **Frasa berulang** menunjukkan tic penulis lintas naskah (*menarik
  napas dalam*, *di ujung*). Tambahkan tic nyata ke `watch-words`
  supaya setiap cek berikutnya menghitungnya.
- **Nama mirip** menghabiskan perhatian penonton. Ganti nama karakter
  yang kurang mapan, dengan persetujuan owner — tanyakan sekali
  dalam satu pertanyaan yang sudah dirangkum. Perbarui juga teks
  naskah yang memakai nama lama, bukan hanya referensinya, dan cek
  ledger + bible lane supaya tidak bentrok dengan nama yang sudah
  dipakai lane lain.
