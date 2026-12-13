# Template Scene (Scene Template — adaptasi script agent)

Satu blok `SCENE n` di file naskah memakai field berikut. Field ini
adalah catatan kontinuitas per scene; isi yang tidak relevan boleh
dikosongkan dengan `-`.

```
SCENE n — [lokasi, waktu] (estimasi durasi mm:ss)
Judul scene: <maks 60 karakter>
POV: <narator / nama karakter>
Lokasi: <dari bible lane>
Karakter tampil: <nama — nama>
Karakter disebut: <nama yang hanya disebut, bukan tampil>
Arc dimajukan: <id arc — plot point>
Tanggal cerita: <YYYY-MM-DD atau "tidak bertanggal" — scene tanpa tanggal mematikan cek jam/timeline; isi bila arc membutuhkannya>
Waktu: <HH:MM atau dawn/morning/midday/afternoon/evening/night>
Perjalanan: <jam perjalanan sejak scene sebelumnya, bila ada; 0 bila tidak>
Perubahan status: <karakter: keadaan baru; objek: pemilik/status baru; pengetahuan: fakta baru + siapa yang tahu + dipelajari di part ini>
Outcome: <yes / no / yes-but / no-and>
Visual: <prompt gambar siap generate, vertikal 9:16, referensi bible>
Narator: "..."
Karakter A: "..."
SFX/musik: <bila perlu>
```

## Aturan

- `outcome` dicatat sesuai yang benar-benar terjadi di halaman, bukan
  yang direncanakan.
- `Perubahan status` dicatat sesudah naskah disimpan, lalu disalin ke
  `CATATAN KONTINUITAS` naskah + bible lane.
- Karakter yang sudah `status: deceased` + `died-in: Part <N>` tidak
  boleh tampil lagi, kecuali kilas balik yang ditandai jelas.
- Bila POV berpindah di tengah part, scene baru wajib menulis POV-nya
  sendiri.
