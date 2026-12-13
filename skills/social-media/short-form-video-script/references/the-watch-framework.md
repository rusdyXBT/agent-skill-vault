# Framework WATCH — naskah yang direkayasa untuk watch-through

> Diadaptasi untuk script agent dari `social-media-skills/skills`, skill
> `short-form-video-script`, commit `f28cef2b7067ec64e79c9d85421c022c06659e03`
> (MIT). Prinsip dipertahankan; durasi total, format SCENE, dan CTA mengikuti
> aturan INTI (lihat "Adaptasi script agent" di `SKILL.md`).

Short-form hidup-mati di **watch-through**, jadi satu-satunya tugas naskah
adalah tidak bisa di-skip. Setiap huruf adalah gerbang; sebagian besar
naskah gagal di W (intro lambat) atau C (payoff tidak menepati janji).

## W — Win the first 3 seconds (Menangkan 3 detik pertama)

~50–60% drop-off terjadi di sini, jadi ini seluruh permainan.

- **Awali dengan frame paling mencolok** (teks overlay / visual dramatis /
  di tengah aksi) — sesuatu yang menarik sudah ada di layar *sebelum* kata
  pertama. Tanpa logo, tanpa "hai guys", tanpa zoom lambat pada gambar statis.
- **Lapisi hook:** visual + teks layar + verbal sekaligus (~3× daya tahan
  dibanding hook satu elemen). Satu kalimat pendek, spesifik, berani/penasaran
  — hasil/angka/kontras, bukan topik samar. Hook harus jujur: janji yang
  diucapkan harus dibayar naskah (lihat larangan bait-and-switch dan
  clickbait di `SKILL.md`).
- **Buat 5 varian hook** atas body yang sama; hook adalah variabel untuk
  *diuji*, bukan keputusan sekali jalan. Rotasi INTI: pola hook sama maks
  2 kali dalam 7 hari per lane; kalimat pertama tidak sama dengan 10 naskah
  terakhir lane itu.

## A — Arc with open loops (Arc dengan loop terbuka)

Struktur = **Hook → Body/eskalasi → Payoff → CTA/loop.** Cara menahan penonton:

- Satu kalimat jembatan membawa rasa penasaran dari hook ke body; buka loop
  sejak awal ("nanti kita kembali ke kenapa ini penting"); beri nomor pada
  poin agar progres terlihat ("langkah 2 dari 3").
- **Ganti visual tiap ~2–4 detik**; jangan tahan satu shot melewati ~3 kalimat
  / ~8 detik tanpa perubahan (pattern interrupt: cut, zoom, B-roll, SFX).
  Dalam format INTI, ini diterjemahkan menjadi SCENE/beat yang berganti
  visual — lane animasi: ganti angle/aksi karakter; lane motion: ganti
  ilustrasi/parallax/zoom/pan.
- **Potong apa pun yang tidak menghasilkan detik berikutnya** — kalau satu
  baris tidak menarik, mengajar, atau memajukan, hapus.

## T — Two tracks, sound-off + sound-on (Dua jalur)

~80% menonton dalam mute, jadi **tulis versi mute dulu.**

- Teks layar/caption membawa cerita sendiri; VO/audio *menambah* saat suara
  menyala. Tiga track (visual, narasi, teks) saling menguatkan, tidak
  bersaing. Dalam format INTI: setiap SCENE wajib punya `On-screen text:`
  yang berdiri sendiri.
- Caption sejak kata pertama, mudah dibaca (tebal, kontras tinggi, potongan
  4–7 kata, zona aman). **Uji potongan dalam mute** — kalau hook tidak
  mendarat tanpa suara, tulis ulang.

## C — Cash the promise (Bayar janjinya)

Payoff adalah *alasan mereka bertahan* — jawaban/reveal/punchline/
transformasi yang **memberikan apa yang dijual hook.** Kalau hook berkata
"3 perubahan yang memperbaiki jangkauan", perubahan ketiga (yang terbaik)
harus mendarat. Over-promising menjatuhkan AVD dan ditekan; janji benar
yang ditepati adalah jalan paling bersih menuju jangkauan. Untuk LS/KH:
"janji" tidak boleh berupa klaim atas ayat/hadits yang tidak dibayar
sumbernya — sumber A/B wajib, ragu = jangan pakai.

## H — Hold the loop, land the CTA (Tahan loop, daratkan CTA)

- **Rekayasa loop:** buat frame/baris terakhir mengalir kembali ke frame 1
  (subtitle melingkar terakhir: "…dan itulah kenapa kalimat pertama tadi
  penting") agar tontonan ulang terasa disengaja — replay melipatgandakan
  distribusi. SH: loop boleh berupa cliffhanger part berikutnya.
- **Satu CTA yang cocok**, ±2 detik, terikat nilai: save ("kamu akan butuh
  ini untuk langkah X"), share, atau follow untuk part berikutnya — bukan
  "like & subscribe" hafalan. Batasan INTI berlaku: CTA tidak boleh
  memelintir kisah/hadits demi clickbait (lihat `SKILL.md`).
- Lalu naskah INTI final → preflight → Telegram topik (team topic) → bot editor
  lane. (Hulu merujuk `reels-script` / `tiktok-script` / `youtube-shorts`
  dan WoopSocial — keduanya TIDAK dipakai di script agent.)
