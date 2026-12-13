## Lie, Truth, Ghost Wound, dan Tipe Arc

Mesin perencana di balik arc karakter: keyakinan palsu yang menggerakkan
karakter, kebenaran yang menyelesaikannya, luka yang menanam kebohongan
itu, dan salah satu dari tiga tipe arc kanonis yang diikuti karakter.

## Lie dan truth

- **Lie** adalah keyakinan palsu karakter tentang dirinya, orang lain,
  atau dunia — mis. "Mempercayai orang lain membuatmu terbunuh," "Aku
  hanya berharga saat menang," "Cinta itu kendali." Lie menghasilkan:
  - **Flaw (cacat):** perilaku yang dihasilkan lie (menarik diri,
    kejam, mengendalikan).
  - **Fear (ketakutan):** apa yang menurut lie akan terjadi bila
    karakter bertindak berbeda.
  - **Want (keinginan):** tujuan eksternal yang dikejar karakter
    *karena* lie (hal salah yang mereka kira akan memperbaiki hidupnya).
- **Truth** adalah keyakinan yang menggantikan lie — mis. "Kepercayaan
  adalah risiko yang layak diambil." Truth menghasilkan **need**
  karakter: perubahan internal yang sebenarnya dituntut cerita.
- **Ghost wound** adalah peristiwa backstory yang menanam lie — betrayal,
  kehilangan, atau kegagalan formatif. Satu scene spesifik, bukan masa
  kecil yang samar. Catat secara konkret: siapa, apa yang terjadi, apa
  yang disimpulkan karakter.

## Tipe arc

Template karakter ("starting state → turning points → ending state")
mengasumsikan positive change arc. Ada tiga tipe kanonis; catat mana yang
diikuti tiap karakter penting, karena tipe arc menentukan apa yang harus
dimuat turning point-nya.

**`change-positive`** — karakter mulai dengan meyakini lie dan berakhir
dengan meyakini truth. Turning point-nya adalah momen-momen saat lie
merugikan mereka, krisis saat lie gagal total, dan klimaks saat mereka
bertindak berdasarkan truth. Ini default; bila ragu, pakai ini.

**`change-negative`** — karakter berpegang pada lie dan lie itu
menghancurkan mereka (atau membuat mereka merosot). Turning point:
kesempatan memilih truth, yang tiap kali ditolak; kemenangan-kemenangan
lie yang makin gelap; klimaks saat mereka menggandakan lie dan membayar
harga penuh. Negative arc tetap butuh truth yang terlihat jelas —
pembaca harus melihat pintu yang ditolak karakter itu.

**`flat`** — karakter sudah memegang truth; *dunialah* yang berubah di
sekeliling mereka. Turning point adalah **ujian keteguhan**, bukan beat
pertumbuhan: tekanan untuk meninggalkan truth, godaan mengadopsi lie,
harga yang dibayar karena bertahan. Klimaks membuktikan truth lewat
penolakan karakter untuk patah, dan dunia (atau tokoh pendukung) berubah
sebagai respons. Flat arc tanpa ujian yang makin berat terasa statis —
tiap ujian harus lebih mahal dari sebelumnya.

## Field frontmatter

Template karakter (skill character-management) membawa field-field ini —
isi untuk karakter penting:

`arc-type` adalah `change-positive`, `change-negative`, atau `flat`.
Simpan pilihannya sebagai nilai saja. Komentar inline `#` tersimpan
sebagai bagian dari skalar.

```
arc-type: change-positive
lie: "{Keyakinan palsu}"
truth: "{Keyakinan yang menyelesaikannya}"
ghost-wound: "{Peristiwa backstory spesifik yang menanam lie}"
```

Protagonis wajib punya keempat field. Tokoh pendukung mendapatkannya
bila arc mereka bersinggungan dengan tema; tokoh kecil tidak perlu.

## Panduan untuk turning point

Saat menulis draf atau merevisi turning point karakter, cek terhadap
tipe arc:

- `change-positive`: apakah tiap turning point membuat lie makin mahal?
  Apakah klimaks menuntut bertindak berdasarkan truth dengan harga
  nyata?
- `change-negative`: apakah truth terlihat dan terjangkau di tiap
  turning point? Apakah karakter *memilih* lie tiap kali (bukan sekadar
  gagal melihat truth)?
- `flat`: apakah tiap turning point ujian yang sungguhan — mungkinkah
  karakter patah? Apakah ujian makin berat? Apakah seseorang atau
  sesuatu berubah *karena* mereka bertahan?

## Catatan script agent

- Di script agent, field-field ini dicatat di entri karakter bible lane,
  bukan di file karakter terpisah.
- **Tokoh suci dikecualikan:** jangan beri lie, truth karangan, atau
  ghost-wound karangan kepada nabi/sahabat/tokoh suci (lane LS/KH).
  Mesin lie/truth hanya untuk tokoh fiktif. Untuk tokoh historis, ikuti
  sumber — jangan mengarang dialog atau backstory seolah kutipan asli.
- Lane SH (horor): `change-negative` adalah tipe arc yang alami untuk
  tokoh yang menolak peringatan dan membayar harganya; pastikan truth
  tetap terlihat (mis. jalan keluar yang ditolak) supaya ending terasa
  adil, bukan sekadar jumpscare.
- Lane TK/TC: lie sebaiknya ringan dan dekat keseharian (mis. "curang
  itu pintar", "minta maaf itu kalah") supaya truth-nya bisa
  disampaikan dalam 1 kalimat penutup tanpa ceramah.
