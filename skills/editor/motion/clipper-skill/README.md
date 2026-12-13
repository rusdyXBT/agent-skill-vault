# Clipper Skill

Bikin video vertikal 9:16 (Shorts) + sistem video harian YouTube anak-anak.
Dibangun dari 20 repo Motion Studio (post X @okapi_fukugyo) + workflow clipper
a bounty platform yang terbukti (gta6-clipper-01).

## Isi paket

- `SKILL.md` — skill lengkap (baca ini dulu): 20 repo, alur kerja, sistem harian, integrasi bounty.
- `scripts/` — 4 script Python (stdlib + ffmpeg, tanpa API key):
  - `clip_vertical.py` — potong long video jadi clip vertikal 1080x1920.
  - `build_short.py` — rakit Short dari plan JSON (segmen + teks + voice).
  - `verify_clip.py` — verify hasil (resolusi, durasi, audio, faststart).
  - `plan_day.py` — rencana harian 3 episode (1 arc) + jadwal upload.
- `templates/` — rencana-harian.md, naskah-episode.md, karakter.md, upload-checklist.md.

## Install

```bash
cp -r clipper-skill ~/workspace/custom-skills/
python3 ~/workspace/custom-skills/clipper-skill/scripts/clip_vertical.py --help
python3 ~/workspace/custom-skills/clipper-skill/scripts/verify_clip.py --help
```

Tutorial lengkap (pasang + pakai + troubleshooting):
`TUTORIAL-CLIPPER-SKILL.md` (dan versi ringkas `TUTORIAL-CLIPPER-SKILL-RINGKAS.md`).

## Pakai cepat

```bash
# 1. Rencana harian (3 episode, 1 arc)
python3 scripts/plan_day.py --tema "Kiko si Kucing" --tanggal 2026-11-22 --out rencana-2026-11-22.md

# 2. Potong clip dari long video
python3 scripts/clip_vertical.py --input long.mp4 --start 48.6 --end 51.1 --out clip.mp4

# 3. Rakit Short dari plan JSON
python3 scripts/build_short.py --plan plan.json --out short.mp4

# 4. Verify sebelum upload
python3 scripts/verify_clip.py short.mp4
```

## Aturan penting

- Bounty clipper: 64-tool-selector DULU (20 MUST-RUN clip), analisa top 1,
  01-submit-gate-checker TERAKHIR. Skill ini bantu BUILD, bukan ganti tools.
- Video harus ORIGINAL, hook 3 detik pertama, Short ≤ 60 detik.
- Video harian anak: 3 video/hari, jarak ≥ 5 jam, 1 arc (setup → konflik → resolusi),
  tanpa kekerasan/kata kasar, efek RINGAN.
