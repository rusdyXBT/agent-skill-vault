<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: narrative-nonfiction-writing
description: 'Plan and write narrative nonfiction such as memoir, biography, history, reportage, and real-event storytelling. Use when the project combines factual research with narrative scenes, timelines, interviews, archives, memory, interpretation, or real people. Satu-satunya skill biografi/true-story/human-interest script agent: KH true story Islami, FU berbasis kisah nyata, LS berbasis kisah tokoh (bukan fiksi). True crime, tuduhan, dan orang bernama: route ke fact-checker.'
---

# Narrative Nonfiction Writing

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan. Aturan INTI v2 (`~/workspace/user/files/AGENT-NASKAH-INTI__2.md`)
menang mutlak atas skill ini.

- **Satu-satunya skill biografi / true-story / human-interest script agent.**
  Dipakai untuk: **KH** (Example Lane) true story Islami, **FU** (Example Lane)
  berbasis kisah nyata, dan **LS** (Example Lane) berbasis kisah tokoh —
  bukan fiksi. Jangan dipakai untuk lane lain kecuali naskahnya memang
  berbasis kisah nyata yang terdokumentasi.
- **Setiap klaim dipisah dan dilabeli** sebelum naskah ditulis:
  fakta terdokumentasi / memori wawancara / inferensi / rekonstruksi /
  scene craft — dan dicatat di evidence-map (`references/evidence-map.md`).
  Klaim tanpa label = klaim belum siap pakai.
- **Petakan ke peringkat A/B/C INTI:** A/B dipakai, C tidak dipakai.
  Evidence-map `confidence` hulu dipetakan ke peringkat ini: high → A
  (primer atau terkoroborasi kuat), medium → B (kredibel tapi parsial),
  low/unknown → C (jangan dipakai sebagai fakta; tulis ulang sebagai
  pertanyaan riset atau buang).
- **Rekonstruksi dramatis sirah tanpa sumber DILARANG.** Scene yang tidak
  ada sumbernya tidak boleh ditulis seolah terjadi. Bila sebuah adegan
  harus direkonstruksi demi alur, tandai eksplisit sebagai rekonstruksi
  dan sebut sumber terdekatnya; tanpa sumber terdekat, adegan itu dibuang.
- **Jangan mengarang dialog nabi/sahabat seolah kutipan asli.** Dialog
  tokoh suci hanya boleh dari sumber A/B yang bisa dicek (kitab + nomor);
  tanpa itu, pakai narasi tidak langsung ("dikisahkan bahwa...") dan
  jangan menaruh kata-kata di mulut mereka.
- **Jangan mengarang ayat, hadits, atau kutipan.** Ayat wajib sebut
  surah + nomor dan disalin dari API/mushaf, bukan ingatan; hadits wajib
  sahih/hasan + perawi/kitab/nomor yang bisa dicek; derajat tidak jelas =
  jangan pakai (lihat aturan API Qur'an & hadits script agent).
- **Jangan klaim fiksi sebagai kisah nyata.** Bila naskah memakai unsur
  dramatisasi, labeli di naskah/caption mana bagian fakta dan mana bagian
  rekonstruksi. Tanpa wajah nabi/tokoh suci (LS/KH).
- **DILARANG untuk kisah nyata yang ada korbannya, true crime, tuduhan,
  atau orang bernama** — route ke `fact-checker` (terpasang). Catatan:
  `high-stakes-book-review` yang dirujuk hulu TIDAK terpasang di
  script agent, jadi rujukan route hulu ke skill itu diganti
  `fact-checker`. Bila fact-checker menyatakan klaim tidak terdukung,
  klaim itu dibuang, bukan dipertahankan dengan bahasa yang lebih halus.
- **Komplementer `fact-checker`, bukan penggantinya.** Skill ini menyusun
  narasi dari fakta; fact-checker memverifikasi klaim-klaimnya sebelum
  naskah lolos preflight. Urutan kerja: riset + evidence-map (skill ini)
  → draf naskah → fact-checker → preflight.
- **Pemetaan istilah:** `chapter`/`book` → scene/part naskah pendek;
  `book-blueprint` → ledger lane (`~/workspace/agent-naskah/ledger.md`)
  + character bible lane (`~/workspace/agent-naskah/bible-<lane>.md`);
  `interview` → wawancara/narasumber bila ada, bila tidak ada maka
  arsip dan sumber tertulis; naskah akhir tetap mengikuti format INTI
  (TTS-ready, hook 3 detik, durasi per lane, caption maks 400 karakter,
  hashtag maks 5) dan dikirim sebagai file `.md` ke topik Telegram 761.
- Contoh berbahasa Inggris di referensi dipertahankan apa adanya; saat
  menulis naskah, terapkan dalam Bahasa Indonesia.

## Workflow

Build narrative momentum without losing factual accountability. Separate documented fact, interview memory, author inference, reconstruction, and scene craft.

Read:

- `references/narrative-nonfiction-playbook.md` for structure
- `references/evidence-map.md` for fact-to-source mapping
- `references/interview-archive-plan.md` for interviews and archives

Route to `high-stakes-book-review` for true crime, allegations, named people, private facts, politics, vulnerable groups, or sensitive history. (Catatan script agent: skill itu tidak terpasang — route ke `fact-checker`. Lihat Adaptasi script agent di atas.)

## Output Contract

End with:

```markdown
## Narrative Spine

- Central person/event:
- Dramatic question:
- Time span:
- Narrative frame:

## Evidence Map

| claim/event | source | confidence | gaps | action |
|---|---|---|---|---|

## Interview Plan

- Interviewees:
- Consent needs:
- Questions:

## Timeline

## Risk Register
```
