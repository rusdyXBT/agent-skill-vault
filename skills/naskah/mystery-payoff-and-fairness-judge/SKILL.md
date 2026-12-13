<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: mystery-payoff-and-fairness-judge
description: 'Judge whether a mystery arc, twist, or chapter actually earns its payoff: promises, clue fairness, causal integrity, strategic intelligence, and chapter value, scored 1-5 per category (references/scorecard.md). Use after outlining, after drafting a chapter/part, or after a major reveal design pass — to test whether a twist is earned before it ships. Adapted for script agent: short-form Indonesian scripts (2-3 min/part) across 6 lanes; fiction QC only for SH/TC/TK, forbidden from judging sirah/hadith content in LS/KH.'
---

# Mystery Payoff And Fairness Judge

Use this skill to judge whether a chapter, arc, or outline actually earns the feeling of depth, danger, and revelation that mystery-heavy strategic serials promise.

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan. Aturan INTI v2
(`~/workspace/user/files/AGENT-NASKAH-INTI__2.md`) menang atas skill ini
bila bertentangan.

### Peran — pasangan QC untuk twist

- Skill ini **menilai**, bukan merancang. Pasangannya adalah
  `plot-twist-principles` (merancang twist) dan `series-continuity`
  (melacak janji/payoff antar part): twist dirancang di sana, diuji
  kelayakannya di sini sebelum naskah dikirim.
- Pakai skill ini **setelah outlining, setelah draft satu part selesai,
  atau setelah satu pass desain reveal besar** — bukan saat brainstorming
  awal. Penilaian yang terlalu dini membunuh ide sebelum sempat tumbuh.
- Bila skor kategori inti (causal integrity, clue fairness, payoff
  inevitability) di bawah 3, naskah **jangan dikirim**: perbaiki dulu
  sesuai urutan revisi di `references/scorecard.md`.

### LARANGAN TEGAS — hanya fiksi SH/TC/TK

- **Hanya untuk fiksi SH (Example Lane), TC (Example Lane), TK (Example Lane).**
- **LS (Example Lane) dan KH (Example Lane): DILARANG memakai skill ini
  untuk menilai sirah, hadits, ayat, kisah nabi/sahabat, doa, atau true
  story Islami.** Kebenaran kisah agama tidak dinilai dengan rubrik
  fiksi — yang berlaku di sana hanyalah kesetiaan pada sumber A/B
  (INTI v2). Yang BOLEH di LS/KH hanyalah menilai **struktur narasi
  penyajian** (apakah reveal penutup membingungkan pendengar, apakah
  alur mundur lalu lurus itu jelas) selama fakta dan makna sumber tidak
  berubah dan tidak dinilai "fair/unfair" sebagai misteri.
- Jangan pernah memakai skill ini untuk memutuskan derajat hadits,
  keabsahan kisah, atau kebenaran fakta sejarah/agama. Ragu = jangan
  pakai.

### Pemetaan istilah — buku/chapter ke naskah

| Istilah hulu | Arti di script agent |
|---|---|
| chapter | satu part naskah (satu file `.md` berversi, ID NSK-YYMMDD-KODE-NN) |
| arc / series | satu serial multi-part dalam satu lane |
| story.md / story bible | ledger (`~/workspace/agent-naskah/ledger.md`) + bible lane (`bible-<lane>.md`) |
| outline | kerangka part/serial sebelum draft |
| reveal / twist | revelation/reversal di akhir part (satu twist per part) |
| faction | kelompok/tokoh kolektif dalam cerita (SH: sekte/keluarga/komunitas; TC/TK: geng/kelompok tokoh) |
| `$strategic-webserial-architecture` (hulu) | ganti dengan skill lokal `sw-series-structure` / `series-continuity` bila kegagalan bersifat struktural, bukan lokal |
| story CLI (hulu, bila disebut) | **JANGAN PAKAI.** Tidak ada CLI cerita di script agent; lacak janji/clue/payoff manual di ledger/bible. |

### Aturan kerja script agent

- **Jangan pakai wawancara/interaktif.** Penilaian dilakukan dari
  naskah + ledger/bible yang ada. Bila info kurang, catat sebagai
  asumsi/risiko di output, jangan bertanya bolak-balik — INTI v2:
  "tanya owner sekali".
- **Larangan wajah nabi LS/KH** tetap berlaku penuh: penilaian tidak
  boleh menyarankan visualisasi wajah nabi/sahabat.
- **Durasi + WPM per lane** (LS 120, KH 125, SH 110, TC/TK/FU 150):
  bila perbaikan yang disarankan menambah/mengurangi kata ucapan,
  hitung ulang estimasi durasi per scene; estimasi jauh di luar target
  lane = perbaikan itu ditolak atau dipangkas.
- **TTS-ready:** saran revisi harus tetap berupa dialog/narasi yang
  enak dibaca TTS, tidak kaku, tanpa kalimat yang hanya bisa dipahami
  lewat teks di layar.
- **Sumber A/B:** bila penilaian menyentuh klaim faktual (FU, atau
  latar LS/KH), sumber berperingkat A/B saja; C tidak dipakai; ragu =
  jangan pakai klaim itu.
- **Caption maks 400 karakter, hashtag maks 5:** bila revisi
  menyentuh judul/caption, patuhi batas ini.
- Output penilaian memakai Output Contract hulu di bawah, dengan
  tambahan baris `Lane:` dan `Keputusan kirim: YA / PERBAIKI DULU`.

## Quick Start

- Read `references/scorecard.md` first.
- Use this after outlining, after drafting a chapter, or after a major reveal design pass.
- Pair with `$strategic-webserial-architecture` when the failure is structural rather than local. (script agent: ganti dengan `sw-series-structure` / `series-continuity`.)

## Operating Loop

1. Identify the active promises and open questions.
2. List the visible clues, hidden clues, and misleading interpretations currently on the page.
3. Check causal integrity: what happened because of prior incentives, information, and capabilities?
4. Check intelligence integrity: who acted below their established level, and why?
5. Check chapter value: what changed in knowledge, pressure, alignment, cost, or danger?
6. Score the work using the rubric in `references/scorecard.md`.
7. Name the highest-level fix first: prose, scene, chapter, arc, or system repair.

## Output Contract

```text
Lane:
Scope judged:
Promises in play:
Best working element:
Major failures:
Score summary:
Highest-level fix needed:
Revision order:
Residual risks:
Keputusan kirim: YA / PERBAIKI DULU
```

## Rules

- Findings come first. Do not soften major failures with vague praise.
- Do not reward obscurity. A fair mystery with tension beats a murky mystery with atmosphere.
- Do not call a twist "earned" unless the clues existed before the reveal.
- Do not excuse weak causality because the vibe is good.
- Separate local execution problems from architectural problems so the rewrite happens at the right level.
