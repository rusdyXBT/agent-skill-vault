# Skill Film

Katalog link sumber asli, dikumpulkan 29 Des 2026. Install dari repo aslinya; kalau repo koleksi, sebut nama folder skill-nya pakai `--skill <nama-folder>`.

Buat editor film generate bawaan Muse (tidak kena region block):
skill sutradara, bukan API berbayar.

### Inti paket kandidat (audit 29 Des, belum diinstall/dipaketkan)

Dari https://github.com/svenkatreddy/universal-video-skills, ambil 7:
1. video-production — `npx skills add svenkatreddy/universal-video-skills --skill video-production`
2. story-and-shots — `npx skills add svenkatreddy/universal-video-skills --skill story-and-shots`
3. character-consistency — `npx skills add svenkatreddy/universal-video-skills --skill character-consistency`
4. cinematic-direction — `npx skills add svenkatreddy/universal-video-skills --skill cinematic-direction`
5. dialogue-and-audio — `npx skills add svenkatreddy/universal-video-skills --skill dialogue-and-audio`
6. assembly-and-delivery — `npx skills add svenkatreddy/universal-video-skills --skill assembly-and-delivery`
7. video-qa — `npx skills add svenkatreddy/universal-video-skills --skill video-qa`

8. muse-video-prompt-skill — https://github.com/masonmosen/muse-video-prompt-skill — prompt 6 bagian Muse bawaan, nyatakan durasi buat sampai 30 detik, sambung klip, cek frame; install `--skill muse-video-prompt-skill`

Aturan paket: skip muse-google-veo-web; jangan tumpuk
muse-video-prompt-skill dengan video-prompt-craft/muse-video-2
universal, satu grammar prompt saja. Film anime tambah
anime-animation-production dari kelompok ANIME di atas.
Film manusia realistis tambah kandidat potret dari kelompok
SEEDANCE nomor 9-12.

### Alat pasca-produksi pendukung film

1. FFmpeg — https://github.com/FFmpeg/FFmpeg — potong/sambung/kompres klip
2. WhisperX — https://github.com/m-bain/whisperX — timing subtitle
3. librosa — https://github.com/librosa/librosa — deteksi beat

### UGC (bagian dari FILM — video manusia realistis pendek)

UGC masuk kelompok Film, bukan kelompok sendiri: sama-sama generate
manusia realistis, bedanya format selfie/review produk dan wajib
label AI. Lane owner: Tekoplok/Deon, affiliate mulai dari situ saja.

1. vargHQ/skills — https://github.com/vargHQ/skills — template vlog selfie 9:16 per detik (juga tercatat di SEEDANCE pendukung)
2. lazyreel — https://github.com/dylanpakd-cyber/lazyreel — kata anti-rapi UGC, kunci orang antar-shot (juga di SEEDANCE pendukung)
3. ai-shortfilm-prompts — https://github.com/jnMetaCode/ai-shortfilm-prompts — drama pendek vertikal (juga di SEEDANCE pendukung)
4. realistic-portrait-video — https://github.com/liangdabiao/realistic-portrait-video — anti-ganti-wajah/kulit-lilin, fondasi UGC realistis
5. muse-ugc-skills — https://github.com/Frio99/muse-ugc-skills — file ada di vault skills/editor/motion/muse-ugc-skills/, belum dipasang aktif
6. Folder vault skills/ugc/ — 11 skill UGC file sungguhan di rusdyXBT/agent-skill-vault
7. Brief skill affiliate editor (5 yang lolos): Hook Writer, Viral Tiktok Content, Ad Creative, Viral Reverse Engineering, Humanizer
8. SKILL-UGC-TEKOPLOK.md — workspace/your_files/paket-deon/ — skill UGC khusus lane Tekoplok

### Buruan tambahan Film 29 Des 2026 malam (14 kandidat lolos audit)

Detail audit: buruan-skill-film-tambahan-20261229.md. Semua repo +
SKILL.md terverifikasi, belum ada yang diinstall. Susunan saran:
sutradara utama pilih SATU (bang-film / universal 7 /
cinematic-director), pendukung paket creator-*, kamus+ritme di
bawah, grammar prompt tetap muse-video-prompt-skill.

1. bang-film — https://github.com/bangtutorial/bang-film — microdrama vertikal live-action, dialog Bahasa Indonesia register Jakarta, cast bible/shot list
2. video — https://github.com/smixs/visual-skills — `--skill video` — dramaturgi Murch/blocking/montage
3. cinematic-director — https://github.com/wuwangzhang1216/DirectorSKILL — rencana produksi utuh + 44 lensa sutradara
4. creator-cinematographer — https://github.com/ilkaydemiralay/vision_art_creator — `--skill creator-cinematographer`
5. creator-storyboard-artist — https://github.com/ilkaydemiralay/vision_art_creator — `--skill creator-storyboard-artist`
6. creator-shot-list-designer — https://github.com/ilkaydemiralay/vision_art_creator — `--skill creator-shot-list-designer`
7. creator-screenwriter — https://github.com/ilkaydemiralay/vision_art_creator — `--skill creator-screenwriter`
8. creator-sound-music-designer — https://github.com/ilkaydemiralay/vision_art_creator — `--skill creator-sound-music-designer` — menutup lubang sound design paket lama
9. creator-final-cut-editor — https://github.com/ilkaydemiralay/vision_art_creator — `--skill creator-final-cut-editor`
10. creator-director — https://github.com/ilkaydemiralay/vision_art_creator — `--skill creator-director`
11. cinematic-video-prompt — https://github.com/Rylaispirit — kamus 700+ istilah kamera/lighting/grading (link persis di file buruan)
12. shot-composition — https://github.com/iart-ai/motion-design-skills — komposisi frame
13. beat-sync-editing — https://github.com/iart-ai/motion-design-skills — ritme edit ikut beat
14. editing-videos — https://github.com/kmilo93sd/agent-video-editor — ritme/pacing edit
