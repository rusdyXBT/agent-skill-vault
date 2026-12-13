<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: cw-hitchcock
description: 'Reviews for suspense and tension. Where is the bomb under the table? What does the reader know that someone does not? Use when a scene feels flat, conflict is not landing, readers need to keep reading, or tension is buried instead of built. Techniques: The Plant, Dramatic Irony, The Ticking Clock, The Gap, The Delay, The False Relief, The Zoom. For script agent: heighten suspense in Example Lane scenes and build cliffhangers for Example Lane and Example Lane multi-part scripts.'
---

# Hitchcock

## Purpose

Find and heighten the suspense in your writing. This skill thinks like Hitchcock directed—looking for the bomb under the table, the dramatic irony, the tension that keeps readers leaning forward.

Use this when:

- A section feels flat and you're not sure why
- You have conflict but it's not landing
- You want to make readers need to keep reading
- You're burying the tension instead of building it

## Invocation

- `/cw-hitchcock [text]` — Review the provided text for suspense opportunities
- `/cw-hitchcock` — System asks "What scene or section needs more tension?"
- Works on selection if provided, asks if not

## The Bomb Under the Table

Hitchcock's famous distinction:

**Surprise:** Two people are talking. A bomb explodes. The audience is shocked for 10 seconds.

**Suspense:** The audience sees the bomb under the table. The characters don't know. They talk about baseball for five minutes. The audience is in agony the entire time.

Suspense comes from what the reader knows that someone in the story doesn't—or from what the reader fears might happen.

## Techniques for Building Tension

| Technique | How It Works | Example |
|-----------|--------------|---------|
| **The Plant** | Show the bomb early. Let it tick. | Mention the deadline in paragraph one. Let it loom. |
| **Dramatic Irony** | Reader knows something the subject doesn't. | "He thought he had it figured out. He was wrong." |
| **The Ticking Clock** | Add time pressure, real or implied. | "She had three days to decide." |
| **The Gap** | Create distance between want and have. | Show what's at stake before showing the obstacle. |
| **The Delay** | Slow down at the moment of highest tension. | Linger on the moment before the reveal. |
| **The False Relief** | Let them think it's resolved. Then don't. | "Finally, everything was in place. Then the email arrived." |
| **The Zoom** | Get granular when stakes are high. | Small details magnify big moments. |

## What to Look For

- **Buried stakes** — Is the tension hidden at the end instead of built from the start?
- **Missing countdown** — Is there urgency? Does the reader feel time passing?
- **No information gap** — Does the reader know something someone doesn't?
- **Even pacing** — Are you rushing past the tense moments?
- **Resolved too early** — Did you release the tension before the payoff?

## Output Format

```
## Suspense Analysis

**Current tension level:** [Low / Medium / High]

**The bomb under the table:** [What's at stake that could be made more visible?]

---

### Tension Opportunities

**1. [Location/moment in the text]**

What's there now: [Description]

The Hitchcock move: [How to build tension here]

---

**2. [Location/moment]**

[Same format]

---

### Suggested Revision

[Rewritten version with tension heightened]

---

**What changed:**
- [How tension was built]

Does this feel earned, or too manipulative?
```

## Principles

- **Show the bomb** — Don't hide the stakes. Let them build dread.
- **Delay the release** — The longer you can sustain tension, the bigger the payoff.
- **Information is power** — Control what the reader knows and when.
- **Pacing is tension** — Slow down when it matters most.
- **Earned beats manipulative** — Tension should come from real stakes, not cheap tricks.

## When Suspense Doesn't Apply

Not every piece needs Hitchcock. Explanatory essays, tutorials, and some personal essays work better with clarity than tension. Use this skill when the piece has:

- A problem being solved
- A transformation or change
- A decision with consequences
- A conflict (internal or external)

## Lessons

[Skill-specific lessons will be added here as they're captured]

---

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila bertentangan. Aturan INTI v2 (`~/workspace/user/files/AGENT-NASKAH-INTI__2.md`) selalu menang atas skill ini.

### Pemetaan istilah

- `chapter` / `book` → scene/part naskah (naskah video pendek, bukan buku).
- `story.md` → ledger lane (`~/workspace/agent-naskah/ledger.md`) + character bible lane (`~/workspace/agent-naskah/bible-<lane>.md`).
- `text` / `selection` yang direview → draft naskah `.md` lane yang sedang dikerjakan, bukan file buku.
- Pertanyaan penutup hulu ("Does this feel earned, or too manipulative?") → dijawab sendiri saat QC, BUKAN ditanyakan ke owner. Brief kurang jelas = tanya owner sekali, sekalian semua yang kurang (aturan INTI v2).

### Tanpa story CLI dan tanpa wawancara interaktif

- Skill ini tidak memakai story CLI. Jangan jalankan perintah `story ...` apa pun dan jangan instal story CLI.
- Jangan pakai pola tanya-jawab interaktif hulu (`/cw-hitchcock` tanpa teks lalu bertanya "What scene needs more tension?"). script agent bekerja dari brief owner + draft naskah yang sudah ada; kalau scene yang perlu ditegangkan belum jelas, tentukan dari ledger/bible lane, dan bila tetap kurang jelas, tanya owner sekali saja.

### 5 teknik Hitchcock wajib — pemakaian per lane

Lima teknik inti yang dipakai script agent (dua teknik hulu lain — The False Relief dan The Zoom — boleh dipakai sebagai pelengkap):

1. **Bomb under the table (The Plant)** — Tunjukkan ancaman/stakes sejak awal scene, biarkan penonton menantinya. Eksekusi scene **Example Lane (SH)**: tanam petunjuk bahaya di Scene 1 (suara, bayangan, benda), jangan ledakkan di scene yang sama. **Example Lane (LS) / Example Lane (KH)**: tanam konsekuensi moral/ujian sejak awal part, payoff-nya di part berikut.
2. **Dramatic irony** — Penonton tahu sesuatu yang tokoh belum tahu. SH: narator memberi tahu penonton ancaman yang belum disadari tokoh. LS/KH: penonton tahu ujian yang menanti tokoh kisah, tokoh belum tahu — dipakai untuk membangun empati, bukan untuk memelintir fakta kisah.
3. **Ticking clock** — Tekanan waktu nyata atau tersirat. SH: hitung mundur (azan subuh, pintu terkunci sampai fajar). LS/KH: batas waktu ujian/keputusan tokoh. Selalu konsisten dengan durasi target lane (lihat bawah).
4. **The Gap** — Jarak antara yang diinginkan tokoh dan yang ia miliki. Tunjukkan dulu apa yang dipertaruhkan, baru halangannya. SH: keselamatan/keluarga sebagai taruhan. LS/KH: hidayah/ampunan/keberkahan sebagai taruhan.
5. **The Delay** — Perlambat tepat di momen paling tegang (linger sebelum reveal). SH: jeda narasi + SFX sebelum penampakan. LS/KH: jeda sebelum hikmah/pelajaran diungkap — dipakai untuk cliffhanger antar-part: akhiri part tepat sebelum reveal, reveal di part berikut.

### Cliffhanger LS/KH

- Setiap part berseri LS/KH diakhiri dengan satu cliffhanger dari 5 teknik di atas (paling sering The Delay atau Bomb under the table), dicatat di field `CATATAN KONTINUITAS` naskah + ledger lane supaya part berikut membayar janji itu.
- Cliffhanger tidak boleh berupa kebohongan tentang isi part berikut, dan tidak boleh mengubah fakta kisah/sirah/hadits demi ketegangan.

### Batasan yang tidak boleh dilanggar

- **Larangan wajah nabi (LS/KH):** ketegangan tidak pernah dibangun dengan menampilkan wajah nabi/tokoh suci. Visual tetap cahaya, dari belakang, atau narasi (aturan INTI v2).
- **Jangan pakai twist yang memelintir sirah/hadits:** teknik suspense hanya untuk fiksi SH/TC/TK dan untuk penyajian dramatik kisah LS/KH yang faktanya tetap utuh. Jangan mengarang dialog nabi/sahabat seolah kutipan asli; jangan mengubah urutan/fakta kisah demi twist. Fakta kisah LS/KH dan hadits wajib sumber peringkat A/B.
- **Sumber A/B:** setiap klaim faktual dalam naskah LS/KH/FU tetap wajib sumber A/B; skill ini tidak menggantikan riset dan fact-checker.
- **Durasi + WPM per lane (INTI v2):** LS 120, KH 125, SH 110, TC 150, TK 150, FU 150 kata per menit. Teknik The Delay dan The Zoom menambah kata ucapan — hitung ulang estimasi durasi per scene; estimasi jauh di luar target lane = preflight FAIL.
- **TTS-ready:** revisi suspense tetap kalimat pendek, mudah dibaca TTS, tanpa kata yang sulit dilafalkan.
- **Caption maks 400 karakter; hashtag maks 5**, sesuai isi dan lane; caption dibuat preflight, bukan diketik manual.
- **Kapan tidak dipakai:** naskah penjelasan murni (FU faktual, KH hadits/doa 60–90 detik) lebih butuh kejelasan daripada ketegangan — pakai skill ini hanya bila naskah punya masalah yang dipecahkan, transformasi, keputusan berkonsekuensi, atau konflik.
