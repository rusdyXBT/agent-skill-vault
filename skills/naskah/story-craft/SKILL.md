<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: story-craft
description: 'This skill should be used when the user wants a story, a plot, a narrative, an outline, a structure for a video, short, film, animation, ad or documentary, when content feels flat, random, boring or like a list of facts, or when they ask why a story is not working — including Indonesian short-video scripts (naskah): build the story underneath the script as a beat sheet where every beat changes something, beats joined by but/therefore, for the 6 lanes (Example Lane, Example Lane, Example Lane, Example Lane, Example Lane, Example Lane). Output is a beat sheet, not prose; the words are written by script-writing (same repo, not yet installed) or, until then, by the script agent writing skills. See Adaptasi script agent.'
---

# Story Craft — Beat Sheet Naskah (script agent)

## Overview

Logika cerita dari novincode (`novincode/creator-skills`,
`skills/story-craft/SKILL.md`, lisensi MIT, diaudit 2026-12-11): sebuah
cerita adalah seseorang yang menginginkan sesuatu, ada yang menghalangi,
dan ada perubahan. Tanpa perubahan, yang ada hanya daftar kejadian.
Tugas skill ini adalah menemukan perubahan itu dan membangun setiap beat
supaya mendorong ke arahnya. Output-nya **beat sheet, bukan prosa**:
`hook-craft` menulis pembuka, `script-writing` menulis kata-kata
(keduanya satu repo dengan skill ini; belum terpasang di script agent —
lihat Adaptasi).

Sumber hulu diverifikasi 2026-12-11: repo `novincode/creator-skills` ada
(24 skill ditemukan saat `npx skills add`), path skill
`skills/story-craft`, SKILL.md hulu 82 baris diambil utuh via
`raw.githubusercontent.com` dan disalin verbatim di bawah (bagian "Isi
hulu"), plus 4 file referensi (frameworks 72, formats 86, psychology 67,
diagnostics 29 baris) disalin verbatim ke `references/`.

Audit: AMAN. Isi hulu murni prosa metodologi bercerita, tanpa perintah
shell, tanpa fetch/kirim data, tanpa kredensial, tanpa URL sama sekali,
tanpa instruksi tersembunyi, tanpa exfiltrasi. Satu-satunya rujukan
eksternal adalah `.creator/profile.md` (aturan profanity) dan skill
`human-writing` — keduanya tidak ada di script agent dan diganti oleh
Adaptasi di bawah.

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan. INTI v2
(`~/workspace/user/files/AGENT-NASKAH-INTI__2.md`) menang atas skill ini
bila bertentangan.

- **Output beat sheet, bukan prosa.** story-craft hanya menyusun beat
  sheet internal (premis, five-second moment, tabel beat, ending).
  Beat sheet ini kerja internal script agent — file yang dikirim ke
  editor tetap satu file naskah `.md` format INTI
  (`NSK-YYMMDD-KODE-NN`). Kata-kata naskah ditulis sesudah beat sheet
  lolos uji belok (langkah 5 hulu), bukan sebelum.
- **Tiap beat harus berubah.** Setiap beat punya kolom Turn
  (dari → ke): aman → terancam, tidak tahu → tahu, dan seterusnya.
  Beat yang dari = ke dipotong, bukan dipertahankan. Uji ini berlaku
  per SCENE naskah, bukan cuma per naskah.
- **Hubungkan dengan "tapi / oleh karena itu", jangan "lalu".**
  Baca beat-beat disambung "tapi" (konflik) atau "oleh karena itu"
  (konsekuensi). Sambungan yang hanya bisa "lalu" adalah beat mati:
  perbaiki atau potong. Ini uji wajib sebelum naskah ditulis.
- **Pasangan alami: script-writing (satu repo).** Hulu menyerahkan
  beat sheet ke `script-writing` untuk kata-kata dan ke `hook-craft`
  untuk pembuka. Keduanya belum terpasang di script agent. Sampai ada
  perintah owner memasangnya: hook dikerjakan hook-machine +
  vyralcontent + copywriting (sudah terpasang), kata-kata dikerjakan
  Humanizer/cc-humanizer + anti-slop/cc-stop-slop + humanize-audio
  (sudah terpasang). Jangan mengarang bahwa script-writing sudah ada.
- **Jangan pakai wawancara interaktif.** Prosedur hulu langkah 1
  ("Ask, or offer three candidate premises") dan langkah 8 ("ask for
  the real moment") TIDAK dijalankan harfiah. INTI menetapkan brief
  yang kurang jelas ditanyakan ke owner **sekali, sekalian semua yang
  kurang**, lalu satu sesi fokus satu lane sampai selesai termasuk QC.
  Owner tidak diminta memilih premis atau beat demi beat. Susun 2–3
  kandidat premis **internal** dari riset + ledger + bible lane, pilih
  satu dengan alasan tertulis di `CATATAN KONTINUITAS`, lanjut. Untuk
  LS/KH/FU jangan minta momen pribadi owner — pakai sumber A/B; fiksi
  dilabeli, kisah tanpa sumber = jangan pakai.
- **Beat → scene/part naskah.** Satu beat = satu SCENE naskah INTI
  (atau satu gerakan di dalam scene bila scene-nya panjang). Kolom
  "Est. time" di beat sheet hulu diganti estimasi durasi INTI +
  jumlah kata ucapan, dihitung dengan kata/menit per lane: LS 120,
  KH 125, SH 110, TC 150, TK 150, FU 150. Beat yang tidak muat dalam
  durasi target lane dipecah jadi dua beat/scene, atau dipotong —
  jangan memanjangkan naskah demi menghabiskan beat.
- **Struktur per format/lane (peta cepat hulu, disesuaikan INTI):**
  - Short 15–60 dtk = Hook → satu belokan → button: satu perubahan
    saja. Cocok untuk KH hadits/doa 60–90 dtk dan FU 60–90 dtk.
  - Explainer/esai = ABT (And, But, Therefore): cocok untuk FU
    (fakta → masalah/pertanyaan → jawaban yang meluruskan).
  - YouTube long-form = mystery chain: cocok untuk SH multi-part
    (pertanyaan → penyelidikan → reveal yang membuka pertanyaan
    lebih besar, cliffhanger di akhir part).
  - Personal story = Storyworthy: cocok untuk true story KH.
  - Short animation tanpa dialog = Story Spine atau Kishōtenketsu:
    cocok untuk TC/TK (animasi maskot, visual, twist).
  - Feature/episodik = Story Circle atau beat sheet: cocok untuk
    seri LS multi-part dan SH berseri.
  - Naskah multi-part (LS/TC/TK 2–3 mnt/part, SH 2–3 mnt/part):
    belokan bersarang — satu belokan besar per part + satu belokan
    kecil per scene. Jangan memaksa struktur film 15-beat ke Short
    40 detik, dan jangan memampatkan cerita 3 menit ke satu belokan.
- **Bentrok dengan INTI — INTI menang:**
  1. Hulu aturan 7: "Show the meaning, don't state it. No closing
     moral." TIDAK berlaku. Format INTI wajib `PENUTUP + hikmah /
     punchline 1 kalimat`: LS/KH hikmah, TC/TK punchline, SH
     cliffhanger, FU kesimpulan singkat. Akhir tetap harus
     mengejutkan dan tak terelakkan (ditanam lebih awal), tapi
     hikmah/punchline tetap ditulis eksplisit di naskah.
  2. Hulu "Profanity per `.creator/profile.md`" TIDAK berlaku:
     register INTI, aman ditonton keluarga, tanpa kata kasar di
     semua lane.
  3. Hulu "Voice floor ... Full rules: the `human-writing` skill"
     TIDAK berlaku: human-writing belum terpasang; ganti
     Humanizer/cc-humanizer + anti-slop/cc-stop-slop +
     humanize-audio (jeda/nada TTS-ready).
  4. Hulu `references/formats.md` menyebut pace bicara ~150 kata/
     menit: TIDAK dipakai mentah — pakai kata/menit per lane INTI
     di atas. Estimasi durasi jauh di luar target lane = preflight
     FAIL.
  5. Hulu aturan 8 "Never invent facts about real people or
     events" SELARAS dengan INTI, dan diperketat: klaim LS/KH/FU
     wajib sumber peringkat A/B, C tidak dipakai, hadits dhaif/
     maudhu' dilarang, wajah nabi/tokoh suci tidak ditampilkan.
     Fiksi (TC/TK/SH orisinal, folklor) dilabeli fiksi, jangan
     diklaim kisah nyata.
- **Overlap dengan skill yang sudah terpasang — tetap dipasang atas
  perintah owner, dengan pembagian kerja ini:**
  - `premise-workshop` → merumuskan premis (langkah 1 hulu) sebelum
    beat sheet; story-craft memakai premis itu, bukan merumuskan
    ulang dari nol.
  - `plot-structure` → arc cerita, plot point, setup/payoff,
    timeline naratif, dan pacing tingkat naskah (model three-act,
    hero's journey, Story Circle, Snowflake). story-craft TIDAK
    mengambil alih arc/timeline; ia menguji tiap beat berbelok dan
    tersambung tapi/oleh karena itu.
  - `writing-beats` → merakit riset menjadi naskah beat demi beat
    dengan grounding konsep (satu konsep di-grounding sebelum beat
    berikutnya bersandar padanya). story-craft TIDAK mengambil alih
    grounding; ia menambah uji belok, five-second moment, dan
    pemilihan struktur per format.
  - `scene-craft` → hasil scene (outcome tiap scene, hook part);
    story-craft merencanakan beat, scene-craft mengeksekusi scene.
  - `genre-craft` → isi/aturan genre per lane; story-craft netral
    genre, hanya menguji perubahan dan sambungan.
  - Ringkasnya: premise-workshop (premis) → story-craft (beat sheet
    + uji belok + struktur) → plot-structure (arc/timeline) →
    writing-beats (grounding + rakitan) → scene-craft (scene) →
    script-writing, belum ada (kata-kata; sementara Humanizer +
    anti-slop). Bila dua skill memberi jawaban beda soal satu beat,
    yang menang adalah uji hulu ini: beat berbelok + tersambung
    tapi/oleh karena itu + pertanyaan terbuka terjaga.
- **Diagnosa cerita macet** pakai `references/diagnostics.md`
  (gejala → penyebab → perbaikan), dengan catatan: baris "Feels
  preachy — Delete the moral" TIDAK berlaku untuk LS/KH (hikmah
  wajib); yang dihapus adalah ceramah kaku yang menggantikan
  perubahan tokoh, bukan hikmah penutupnya.
- **Tidak ada CLI, tidak ada perintah shell** di skill ini. Semua cek
  dilakukan manual dengan ledger (`~/workspace/agent-naskah/
  ledger.md`) dan character bible lane
  (`~/workspace/agent-naskah/bible-<lane>.md`). Beat sheet internal
  dicatat ringkas di `CATATAN KONTINUITAS` naskah (premis 1 kalimat
  + five-second moment + beat yang dipotong, bila ada).

## Isi hulu (verbatim, novincode/creator-skills, MIT)

# Story Craft

A story is someone who wants something, something in the way, and a change. Without the change you have a list of events. Your job is to find the change and build every beat so it pushes toward it.

You hand off a **beat sheet**, not prose. `hook-craft` writes the opening, `script-writing` writes the words.

## The floor

1. **Somebody wants something.** A person, a company, a city, the viewer. If nobody wants anything, nothing is at stake.
2. **Every beat turns.** Something is different at the end of each beat than at the start: better or worse, known or unknown. A beat that turns nothing gets cut [C; McKee's "value shift"].
3. **But / therefore, never "and then".** Beats connect by cause and conflict. "And then" is a list. [C; Parker & Stone]
4. **Stakes are specific and personal.** "Everything was at risk" is nothing. "Her kid was on that street" is something.
5. **Start late, leave early.** Enter each scene as close to the turn as you can. Leave the moment it lands.
6. **The ending is surprising and inevitable.** Unexpected in the moment, obvious in hindsight because you planted it.
7. **Show the meaning, don't state it.** No closing moral. The last image does the work.
8. **Never invent facts about real people or events.** Fiction is fine when it's labeled. If the user needs a personal story, ask for the real moment; don't make one up.

## Procedure

1. **Find the premise.** One sentence: *[who] wants [what], but [obstacle], so [action], and [change].* If you can't fill it, you don't have a story yet. Ask, or offer three candidate premises.
2. **Find the five-second moment.** The instant where something changes in someone. Everything else exists to set it up and pay it off [C; Matthew Dicks, *Storyworthy*].
3. **Pick the structure for the format** ([references/formats.md](references/formats.md)). Short = one turn. Long-form = nested turns. Film = acts. Don't force a 15-beat film structure onto a 40-second Short.
4. **Draft the beats.** One line each: what happens, what turns, what the audience now wants to know.
5. **Run the but/therefore pass.** Read the beats joined by "but" or "therefore". Any join that only works with "and then" is a dead beat. Fix or cut.
6. **Check the open questions.** At every beat, there should be at least one question the viewer wants answered. Map where each opens and closes ([references/psychology.md](references/psychology.md)).
7. **Test the ending.** Does it pay off the opening question? Is it planted earlier? Could you cut the last line and lose nothing? Then cut it.
8. **Diagnose if stuck** with [references/diagnostics.md](references/diagnostics.md): symptom → cause → fix.

## Output: the beat sheet

```markdown
## Beat sheet: <title>
Premise: <who wants what, but, so, change>
Format: <Short 45s | YouTube 12m | short film 5m | ...>   Structure: <name>
Five-second moment: <the instant of change>
Open question at start: <what the viewer wants to know>

| # | Beat | Turn (from → to) | Question opened / closed | Est. time |
|---|------|-------------------|--------------------------|-----------|
| 1 | ...  | safe → threatened | opens: will it hold?     | 0:00–0:05 |

Ending: <final image or line> — planted at beat <n>
```

Keep beats to one line. If a beat needs a paragraph, it's two beats.

## Choosing a structure (quick map)

| Format | Default structure | Why |
|---|---|---|
| Short (15–60 s) | Hook → one turn → button | Room for exactly one change |
| Explainer / essay | ABT (And, But, Therefore) | Turns information into a problem and an answer |
| YouTube long-form | Mystery chain: question → investigation → reveals that open bigger questions | Keeps loops open for minutes |
| Personal story | Storyworthy: start opposite the ending, build to the five-second moment | Change in a person is the payload |
| Short animation, no dialogue | Story Spine or Kishōtenketsu | Simple, visual, twist-friendly |
| Feature or episodic | Story Circle or a beat sheet | Character change across acts |

All frameworks with when-to-use and traps: [references/frameworks.md](references/frameworks.md).

## Voice floor (for any prose you write here)

Plain words. Payload first. Name concrete things. Say it once. No moral at the end. Profanity per `.creator/profile.md`. Full rules: the `human-writing` skill.

## References

| File | Read when |
|---|---|
| [references/frameworks.md](references/frameworks.md) | Choosing or explaining a structure |
| [references/formats.md](references/formats.md) | Building beats for a specific format and length |
| [references/psychology.md](references/psychology.md) | Why stories hold attention; open loops; graded evidence |
| [references/diagnostics.md](references/diagnostics.md) | A story isn't working and you need to know why |
