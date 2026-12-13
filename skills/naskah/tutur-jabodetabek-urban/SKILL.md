<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: tutur-jabodetabek-urban
description: 'This skill should be used when the user asks about "bahasa Jaksel", "slang Jaksel", "anak Jaksel code mix", "bahasa Jaktim", "bahasa Bekasi", "slang Jabodetabek", "caption Jaksel", "chat gaul Jakarta", "corporate casual Jaksel", "Indonesian English code-mix", or wants to produce, adapt, or review colloquial Indonesian urban styles for Jabodetabek (Jaksel code-mix, Jaktim/Jakarta direct casual speech, Bekasi commuter and youth slang tone, neutral Jakarta-area gaul) without stereotyping communities or claiming a single authentic local dialect. Instalasi script agent: HANYA untuk lane Example Lane (TC) dan Example Lane (TK) — komedi animasi, family-safe, TTS-ready.'
---

# Tutur Jabodetabek Urban

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan. Aturan AGENT-NASKAH-INTI__2.md menang atas skill ini.

> **Asal-usul (diaudit 2026-12-11).** Sumber instalasi ini:
> `konten-studio/jekardah-writer`, commit `b54a3ed55b9eb6f5d09df5617e653e8d2255bb41`
> (clone 11 Des 2026), skill `skills/tutur-jabodetabek-urban`.
> Skill ini **adaptasi yang diakui** dari karya asli
> [`RamaAditya49/tutur`](https://github.com/RamaAditya49/tutur) commit
> `821ff4c` — dinyatakan sendiri oleh hulu di README dan
> `THIRD_PARTY_NOTICES.md`, lisensi MIT + copyright Rama Aditya
> dipertahankan di berkas `LICENSE` di folder ini. Jadi ini BUKAN salinan
> tanpa atribusi: asal-usulnya terkonfirmasi dari pengakuan hulu sendiri.
> Verifikasi isi: `SKILL.md` kedua sumber **identik byte-per-byte**
> (53 baris, `diff` 11 Des 2026); berkas `references/` hanya berbeda
> baris kosong akhir berkas. Dipakai versi konten-studio karena itu yang
> diminta tugas dan karena versi itu yang membawa berkas `LICENSE`.
> Versi hulu RamaAditya49/tutur TIDAK dipasang terpisah — isinya sama.

> **Yang terpasang di sini:** `SKILL.md` ini (isi hulu utuh + bagian
> Adaptasi ini) + `references/` lengkap (6 berkas: `examples.md`,
> `local-mirror.md`, `offline-brief.md`, `sources.md`,
> `style-guide.md`, `usage-patterns.md`) + `agents/openai.yaml` +
> `LICENSE` (MIT, copyright Rama Aditya).
>
> **Yang SENGAJA TIDAK terpasang:** 7 skill lain dari repo yang sama
> (`review-rewrite-content`, `storytelling-content`, `hook-gokil`,
> `headline-variants`, `no-ai-slop`, `platform-format`, `content-audit`)
> — tugas ini hanya memerintahkan satu skill. Tidak ada `scripts/`:
> skill ini murni teks, tidak menjalankan kode, tidak memanggil jaringan,
> tidak meminta kredensial.

- **HANYA lane TC (Example Lane) dan TK (Example Lane).** Skill ini satu-satunya
  skill dialek/gaul Indonesia di script agent, dan pemakaiannya terbatas
  pada dua lane komedi animasi itu. **JANGAN dipakai untuk LS (Example Lane
  Said), KH (Example Lane), atau SH (Example Lane)** — tiga lane itu memakai
  registernya sendiri (LS/KH hangat dan sopan; SH pelan dan tegang).
  Satu lane = satu genre; jangan campur register antar-lane.
- **Family-safe.** Jaksel/Jaktim/Bekasi di sini hanya register santai:
  `gue/lo`, partikel `nih/aja/dong`, code-mix ringan. Tanpa kata kasar,
  tanpa umpatan, tanpa lelucon dewasa, tanpa ejekan kelas/etnis/wilayah.
  Aturan anti-stereotip hulu berlaku penuh: jangan jadikan Bekasi
  punchline ("planet Bekasi") kecuali owner yang minta nada meme, jangan
  klaim semua warga satu wilayah bicara sama.
- **TTS-ready (INTI poin 8).** Code-mix Inggris dibatasi 2–5 penanda per
  teks pendek seperti aturan hulu, dan hanya kata yang TTS bisa baca
  wajar (`basically`, `vibe`, `update`, `deadline`). Hindari singkatan
  dan istilah Inggris yang TTS salah ucap; bila ragu, pakai padanan
  Indonesia. Angka, singkatan, dan satuan tetap ditulis cara baca sesuai
  INTI. Kecepatan TC/TK 150 kata/menit — slang tidak boleh menambah kata
  tanpa makna.
- **Ejaan tetap EYD.** Skill ini mengatur register, bukan ejaan:
  ejaan/kaidah mengikuti skill `indonesia-eyd-writing-skill`. Jangan
  meniru ejaan aksen palsu dari contoh hulu.
- **Channel yang tidak dipakai script agent:** `corporate casual`,
  `brand caption`, HR, dan public service di hulu diabaikan — naskah
  script agent hanya dialog/narasi video TC/TK. Rujukan silang hulu ke
  skill lain (`hook-gokil`, `no-ai-slop`, dsb.) diabaikan karena skill
  itu tidak terpasang; pakai skill script agent yang terpasang
  (`comedy-writing`, `voice-style`, `short-form-video-script`).
- **Sumber tetap di bawah INTI.** Skill ini tidak menyentuh Qur'an,
  hadits, atau fakta — tidak ada bentrok dengan aturan sumber A/B/C.
  Untuk TC/TK: ide orisinal, jangan meniru naskah/karakter kreator lain.

## Overview

Use this skill to write or review informal Indonesian urban styles associated with Jabodetabek. It covers Jaksel-style Indonesian-English code-mix, Jaktim/Jakarta direct casual tone, Bekasi commuter/youth tone, and neutral Jabodetabek chat.

This is a sociolect/style skill, not a claim that all people from a place speak the same way.

## Search And Discovery

Relevant searches: bahasa Jaksel, slang Jaksel, anak Jaksel code mix, bahasa Jaktim, bahasa Bekasi, slang Jabodetabek, caption Jaksel, chat gaul Jakarta, corporate casual Jaksel, Indonesian English code-mix.

Use this skill for urban style adaptation and review. It must avoid class, area, ethnic, and neighborhood stereotypes.

## Workflow

1. Identify the target style.
   - Jaksel: Indonesian base with controlled English code-mix.
   - Jaktim/Jakarta casual: direct, practical, conversational, light Betawi/Jakarta flavor.
   - Bekasi: commuter-pragmatic, casual, Jakarta-Bekasi mix, no lazy "planet Bekasi" jokes unless requested.
   - Neutral Jabodetabek: everyday chat/caption that works across Jakarta, Depok, Tangerang, Bekasi, and Bogor.

2. Identify channel and audience.
   - Friend chat: more slang.
   - Brand caption: slang controlled and readable.
   - Corporate casual: code-mix allowed, but keep task clear.
   - Public/inclusive: avoid location stereotypes.

3. Write with restraint.
   - Do not overload slang.
   - Keep meaning clear.
   - Match age, relationship, platform, and topic.
   - Avoid classist, ethnic, or neighborhood mockery.

## Output Style

- For direct requests, return the adapted text first.
- For review, flag overdone code-mix, stereotypes, unclear slang, and tone mismatch.
- For variants, label `neutral`, `Jaksel`, `Jaktim`, `Bekasi`, or `corporate casual`.

## Resources

- `references/offline-brief.md`: compact local brief for agents without internet access.
- `references/local-mirror.md`: local mirror of source facts and style rules.
- `references/usage-patterns.md`: task patterns and review checklist.
- `references/sources.md`: research base and source notes.
- `references/style-guide.md`: style-specific rules.
- `references/examples.md`: target-style examples.
