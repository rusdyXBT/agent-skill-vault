## Controlling Idea (Ide Pengendali)

Robert McKee dalam *Story* membingkai tema cerita sebagai **controlling
idea**: sebuah nilai ditambah penyebabnya, dinyatakan dalam satu kalimat
— mis. "Keadilan menang karena sang pahlawan lebih cerdik daripada para
penjahat" (parafrasa konsep, bukan kutipan McKee). Kata-kata tema
("keadilan", "penebusan") tidak bisa memandu keputusan scene; controlling
idea bisa, karena ia menyebut nilai yang dipertaruhkan sekaligus apa yang
menyebabkan nilai itu menang atau kalah.

## Kalimatnya

Controlling idea berbentuk:

> **{Nilai} {menang | kalah} karena {penyebab}.**

- **Nilai** — nilai moral inti cerita, dirumuskan sebagai kontinum
  dengan kutub positif dan negatif: keadilan/ketidakadilan, cinta/benci,
  keberanian/kepengecutan, kejujuran/kebohongan.
- **Menang atau kalah** — vonis ending. Ending positif berargumen nilai
  itu menang; ending negatif berargumen nilai itu kalah (atau nilai lawan
  yang menang).
- **Penyebab** — tindakan atau kualitas protagonis yang *menghasilkan*
  vonis itu. Inilah yang membuat ide ini bisa dipakai: tiap scene bisa
  dicek apakah protagonis bergerak menuju atau menjauhi penyebab itu.

Contoh (konstruksi asli dalam bentuk ini, bukan kutipan):

- "Belas kasih menang atas dendam karena protagonis menolak pukulan
  mematikan."
- "Kejujuran kalah karena protagonis melindungi kebohongan yang
  membuatnya aman."

## Counter-premis

Catat **counter-premis** di samping premis: klaim lawan dari antagonis
(atau dari dunia cerita), dalam bentuk nilai+penyebab yang sama:

- Counter-premis: "Dendam menang karena dunia menghukum belas kasih."

Counter-premis adalah apa yang diyakini dan dijalankan antagonis (lihat
`antagonist-design.md`). Klimaks mempertandingkan kedua premis dan
memberi vonis — vonis itu adalah kutub "menang/kalah" dari controlling
idea.

## Workflow working-premise

Pendapat para perajin cerita memang terbelah soal merencanakan tema di
awal (King memperingatkan agar tidak berangkat dari tema; McKee dan
Truby merencanakannya). Sikap repo ini: pakai **working premise** yang
bisa direvisi.

1. **Rencanakan:** saat memulai naskah (atau saat mengambil naskah yang
   sudah ada), draf working premise dan counter-premis. Simpan di header
   naskah + bible lane:
   ```
   PREMIS: "{Nilai} menang karena {penyebab}."
   COUNTER-PREMIS: "{Nilai lawan} menang karena {penyebab lawan}."
   ```
   Bila owner menolak merencanakan tema, catat `PREMIS: tbd-discovery`
   dan biarkan audit revisi (lihat `theme-audit.md`) membangunnya dari
   apa yang benar-benar diperjuangkan draf.
2. **Pakai saat menulis draf:** premis menjawab pertanyaan level scene —
   "pilihan mana yang menguji nilai?" Scene yang tidak pernah menyentuh
   kontinum nilai secara struktural hanyalah dekorasi; tandai untuk
   sequel scene-craft (sequel adalah tempat lie karakter berhadapan
   dengan nilai).
3. **Audit saat revisi:** jalankan `theme-audit.md`. Working premise
   tidak sakral — bila draf memperjuangkan sesuatu yang lebih benar,
   tulis ulang premisnya agar cocok dengan draf, lalu revisi ending
   supaya *menyampaikan* vonis itu dengan bersih.

## Cek kualitas premis

- Satu kalimat, dengan nilai yang disebut dan penyebab yang disebut.
- Penyebabnya adalah sesuatu yang *dilakukan protagonis*, bukan sesuatu
  yang terjadi padanya.
- Counter-premis adalah keyakinan yang sungguh bisa dipegang seseorang
  (tes: bisakah kamu membayangkan antagonis membelanya?).
- Klimaks bisa secara masuk akal mempertandingkan kedua premis dan
  memilih pemenang.

## Catatan script agent

- Premis naskah pendek (1 part) harus muat dalam penutup: hikmah atau
  punchline 1 kalimat di akhir adalah vonis premis yang disampaikan
  lewat cerita. Bila hikmah penutup tidak cocok dengan `PREMIS`, salah
  satu dari keduanya yang salah — perbaiki, jangan tempel keduanya.
- Lane LS/KH: nilai premis boleh berakar pada sumber Islami (mis.
  sabar, amanah, kejujuran), tapi rumusan premisnya tetap kalimat
  cerita, bukan kutipan ayat/hadits. Kutipan sumber hanya dipakai di
  tempatnya sesuai aturan INTI (ayat sebut surah+nomor, hadits
  sahih/hasan + kitab+nomor+derajat).
- Lane TC/TK: nilai premis ringan dan dekat dengan keseharian (sikap
  baik, kejujuran, sabar). Jangan jadikan premis sebagai ceramah.
