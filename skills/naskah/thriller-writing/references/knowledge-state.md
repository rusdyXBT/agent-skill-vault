# Sistem Pelacakan Status Pengetahuan

> Adaptasi ringkas Bahasa Indonesia dari `references/knowledge-state.md`
> hulu (pajama-studio/thriller, MIT). Merujuk Dynamic Epistemic Logic (Eger,
> AIIDE 2020), pelacakan pengetahuan tokoh (NovelGenerator), dan model dua
> pembaca (Wagner et al.). Skala novel hulu diubah ke scene/part naskah pendek.

## Mengapa Status Pengetahuan Adalah Inti Misteri

```
Misteri = pengelolaan asimetri informasi.

Semua teknik misteri pada hakikatnya memanipulasi "siapa tahu apa":
  - petunjuk   = saluran agar penonton memperoleh informasi
  - red herring = agar penonton memperoleh informasi yang salah
  - suspense   = penonton tahu, tokoh tidak tahu (Hitchcock)
  - kaget      = penonton dan tokoh tahu bersamaan
  - balik      = yang dikira penonton tahu ternyata runtuh

Karena itu: melacak status pengetahuan secara tepat adalah infrastruktur
dasar penulisan misteri tingkat profesional.
```

## Model Empat Lapis Status Pengetahuan

### Lapis 1: Lapis fakta (ground truth)
Kebenaran lengkap yang diketahui penulis. Daftar fakta (diselesaikan di
tahap `/trick`): F01 siapa pelakunya; F02 motif kejahatan; F03 cara
kejahatan; F04 waktu kejahatan; F05 bukti fisik kunci; dst. Semua lapis lain
adalah himpunan bagian atau versi terdistorsi dari lapis fakta.

### Lapis 2: Lapis pengetahuan tokoh
Apa yang diketahui tiap tokoh pada tiap titik waktu. Matriks pengetahuan
(diperbarui per scene):

| Fakta | Tokoh A | Tokoh B | Tokoh C | Tokoh D |
|---|---|---|---|---|
| F01 | ✗ | ✗ | curiga | ✗ | ← scene 1
| F01 | ✗ | curiga | curiga | ✗ | ← scene 4
| F01 | menghadapi | yakin | ✗ | ✗ | ← scene 8

Sistem penanda: ✗ = tidak tahu; curiga = punya firasat tapi tanpa bukti;
sebagian = tahu sebagian fakta; salah paham = memegang info yang salah;
yakin = tahu dan pasti; menghadapi = tahu tapi menyangkal.

### Lapis 3: Lapis pengetahuan penonton
Apa yang seharusnya diketahui/diduga/salah sangka/tidak diketahui penonton di
akhir tiap scene. Tabel pengetahuan penonton:

| Scene | Penonton pasti tahu | Penonton menduga | Penonton salah sangka | Penonton tak tahu |
|---|---|---|---|---|
| 1 | ada yang dibuntuti | tokoh X mencurigakan | narator bisa dipercaya | identitas asli narator |
| 4 | tokoh X tak bersalah | tokoh Y mencurigakan | narator bisa dipercaya | identitas asli narator |
| 7 | sosok di CCTV mirip narator | narator bermasalah | — | kebenaran utuh |

### Lapis 4: Lapis narasi
Apa yang dipilih narator untuk diceritakan ke penonton (≠ lapis pengetahuan
penonton, karena penonton bisa menyimpulkan hal yang tidak dikatakan narator
secara eksplisit). Tabel kontrol narasi: fakta | apakah narator menyebutnya |
cara menyebut | apakah penonton bisa menyimpulkannya. Contoh: waktu kosong
narator — disebut tapi diremehkan ("aku susah tidur"); lumpur di sepatu —
disebut tapi dijelaskan sendiri ("mungkin keinjak siang tadi"); hoodie abu-abu
— disebut tapi tak ditekankan, tercampur dalam deskripsi scene.

## Enam Operasi Status Pengetahuan

| Operasi | Definisi | Efek misteri |
|---|---|---|
| Ungkap (reveal) | tokoh/penonton memperoleh fakta baru | mendorong penyelidikan |
| Sembunyikan (conceal) | tokoh/penonton dicegah memperoleh fakta | menjaga teka-teki |
| Sesatkan (mislead) | tokoh/penonton memperoleh info salah | menciptakan red herring |
| Koreksi (correct) | membalik info salah sebelumnya | melarutkan red herring |
| Tafsir ulang (reinterpret) | info yang sudah diketahui mendapat makna baru | balik/titik tengah |
| Konfirmasi (confirm) | memverifikasi dugaan sebelumnya sebagai benar | kepuasan |

## Kerangka Narasi Bersaing (John Truby)

Dalam misteri profesional, detektif dan pelaku bersaing memperebutkan
"versi realitas mana yang diterima":
- Narasi pelaku: versi penyamaran dari fakta F01–F05 ("bukan begitu kejadiannya").
- Narasi detektif: membangun ulang fakta dari serpihan ("pasti begini kejadiannya").
- Narasi penonton: terombang-ambing di antara dua versi ("yang mana yang benar?").

Tiap scene adalah adu tiga narasi itu. Konflik inti scene bukan sekadar "apa
yang terjadi", melainkan "versi siapa yang lebih meyakinkan". Saat merancang
tiap scene, tanyakan: scene ini memperkuat atau melemahkan narasi pelaku?
Memperkuat atau melemahkan narasi detektif? Penonton saat ini lebih cenderung
percaya siapa?

## Verifikasi Keadilan Dua Penonton (Wagner et al., 2025)

Misteri yang baik harus berlaku sekaligus untuk dua "penonton teoretis":

**Penonton A (naif):** membaca berurutan; tidak meninjau ulang; akan
disesatkan red herring; saat ungkap harus terkejut. Verifikasi: penonton A
tidak boleh menebak kebenaran sebelum pengungkapan.
**Penonton B (detektif):** membaca tiap detail dengan teliti; meninjau ulang;
meragukan red herring; saat ungkap harus merasa "seharusnya aku sudah tahu".
Verifikasi: penonton B harus bisa menyimpulkan kebenaran dari petunjuk.

Keadilan = kejutan penonton A + "ternyata!" penonton B.
Cara verifikasi: (1) baca dengan kacamata A — apakah tersesat? Apakah ungkap
mengejutkan? (2) baca dengan kacamata B — apakah petunjuk terlihat? Apakah
rantai logika lengkap? (3) A tidak terkejut → penyesatan kurang. (4) B tak
bisa menyimpulkan → petunjuk kurang. (5) Keduanya terpenuhi = adil.

## Status Pengetahuan & Desain Scene

Checklist per scene:
- Saat masuk scene: detektif tahu apa? Pelaku tahu apa? Penonton tahu apa?
  Tokoh lain tahu apa?
- Operasi pengetahuan inti scene: ungkap ___ ke ___; sembunyikan ___ dari
  ___; sesatkan ___ agar mengira ___; tafsir ulang ___ sehingga maknanya
  berubah dari ___ menjadi ___.
- Saat keluar scene: detektif tahu apa (apa yang berubah)? Pelaku tahu apa
  (ia tahu detektif tahu apa)? Penonton tahu apa (lebih banyak atau lebih
  sedikit dari detektif)?
- Pemeriksaan inti: minimal satu status pengetahuan berubah; perubahan itu
  mendorong penyelidikan atau memperdalam teka-teki; narasi pelaku dan
  narasi detektif minimal satu di antaranya diperkuat atau dilemahkan.

## Rencana Pelaku = Kerangka Alur (James Frey, "Mesin Penjahat")

Desain alur misteri profesional dimulai dari pelaku:
1. **Rancang rencana lengkap pelaku:** apa yang mau dilakukan pelaku (misi
   gelap)? Rencananya berapa langkah? Tiap langkah dieksekusi bagaimana?
   Hambatan apa yang sudah diantisipasi pelaku? Apa rencana cadangannya?
   - **Logika pemilihan target:** targetnya siapa, mengapa orang-orang
     tertentu ini? Mengapa pelaku beraksi terhadap kelompok, bukan satu per
     satu? Bila ada "orang tak terkait" di tempat kejadian: mengapa pelaku
     menerima/memerlukan mereka hadir? (fungsi yang mungkin: kambing hitam,
     saksi, pencipta panik, penutup identitas.) Bila kehadiran mereka tak
     punya fungsi → pelaku tak akan ambil risiko membawa mereka → rancang
     ulang. Bila pelaku adalah penyelenggara peristiwa berkumpul: mengapa
     tidak hanya mengundang target? Apakah hanya mengundang target akan
     membocorkan niat?
2. **Rancang "jejak" rencana:** tiap langkah meninggalkan jejak apa? Jejak
   mana yang berusaha dihapus pelaku? Jejak mana yang tak disadari pelaku?
   → Jejak-jejak ini = petunjuk.
3. **Rancang cara detektif menemukan jejak:** lewat tindakan apa detektif
   menemukan tiap petunjuk? Urutan penemuan bagaimana memengaruhi penalaran
   detektif? → Tindakan penyelidikan detektif = alur.
4. **Rancang reaksi pelaku:** bagaimana pelaku tahu detektif sedang
   menyelidiki? Bagaimana pelaku melawan (menghancurkan bukti / membuat
   kekacauan / mengancam / kejahatan baru)? → Perlawanan pelaku = eskalasi
   konflik.

Rumus: rencana pelaku + jejak + penemuan detektif + perlawanan pelaku = alur.
