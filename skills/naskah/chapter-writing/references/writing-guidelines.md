# Writing Guidelines — Panduan Prosa Cepat (adaptasi script agent)

Referensi cepat untuk menulis part naskah video pendek Bahasa Indonesia.
Untuk pembahasan dalam — unit Scene/Sequel, subteks dialog,
diferensiasi suara, deep POV — pakai skill `scene-craft`. Untuk pass
prosa penuh sebelum LULUS-QC, pakai skill `line-editing`.

## Show, Don't Tell (untuk naskah video)

- Narasi menjelaskan apa yang terlihat/didengar, bukan menyimpulkan
  perasaan tokoh ("Ia menunduk, suaranya pelan" — bukan "Ia sedih").
- Visual prompt scene harus bisa digambar: lokasi, posisi tokoh, aksi,
  cahaya — bukan ringkasan suasana.

## POV

- Satu POV per scene; bila POV berpindah, ganti scene.
- Narator tahu hanya yang boleh diketahui penonton di titik itu.
  Fakta dari part berikutnya tidak boleh bocor — bukan di dialog, bukan
  di narasi, bukan sebagai petunjuk.
- Pengetahuan karakter: tokoh hanya tahu fakta yang "dipelajari" di part
  yang tidak sesudah part ini.

## Dialog

- Dialog terdengar seperti orang bicara: kalimat pendek, Bahasa
  Indonesia sederhana, bukan bahasa buku.
- Tiap pembicara punya suara sendiri (lihat kartu karakter di bible
  lane: `voice-words` dipakai, `voice-avoid` dihindari).
- Subteks: yang tidak diucapkan sering lebih penting dari yang
  diucapkan; jangan menjelaskan maksud dialog di narasi sesudahnya.
- Jangan mengarang dialog nabi/sahabat seolah kutipan asli. Parafrase
  narator boleh; kutipan langsung wajib ada sumber (INTI).

## Pacing

- Hook 3 detik pertama: pertanyaan/kejadian paling kuat, bukan
  pembukaan datar.
- Open loop di tengah part, dibayar di akhir.
- Akhir part SH/seri: cliffhanger atau pertanyaan yang memaksa penonton
  menunggu part berikutnya.
- Satu part = satu peristiwa/klimaks kecil. Jangan memadatkan kisah
  penuh ke satu part bila durasi tidak muat — pecah jadi beberapa part.
- Deretan `outcome: yes` beruntun terasa datar; selingi `no`, `yes-but`,
  `no-and`.

## TTS-Ready

- Tulis seperti diucapkan: angka, singkatan, satuan, istilah Arab
  ditulis cara baca ("Rp" → "rupiah", "%" → "persen", "km" →
  "kilometer", tahun dieja).
- Kalimat pendek; jeda alami antar kalimat. Hindari kalimat bertingkat
  yang susah dibaca suara.
- Di teks layar ejaan baku konsisten; satu ejaan untuk satu istilah,
  arti singkat saat pertama muncul.
- Transliterasi Arab konsisten + arti singkat pertama kali muncul;
  jangan campur ejaan (lihat `transliterasi-arab.md` di
  `~/workspace/agent-naskah/`).

## Kontinuitas

- Cek sebelum menandai part selesai: karakter mati tidak muncul lagi,
  janji tidak dibayar sebelum ditanam, status karakter konsisten dengan
  part sebelumnya, lokasi dan waktu scene masuk akal.
- Setiap setup yang ditanam/dibayar dicatat di `CATATAN KONTINUITAS` +
  bible lane dengan nomor part.
