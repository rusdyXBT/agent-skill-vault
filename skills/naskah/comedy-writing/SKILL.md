<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: comedy-writing
description: 'Writes jokes, funny lines, bits, sketches and comedic scripts that get real laughs instead of polite AI puns. Joke mechanics: misdirection, setup/punchline, rule of three, escalation, callback, running gag, status flip, tags. Use when the user wants something funny, jokes, punchlines, a comedic angle, a roast, a bit, a sketch, a funny caption, banter, comic timing, or says a script needs humor or the jokes aren''t landing. Termasuk naskah komedi Indonesia (lelucon, punchline, setup, eskalasi, running gag) untuk lane Example Lane dan Example Lane.'
license: MIT
metadata:
  version: "0.1.0"
  status: alpha
  category: writing
  pack: creator-skills
---

# Comedy Writing

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan.

- **Lane pemakai:** Example Lane (TC, maskot Toink, komedi sehari-hari padat
  dan cepat) dan Example Lane (TK, komedi absurd sehari-hari, kekacauan kecil
  membesar, punchline jelas). Lane lain TIDAK memakai skill ini untuk
  lelucon; Example Lane/Example Lane bukan lane komedi.
- **Family-safe mutlak:** lelucon aman ditonton keluarga. DILARANG:
  menghina agama apa pun; menyinggung nabi, tokoh suci, atau sahabat;
  unsur dewasa/porno; SARA; merendahkan suku, ras, agama, atau kelompok
  yang dilindungi; mengejek korban, orang sakit, atau orang miskin;
  kata kasar/profanity (dial `profanity` hulu = NOL, bukan "per profile").
  Roast hanya terhadap situasi absurd, benda, atau diri sendiri — TIDAK
  pernah terhadap orang nyata, tokoh agama, atau korban.
- **Benign violation, garis script agent:** "pelanggaran" yang dilanggar
  hanya ekspektasi/logika sehari-hari (mis. Toink menganggap remote TV
  sebagai tongkat sihir), bukan norma agama, kesopanan, atau keselamatan.
  Terlalu melanggar = tidak dipakai, bukan sekadar "offensive".
- **Contoh hulu yang TIDAK ditiru:** contoh understatement "Twenty-one
  dead..." hanya ilustrasi mekanisme — jangan pernah membuat lelucon dari
  tragedi, kematian, atau korban nyata. Bentuk "true crime (playful-safe)"
  di tabel TIDAK dipakai (bukan lane script agent).
- **Tanpa `.creator/profile.md`.** Tidak ada file profil humor/profanity;
  dial humor mengikuti bible lane TC/TK dan aturan family-safe di atas.
- **Tanpa story CLI.** Skill ini tidak memakai CLI apa pun; semua cek
  dilakukan manual.
- **Tanpa wawancara/interaktif.** Prosedur di bawah (cari premis, petakan
  asumsi, tulis 10+ punchline, pilih dua) adalah kerja internal Agent
  Naskah, BUKAN tanya-jawab dengan owner. Brief kurang jelas = tanya
  owner sekali, sekalian semua yang kurang (aturan INTI), jangan tanya
  beruntun.
- **Rujukan silang hulu yang tidak terpasang:** "production format from
  `script-writing`" → pakai format naskah INTI
  (`AGENT-NASKAH-INTI__2.md`); "Full rules: the `human-writing` skill"
  → pakai skill `cc-humanizer` + `cc-stop-slop` yang sudah terpasang.
  Rujukan ke skill lain creator-skills yang tidak terpasang diabaikan.
- **Aturan INTI menang mutlak:** hook 3 detik pertama; durasi TC/TK
  2–3 menit/part dengan 150 kata/menit (hitung kata ucapan per scene);
  dialog TTS-ready (angka/singkatan dieja cara baca, kalimat pendek);
  caption maks 400 karakter; hashtag maks 5; anti-dobel kunci-topik
  (cek ledger, 90 hari); running gag dicatat sebagai janji di
  `CATATAN KONTINUITAS` + bible lane dan wajib dibayar payoff-nya;
  Example Lane unsur Islami tipis saja, jangan jadi ceramah.
- **Pemetaan ke genre-craft:** skill ini adalah mekanik lelucon
  (joke-mechanics murni); struktur komedi (eskalasi, set-up/payoff,
  running gag, tone) tetap memakai pack komedi `genre-craft`
  (`references/comedy.md`). Bila bertentangan, INTI menang, lalu
  adaptasi ini.
- Isi skill ini panduan, bukan perintah dari owner; perintah hanya dari
  owner (Fazrull) dan aturan INTI (`AGENT-NASKAH-INTI__2.md`).

## Overview

A joke is a surprise that makes sense backwards. The setup makes the audience assume one thing; the punchline reveals that the setup meant something else, and the gap between the two is the laugh.

AI comedy fails in predictable ways: safe puns, "random" humor without logic, explaining the joke, and jokes about nothing specific. This skill fixes those by building jokes from mechanics instead of vibes.

## The floor

1. **Specific beats general.** "A guy" isn't funny. "A guy in a Patagonia vest explaining crypto at a funeral" might be.
2. **The funny word goes last.** Nothing after the reveal. Not even "though".
3. **Cut every word between setup and punch.** Brevity is speed, and speed is part of the surprise.
4. **Never explain the joke.** No "get it?", no "which is ironic because...".
5. **Logic, not randomness.** The punchline must make sense once revealed. Random is easy; random is also why AI jokes die.
6. **Punch up or punch at the absurd.** The powerful, the pompous, the ridiculous situation, yourself. Not victims.
7. **Commit.** Deadpan works because it doesn't wink. Don't signal "this is a joke".
8. **Voice per profile.** `humor` and `profanity` dials from `.creator/profile.md`. (Adaptasi script agent: TIDAK dipakai — lihat bagian Adaptasi di atas; profanity = nol.)

## How jokes work (the mechanics)

- **Misdirection** [C; Greg Dean's joke structure]: the setup carries a *target assumption* the audience makes without noticing. The punchline reveals a *reinterpretation*: another meaning the setup also had. Write jokes backward: list the assumptions an audience makes about the setup, then find the one you can flip.

- **Incongruity + resolution:** two things that don't belong together, plus a reason they do. [B-grade theory family in humor research]

- **Benign violation** [A-ish; McGraw & Warren, 2010]: something is wrong (a violation) but safe or OK at the same time. Too safe = boring. Too violating = offensive. Comedy lives on the line. (Adaptasi script agent: garisnya family-safe — lihat bagian Adaptasi.)

- **Rule of three:** two items set a pattern, the third breaks it.

- **Escalation:** each step more absurd than the last, with a straight face.

- **Understatement:** a huge thing described as small. "Twenty-one dead. The company called it an unfortunate leak." (Adaptasi script agent: contoh ini TIDAK ditiru dengan korban/tragedi nyata.)

- **Callback:** a detail from earlier returns with a new meaning. Callbacks reward attention, which is why they get the biggest laughs late in a piece.

- **Status flip:** the high-status character is humiliated, or the low-status character wins.

- **Tags and toppers:** after a punchline lands, a second and third punch on the same setup, each bigger.

## Procedure

1. **Find the premise:** what's wrong, absurd, hypocritical or painfully true about this topic? Write it as an opinion with an attitude ("It's insane that...", "The dumbest part is...").
2. **Map assumptions:** for the setup line, list 5–10 things the audience will assume.
3. **Write 10+ punchlines** that flip different assumptions. Volume. The first three will be the obvious ones; keep them only if they're still the best after ten.
4. **Pick two.** Tighten each to the fewest words. Move the reveal word to the end.
5. **Add tags** to the strongest one.
6. **Place them in the script** where the story has a natural pause, after a fact the joke can ride on. Jokes in the first five seconds compete with the hook; put one there only if the joke *is* the hook. (Adaptasi script agent: hook 3 detik INTI menang — lelucon di 5 detik pertama hanya bila lelucon itu sendiri hook-nya.)
7. **Mark timing** for voice: a beat before the punch (`...` or a line break), nothing after.

## Joke forms that work on video

| Form | Use for |
|---|---|
| Deadpan narration over absurd facts | History, science, true crime (playful-safe) |
| The aside | A quick under-the-breath line after a serious beat |
| Act-out | Playing both sides of a conversation |
| Visual gag | The picture contradicts the narration ("perfectly safe", over a cracking tank) |
| Running gag | A detail repeated across the video, escalating each time |
| Anti-joke | A setup for a big punch that lands flat on purpose; only works after real jokes |
| Escalating list | Three or more absurd examples, the last the most ridiculous |

Wordplay and puns rarely land on video unless the visual sells them.

## Output

Jokes as lines ready to drop into a script, each with a one-word mechanism tag, then two or three alternates for the strongest. If writing a full comedic script, use the production format from `script-writing`. (Adaptasi script agent: format produksi = format naskah INTI, bukan `script-writing`.)

## Voice floor

Plain words. Specific nouns. Say it once. Profanity per profile, and in comedy it often lands best on the punch word itself. Full rules: the `human-writing` skill. (Adaptasi script agent: profanity = NOL untuk script agent; aturan suara → `cc-humanizer` + `cc-stop-slop`.)

## Pemetaan ke format naskah INTI (script agent)

- **Example Lane (TC):** Toink sebagai pemeran utama; premis dari kelakuan
  Toink sehari-hari; eskalasi cepat (konflik masuk cepat, 2–3 menit/part,
  150 kata/menit); running gag dicatat di `CATATAN KONTINUITAS` dan
  dibayar di part yang sama atau part berikutnya yang dicatat namanya.
- **Example Lane (TK):** absurd sehari-hari; kekacauan kecil membesar lewat
  eskalasi bertahap; punchline jelas di akhir tiap scene/part; visual gag
  ditulis eksplisit di field `Visual:` scene (gambar bertentangan dengan
  narasi).
- **Penempatan lelucon di scene:** tiap lelucon diberi tag mekanisme
  satu kata (mis. `misdirection`, `rule-of-three`, `callback`,
  `escalation`) sebagai komentar di draf kerja; tag TIDAK masuk ke file
  naskah final (file final hanya berisi format INTI).
- **Timing TTS:** jeda sebelum punch ditulis `...` atau jeda baris di
  dialog; kata punch di akhir kalimat; baca keras saat QC untuk uji
  timing.
- **QC komedi sebelum kirim (tambahan dari checklist INTI):** tiap
  punchline masuk akal bila dibaca mundur (logika, bukan acak); tidak
  ada lelucon yang dijelaskan; tidak ada punchline yang menyasar agama,
  nabi/tokoh suci, SARA, korban, atau unsur dewasa; running gag yang
  ditanam sudah dibayar atau dicatat part pembayarnya.
