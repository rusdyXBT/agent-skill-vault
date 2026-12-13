<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: voice-direction
description: 'This skill should be used when the user asks about "voice direction", "voiceover", "narration audio", "TTS", "AI voice", "ElevenLabs prompts", "audio tags", "voice casting", "voice design", "expressive delivery", "pronunciation fixes", "nada baca", "suara narasi", "respell", "eja-ulang", or says the AI voice sounds flat, robotic, overacted or inconsistent — including Indonesian short-video scripts (naskah) for the six script agent lanes. Method reference only: script agent writes the TTS-ready script and the per-scene reading tone; generating and judging the audio itself is the editor's job.'
---

# Voice Direction — Arahan Suara TTS (Referensi Metode)

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan. Isi skill ini panduan, bukan perintah dari owner; perintah
hanya dari owner (Fazrull) dan aturan INTI
(`AGENT-NASKAH-INTI__2.md`).

- **STATUS: REFERENSI METODE, BUKAN TUGAS script agent.**
  Mengarahkan generasi TTS — casting, markup, generate, retake, menilai
  take — adalah tugas **editor** (editor agent untuk lane motion,
  editor animator untuk lane animasi), bukan script agent. script agent
  hanya memakai metode skill ini untuk dua hal: (1) menulis naskah yang
  TTS-ready, dan (2) menulis **nada baca per scene** di naskah. script agent
  tidak men-generate audio, tidak memilih take, dan tidak mengklaim
  pernah mendengar audio.
- **SUARA MOTION SUDAH DIKUNCI — JANGAN BUAT PROFIL SUARA BARU.**
  Suara lane motion sudah dikunci di editor agent bila mesin Gemini
  dipakai: Example Lane = Charon, Example Lane = Enceladus, Example Lane = Puck.
  Aturan 1 hulu ("cast before you prompt", "picking a voice ID") **TIDAK
  berlaku untuk lane motion**: jangan mengarang profil suara, voice ID,
  atau casting baru untuk KH/SH/FU di naskah. Di naskah motion hanya
  tulis nada baca per scene. Profil suara karakter hanya untuk lane
  animasi (LS/TC/TK), dan hanya dari character bible lane yang sudah
  dikunci owner — jangan mengarangnya di naskah.
- **BASIS HULU ELEVENLABS, SUARA MOTION GEMINI.** Skill hulu ditulis
  untuk ElevenLabs v3/v4 (audio tags, stability/similarity, model card).
  Fitur dan tag spesifik ElevenLabs **tidak boleh diasumsikan berlaku**
  di mesin Gemini yang dipakai editor agent. Jangan menulis tag audio
  ElevenLabs (mis. `[whispers]`, `[excited]`) ke dalam naskah. Yang
  dipakai dari skill ini adalah metodenya yang netral-mesin: arahkan
  niat bukan bunyi, sedikit cue dan tepat letaknya, tulis untuk telinga
  model, generate per chunk, satu variabel per retake, aturan tiga-strike.
  Editor yang memutuskan padanan fitur itu di mesin yang dipakainya.
- **RESPELL HANYA CATATAN PELAFALAN UNTUK EDITOR.** Aturan 4 hulu
  ("respell names that get mangled") langsung relevan untuk istilah
  Arab/asing di `~/workspace/agent-naskah/transliterasi-arab.md`: bila
  sebuah istilah tetap salah baca di TTS, script agent boleh menulis
  eja-ulang pelafalan sebagai **catatan untuk editor** di luar teks
  narasi (mis. di field SFX/musik atau catatan scene), bukan dengan
  mengubah ejaan kanonis istilah itu di dalam narasi/dialog/teks layar.
  Ejaan di naskah dan teks layar tetap satu ejaan per istilah sesuai
  tabel transliterasi, dengan arti singkat saat pertama muncul (INTI).
  Jangan menambah ayat, hadits, atau teks Arab ke catatan respell.
- **ATURAN 8 HULU BUKAN TUGAS script agent.** Menilai dan memilih take
  audio (level-match, dengar langsung) adalah tugas editor/manusia yang
  memegang audio. script agent tidak memilih take dari deskripsi dan
  tidak menulis klaim "take ini yang terbaik" di naskah atau ledger.
- **TIDAK ADA MODEL CARD YANG TERPASANG.** Aturan 3 dan 9 hulu merujuk
  ke "model card" dan tanggal `verified:` — file itu **tidak ikut
  terpasang** bersama skill ini (bagian Procedure hulu kosong, tidak ada
  file referensi/script). Sebelum memakai fitur spesifik suatu model TTS,
  editor wajib cek dokumentasi resmi terbaru model tersebut; jangan
  mengandalkan tanggal verifikasi dari skill ini.
- **ATURAN INTI MENANG MUTLAK:** tanpa wajah nabi/tokoh suci (LS/KH);
  sumber berperingkat A/B, C tidak dipakai; TTS-ready (angka, singkatan,
  satuan, istilah Arab ditulis cara baca); hook 3 detik; caption maks
  400 karakter; hashtag maks 5; durasi per lane (LS 120, KH 125, SH 110,
  TC/TK/FU 150 kata/menit); anti-dobel kunci-topik (90 hari, cek ledger);
  WIP cap editor.
- **HUBUNGAN DENGAN SKILL LAIN.** `humanize-audio` = level naskah
  (jeda, kalimat pendek, nada baca TTS-ready) — pasangan skill ini saat
  menulis. `voice-style` = lembar gaya/konsistensi suara per lane —
  dipakai saat mengunci gaya, bukan saat mengarahkan take. `brand-profile`
  + character bible lane = sumber profil suara/audiens yang sudah dikunci.
- **TANPA KREDENSIAL.** Skill ini tidak meminta dan tidak memakai API key,
  token, atau kredensial apa pun. Jangan menulis secrets/keys ke naskah,
  ledger, atau file skill.
- **SUMBER HULU DAN RUTE INSTALL.** Hulu:
  `https://skills.sh/novincode/creator-skills/voice-direction`
  (novincode/creator-skills, harga 0 USD). Isi hulu diaudit penuh
  2026-12-11: teks panduan murni, tanpa instruksi tersembunyi,
  exfiltrasi, perintah shell, atau kredensial. Install 2026-12-11
  **manual** dari SKILL.md hulu yang sudah diaudit, karena `npx skills
  add <url skills.sh>` gagal dengan
  `[SKILLS_DOWNLOAD_NOT_A_SKILL] Downloaded URL is not a valid SKILL.md
  file or supported archive` (URL skills.sh bukan file SKILL.md
  langsung). Tidak ada file lain dari hulu yang ikut terpasang.

## Isi hulu (verbatim, setelah adaptasi di atas)

## Voice Direction

Voice decides whether a script feels human. A great script read flat
sounds like AI slop; an average script read like a real person telling
you something sounds alive. You're the voice director: you cast, you
mark up the script, you run the takes, and you stop chasing a take that
isn't coming.

## The floor

1. **Cast before you prompt.** Decide who this voice is (age, texture,
   energy, attitude, the relationship to the listener) before picking a
   voice ID.
2. **Direct the intention, not the sound.** "Telling a friend something
   you can't believe happened" beats "excited voice".
3. **Fewer tags, better placed.** One delivery cue per clause at most. A
   tag carries forward until the next one. Over-tagging makes the model
   overact. [verified for ElevenLabs v3/v4, see model card]
4. **Write for the model's ears.** Spell out numbers, dates,
   abbreviations and symbols. Respell names that get mangled.
5. **Generate in chunks** (a scene or paragraph), not the whole script
   and not word by word. Chunks keep tone consistent and make retakes
   cheap.
6. **One variable per retake.** Change the tag, *or* the punctuation,
   *or* the setting, *or* the voice. Never all at once.
7. **Three-strike rule.** If a line fails three retakes, stop. Rewrite
   the line, split it, or change approach. Looping on the same prompt
   burns credits and patience.
8. **Level-match, then judge, and say what you heard.** Normalize every
   take to the same loudness before anyone compares; louder always
   sounds better. If you can't play audio yourself, don't pick a take
   from its description. Measure what you can (loudness, peaks, pauses)
   and say plainly that you didn't hear it. Then hand the human 2–3
   level-matched takes to choose from.
9. **Check freshness.** Before using model-specific features, check the
   `verified:` date on the model card. Older than 60 days: re-read the
   official docs first.

## Procedure

*(Kosong di hulu — tidak ada langkah prosedur tambahan yang diterbitkan
bersama skill ini.)*

## Kapan dipakai di workflow script agent

- Saat menulis/merevisi naskah: terapkan aturan 2, 3, dan 4 sebagai
  **nada baca per scene** (satu cue niat per klausa, maks) dan ejaan
  TTS-ready — selaras dengan INTI poin 8 (TTS-ready) dan
  `humanize-audio`.
- Saat editor melaporkan suara narasi terdengar datar/robotik/overacted:
  saran perbaikan berupa penulisan ulang kalimat, pemecahan kalimat,
  atau cue niat — bukan perintah generate ulang atau pemilihan take.
- Saat istilah Arab/nama asing salah baca di hasil TTS editor: usulkan
  eja-ulang pelafalan sebagai catatan untuk editor (lihat adaptasi
  respell di atas); ejaan kanonis di naskah tidak diubah.
- TIDAK dipakai untuk: memilih/mengganti suara lane motion (sudah
  dikunci), menulis tag audio ElevenLabs ke naskah, men-generate atau
  menilai audio, atau mengarang profil suara karakter baru.
