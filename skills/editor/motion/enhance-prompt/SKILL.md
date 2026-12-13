<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Enhance Prompt

## Aturan script agent

- Aturan AGENT-NASKAH-INTI menang atas skill ini bila bertentangan.
- Pakai skill ini hanya untuk memperbaiki kata-kata prompt visual (`Visual:`) per scene di naskah, bukan untuk generate gambar atau video sendiri.
- Jangan pernah mengubah isi naskah dengan skill ini: narasi, dialog, sumber, peringkat sumber A/B, hook 3 detik, dan estimasi durasi tidak disentuh.
- Jangan pernah menambahkan penggambaran wajah nabi atau tokoh suci ke prompt mana pun; di lane Example Lane dan Example Lane tulis larangan itu secara eksplisit di tiap prompt scene.
- Character bible lane adalah padanan DESIGN.md di skill ini: semua konsistensi karakter, pakaian, gaya visual, dan palet warna diambil dari bible, bukan dikarang baru.
- Skill ini tidak memakai Stitch, tidak butuh Stitch MCP server, dan tidak butuh API key apa pun; abaikan langkah yang mengasumsikan Stitch sebagai alat generate.
- Tulis semua prompt dan balasan dalam bahasa Indonesia sesuai lane.

## Asal skill ini

- Skill ini diadaptasi dari `enhance-prompt` milik Google Labs di repositori `google-labs-code/stitch-skills`, jalur `plugins/stitch-utilities/skills/enhance-prompt/SKILL.md`, lisensi Apache-2.0, commit `953d8f86cb1d19517afc93350e376b56778ee73e` (dibaca 11 Des 2026).
- Perintah `npx skills add` yang disetujui owner terblokir safeguard execution-risk saat probe `--list`, jadi skill ini dipasang manual dari teks SKILL.md yang sudah diaudit, bukan dari hasil clone npx.
- Hasil audit: isi upstream murni instruksi prompt engineering untuk UI Stitch, tanpa kredensial, tanpa perintah shell, tanpa install, tanpa exfiltrasi, dan tanpa instruksi tersembunyi; satu-satunya rujukan luar adalah panduan prompting resmi Stitch.
- Folder `references/` upstream (palet kosakata UI/UX) tidak ikut disalin; tabel kosakata yang dipakai sudah tertanam di SKILL.md ini.

## Kapan memakai skill ini

- Pakai skill ini saat prompt visual sebuah scene masih samar dan perlu dipertajam sebelum naskah dikirim ke editor.
- Pakai skill ini saat hasil generate editor tidak konsisten antar scene dan promptnya perlu diperbaiki.
- Pakai skill ini saat prompt sederhana perlu konsistensi design system, yaitu character bible lane.
- Pakai skill ini saat konsep visual yang samar perlu distrukturkan menjadi prompt yang bisa dieksekusi editor.

## Padanan untuk naskah

- DESIGN.md pada skill asli dipadankan dengan character bible lane (`bible-<lane>.md`).
- Platform pada skill asli dipadankan dengan lane dan format vertikal 9:16.
- Page type pada skill asli dipadankan dengan jenis scene (misalnya establishing shot, close-up reaksi, montase).
- Page structure pada skill asli dipadankan dengan urutan elemen visual di dalam satu scene.
- Warna pada skill asli dipadankan dengan palet dan gaya visual lane.
- File output `next-prompt.md` untuk `stitch-loop` tidak dipakai di workflow script agent.

## Pipeline enhancement

- Ikuti empat langkah di bawah ini untuk memperbaiki prompt visual apa pun.

## Langkah 1: Nilai inputnya

- Periksa apa yang hilang dari prompt visual dengan enam elemen ini.
- Format dan lane: apakah tertulis vertikal 9:16 dan lane-nya; bila hilang, tambahkan dari format naskah.
- Jenis scene: apakah tertulis jenis shot-nya (misalnya establishing shot, close-up, montase); bila hilang, simpulkan dari isi scene.
- Struktur: apakah elemen visual tersusun bernomor atau berurutan; bila belum, buat urutan yang logis.
- Gaya visual: apakah ada kata sifat suasana dan gaya (misalnya hangat, tegang, ceria); bila belum, tambahkan deskriptor yang cocok dengan lane.
- Warna: apakah ada nilai atau peran warna yang spesifik; bila belum, ambil dari character bible atau usulkan.
- Elemen dan karakter: apakah memakai nama komponen dan karakter yang spesifik; bila masih samar, ganti dengan istilah yang tepat dari character bible.

## Langkah 2: Cek character bible

- Cari file character bible lane yang dipakai naskah itu.
- Bila bible ada, baca deskripsi karakter, pakaian, gaya visual, dan palet warnanya, lalu masukkan ke prompt sebagai blok wajib bernama SISTEM VISUAL (WAJIB).
- Bila bible belum dikunci (misalnya maskot atau pencerita Example Lane yang masih BELUM DIKUNCI), jangan mengarang nama atau desainnya; tulis tandanya apa adanya dan pakai deskripsi generik yang aman.
- Bila tidak ada bible sama sekali, akhiri prompt dengan catatan agar character bible dibuat dulu supaya scene berikutnya konsisten.

## Langkah 3: Terapkan enhancement

- Ubah input dengan empat teknik di bawah ini.

## Ganti istilah samar dengan kata kunci spesifik

- Ganti "menu di atas" menjadi "navigation bar dengan logo dan item menu".
- Ganti "tombol" menjadi "tombol call-to-action utama".
- Ganti "daftar item" menjadi "grid kartu" atau "daftar vertikal dengan thumbnail".
- Ganti "formulir" menjadi "formulir dengan kolom berlabel dan tombol kirim".
- Ganti "area gambar" menjadi "hero section dengan gambar lebar penuh".
- Untuk scene naskah, ganti istilah samar yang sama polanya: "orang di pasar" menjadi "Toink, maskot kucing oranye bertopi, berdiri di tengah pasar pagi yang ramai".

## Perkuat suasana

- Tambahkan kata sifat deskriptif untuk mengatur mood.
- "Modern" menjadi "bersih, minimal, dengan whitespace lega".
- "Profesional" menjadi "sophisticated, tepercaya, dengan bayangan halus".
- "Seru" menjadi "vibrant, playful, dengan sudut membulat dan warna berani".
- "Dark mode" menjadi "tema gelap dengan aksen kontras tinggi di atas latar pekat".
- Untuk lane horor, suasana yang diperkuat adalah tegang dan pelan; untuk lane komedi, suasana yang diperkuat adalah ceria dan cepat.

## Strukturkan scene

- Susun konten visual ke dalam bagian bernomor supaya editor membaca hierarkinya, bukan sekadar paragraf prosa.
- Contoh struktur satu scene: 1. Latar dan suasana, 2. Karakter utama dan posenya, 3. Aksi dan ekspresi, 4. Cahaya dan warna, 5. Larangan eksplisit.
- Larangan eksplisit selalu ditulis, termasuk larangan wajah nabi dan tokoh suci tampil di lane Example Lane dan Example Lane.

## Format warna dengan benar

- Tulis setiap warna dengan pola nama deskriptif, kode hex dalam kurung, dan peran fungsionalnya.
- Contoh: "Biru Samudra Dalam (#1a365d) untuk tombol utama dan tautan".
- Contoh: "Krem Hangat (#faf5f0) untuk latar halaman".
- Contoh: "Abu-abu Lembut (#6b7280) untuk teks sekunder".
- Jangan menulis warna sebagai swatch tanpa nama atau sekadar kata sifat yang samar.

## Langkah 4: Format output

- Susun prompt yang sudah diperbaiki dengan urutan ini.
- Satu baris deskripsi tujuan dan suasana scene.
- Blok SISTEM VISUAL (WAJIB) berisi format 9:16, lane, gaya visual, latar, aksen utama, warna teks, dan token desain lain dari character bible.
- Struktur visual bernomor berisi tiap elemen scene.
- Baris larangan eksplisit di akhir bila relevan, termasuk larangan wajah nabi di lane Example Lane dan Example Lane.

## Opsi output

- Default: kembalikan prompt yang sudah diperbaiki sebagai teks supaya bisa disalin ke field `Visual:` di naskah.
- Opsi file: hanya bila diminta, tulis ke file yang namanya ditentukan peminta; tidak ada file output default.

## Contoh 1: Input samar menjadi prompt terstruktur

- Input pengguna: "make me a login page".
- Output yang diperbaiki: halaman login yang bersih dan tepercaya dengan formulir di tengah dan branding yang halus, lalu blok SISTEM VISUAL (WAJIB) berisi platform web desktop-first, tema terang minimal profesional, latar Putih Bersih (#ffffff), permukaan Abu-abu Lembut (#f9fafb) untuk kartu formulir, aksen utama Biru Dalam (#2563eb) untuk tombol kirim dan tautan, teks utama Hitam Pekat (#111827) untuk judul, teks sekunder Abu-abu Sedang (#6b7280) untuk label, tombol membulat halus (8px) selebar formulir, dan kartu membulat lembut (12px) dengan bayangan halus; lalu struktur bernomor berisi header dengan logo minimal di tengah, kartu login berisi kolom email dan password plus tautan "Forgot password?", tombol kirim utama berwarna biru, dan footer berisi tautan daftar.
- Bila tidak ada character bible atau DESIGN.md, tambahkan catatan agar dibuat dulu demi konsistensi antar scene.

## Contoh 2: Permintaan fitur menjadi edit yang terarah

- Input pengguna: "add a search bar".
- Output yang diperbaiki: tambahkan search bar ke navigasi header, dengan perubahan spesifik berisi lokasi di header sisi kanan sebelum avatar pengguna, gaya input bentuk pil dengan latar abu-abu halus (#f3f4f6), ikon kaca pembesar di kiri dalam input, placeholder "Search..." abu-abu muda (#9ca3af), perilaku melebar saat fokus dengan bayangan halus, dan lebar 240px default menjadi 320px saat fokus; lalu konteks bahwa ini edit terarah sehingga hanya perubahan itu yang dibuat dan semua elemen lain dipertahankan.
- Aturan ini berlaku juga untuk revisi prompt scene: satu perubahan dalam satu waktu, jangan membundel perubahan yang tidak berhubungan.

## Contoh 3: Prompt visual scene naskah

- Input kasar: "Toink di pasar, lucu".
- Output yang diperbaiki: Toink, maskot kucing oranye bertopi, di pasar pagi yang ramai, suasana ceria dan cepat khas Example Lane; blok SISTEM VISUAL (WAJIB) berisi format vertikal 9:16, lane Example Lane, gaya animasi cerah dengan warna berani, latar pasar pagi dengan cahaya matahari hangat, aksen utama Oranye Toink (#f97316) untuk topi dan syal; lalu struktur bernomor berisi latar pasar dengan lapak buah dan keramaian di kejauhan, Toink di tengah frame memegang keranjang dengan ekspresi kaget lucu, kamera medium shot sejajar mata, cahaya pagi hangat dari kiri, dan larangan eksplisit berisi jangan ubah desain Toink, jangan ganti pakaian, jangan tampilkan teks di layar.
- Isi narasi dan dialog scene tidak berubah; hanya kata-kata prompt visualnya yang diperbaiki.

## Tips hasil terbaik

- Spesifik sejak awal karena input yang samar butuh lebih banyak enhancement.
- Cocokkan dengan maksud pengguna dan jangan over-design bila yang diminta sederhana.
- Jaga struktur karena bagian bernomor membantu editor memahami hierarki visual.
- Sertakan sistem visual karena konsistensi adalah kunci antar scene.
- Satu perubahan dalam satu waktu untuk edit supaya tidak ada yang ikut berubah tanpa diminta.
