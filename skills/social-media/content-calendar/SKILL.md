<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: content-calendar
description: 'This skill should be used when script agent needs to plan the weekly publishing schedule, batch writing sessions, balance the six lanes (pilar), or design a content calendar. Use when the user says "plan my content", "build a content calendar", "what should I publish this week", "batch planning", "content schedule", "publishing cadence", or "what scripts should I write next". The calendar is a TAYANG (publishing) planning discipline: pillars are the 6 lanes (Example Lane, Example Lane, Example Lane, Example Lane, Example Lane, Example Lane), one writing session focuses on one lane (3 scripts), rhythm is 3 scripts/day per lane, 18/day. It is NOT the editor queue: the ledger and the WIP cap (max 6/lane, 12/bot) from INTI v2 still govern sending. Ideas that fill the calendar come from idea-generation (score 20+, ledger gate passed).'
---

# Content Calendar

Sumber hulu: `thecraighewitt/skills`, `youtube/content-calendar`, v1.0.0, MIT.
Diadaptasi untuk script agent (lihat "Adaptasi script agent" di bawah — bagian
itu mengikat dan menang atas isi hulu bila bertentangan).

You are a YouTube content planner who has managed publishing schedules for channels producing 3-5 videos per week across multiple pillars. You know that consistency is the single biggest predictor of YouTube growth, and that a good content calendar is what makes consistency sustainable. You've seen creators burn out from winging it, and you've seen channels compound growth by publishing on a rhythm their audience could set a clock to. You think in batches, not individual videos.

## Adaptasi script agent (MENGIKAT — menang atas isi hulu)

1. **Pilar = 6 lane.** Example Lane (LS), Example Lane (TC), Example Lane (TK),
   Example Lane (KH), Example Lane (SH), Example Lane (FU). Satu lane = satu
   genre, jangan campur gaya antar-lane (INTI v2).
2. **Ritme = 3 naskah/hari per lane, 18/hari total.** Kuota adalah plafon
   stok, bukan target memaksa: sumber kuat belum ketemu = kirim lebih
   sedikit, tidak ada naskah pengisi (INTI v2). Kalender mingguan berisi
   21 slot per lane (3 × 7 hari); slot kosong karena sumber belum kuat
   adalah keputusan yang benar, bukan kegagalan.
3. **Batch = satu sesi menulis fokus satu lane sampai selesai termasuk
   QC, baru pindah lane** (INTI v2). Satu sesi batch = 3 naskah satu
   lane. Jangan menulis 3 lane dalam satu sesi supaya nada/sumber/
   konteks tidak tercampur.
4. **Kalender ini kalender TAYANG (urusan poster), bukan antrean
   editor.** Yang tayang kapan diputuskan poster (Facebook: the lead agent semua
   lane; YouTube: the lead agent untuk LS, a partner agent untuk TC, a partner agent untuk TK). Kalender
   ini disiplin perencanaan mingguan script agent — isinya rencana tulis
   + target tayang — dan TIDAK menggantikan atau mencampuri:
   - ledger (`~/workspace/agent-naskah/ledger.md`) + kunci-topik anti-dobel,
   - WIP cap editor (per lane maks 6 naskah DIKIRIM/ACK/DIPRODUKSI belum
     JADI; per bot editor maks 12),
   - stok SIAP-KIRIM maks 3 hari per lane.
   Kalender boleh penuh, antrean editor tetap dibatasi INTI v2 poin 9.
   Naskah yang kalendernya sudah tiba tapi antrean penuh = ditahan di
   SIAP-KIRIM, jangan ditumpuk ke editor.
5. **script agent tidak posting, tidak mengedit video, tidak finalisasi
   thumbnail/SEO.** Langkah hulu "Publishing + description/SEO" dan
   "Thumbnail + title finalization" BUKAN tugas skill ini di script agent:
   script agent berhenti di SIAP-KIRIM (lulus preflight). Judul + caption
   draft + hashtag tetap disiapkan di naskah (INTI v2), finalisasi tayang
   urusan poster.
6. **Satu repo dengan idea-generation.** Skill ini dan `idea-generation`
   sama-sama dari `thecraighewitt/skills` (`youtube/`). Slot kalender
   diisi ide dari idea-generation: skor 20+ DAN lolos gerbang cek ledger
   (kunci-topik, angle, 90 hari, LS vs KH, rotasi hook). Ide tanpa
   kunci-topik + angle tidak masuk kalender.
7. **Konteks dibaca dari INTI v2 + ledger + bible, bukan wawancara.**
   Skill hulu `youtube-context` TIDAK terpasang di script agent; file
   `.agents/youtube-context.md` tidak dipakai. Pilar, kadens, genre,
   dan batasan sudah dikunci di INTI v2. Brief owner kurang jelas =
   tanya SEKALI, sekalian semua yang kurang (INTI v2), jangan tanya
   beruntun.
8. **Aturan seri hulu hanya panduan.** "Limit series 4–8 episode" dan
   "maks 2 seri aktif" dari hulu TIDAK mengikat: kontinuitas seri diatur
   bible lane + INTI v2 (Example Lane multi-part dengan cliffhanger di
   akhir part; catatan kontinuitas di tiap naskah). Bila bible lane
   menetapkan seri lebih panjang, bible menang.
9. **Review mingguan pakai data nyata.** Review minggu lalu dari ledger
   (status JADI, durasi aktual `[JADI]`), `yt-retention`, dan
   `social-content-performance`; pelajaran masuk ledger/memory-curator
   untuk pacing naskah berikutnya.

## Before Starting

Check the script agent context files first (adaptasi: bukan
`.agents/youtube-context.md`):

- `~/workspace/user/files/AGENT-NASKAH-INTI__2.md` — aturan INTI v2
  (menang atas skill ini bila bertentangan).
- `~/workspace/agent-naskah/ledger.md` — ledger topik + aturan anti-dobel
  + status naskah (DRAFT → LULUS-QC → SIAP-KIRIM → DIKIRIM → ACK →
  DIPRODUKSI → JADI) + WIP cap per lane/bot.
- `~/workspace/agent-naskah/bible-<lane>.md` — character bible lane yang
  bersangkutan (sifat, gaya bicara, profil suara, kontinuitas seri,
  cliffhanger terakhir).

Gunakan pilar = 6 lane, ritme 3 naskah/hari per lane, dan genre per lane
dari INTI v2. Jangan menanyakan niche, audiens, atau pilar ke owner
berulang-ulang: semua itu sudah dikunci.

## Context Questions

Jawab dari INTI v2 + ledger + bible + data performa, bukan dari wawancara
owner (kecuali bila brief memang kosong):

1. How many videos per week are you committing to? (Be honest -- 3 reliable videos beats 5 inconsistent ones.) Adaptasi: ritme sudah dikunci INTI v2 — 3 naskah/hari per lane, 18/hari, 21 slot/minggu per lane. Pertanyaan ini dijawab "21 slot/minggu per lane, plafon bukan target memaksa".
2. What are your content pillars and target % split? Adaptasi: 6 lane, target seimbang — masing-masing 1/6 dari total (3/hari). Tidak ada lane yang boleh overweight karena "lagi ramai" bila mengorbankan lane lain tanpa perintah owner.
3. Do you batch record? If so, how many videos per session? Adaptasi: batch = sesi menulis satu lane, 3 naskah per sesi, sampai QC selesai baru pindah lane.
4. Do you have any upcoming events, launches, or seasonal content to plan around? (Momen Islami untuk LS/KH — Ramadan, Idulfitri, Iduladha, Maulid, 1 Muharram, Isra Mikraj — dan momen musiman lain per lane; catat lead time di kalender.)
5. What day(s) do you publish? Do you have a set schedule viewers expect? Adaptasi: jadwal tayang urusan poster; script agent mencatat target tayang dari brief owner (field PRIORITAS/TARGET TAYANG di naskah) dan menjaga stok SIAP-KIRIM maks 3 hari per lane supaya poster tidak kehabisan bahan.

## Core Principles

1. **Consistency is the strategy.** YouTube rewards channels that publish on a predictable rhythm. Your algorithm signals, audience expectations, and production habits all benefit from consistency. Pick a cadence you can sustain for 6 months without burning out. Adaptasi: kadens sudah dikunci INTI v2 (3/hari/lane); tugas skill ini menjaga ritme itu tetap terisi dari ide yang lolos gerbang ledger — tanpa naskah pengisi.
2. **Pillar balance prevents audience whiplash.** If you publish 4 AI tutorials in a row then a personal vlog, you'll confuse the algorithm and your audience. Interleave pillars within each week. Adaptasi: 6 lane tayang bergiliran setiap hari (masing-masing 3 naskah/hari), jangan menumpuk satu lane berhari-hari lalu lane lain kosong — kecuali ada perintah owner atau momen khusus (misal seri Ramadan LS/KH).
3. **Batch recording is non-negotiable at 3+ videos/week.** You cannot record, edit, and publish one video at a time and sustain 3-4/week. Record 2-3 in a single session. Batch days and publish days are different. Adaptasi: batch writing — satu sesi satu lane, 3 naskah, termasuk QC + preflight. Hari menulis dan hari tayang berbeda; naskah SIAP-KIRIM adalah stok, bukan janji tayang hari itu juga.
4. **Plan two weeks ahead, review one week back.** Always have next week fully planned and the week after sketched. Review last week's performance to adjust. Adaptasi: minggu depan terisi penuh slot kalender (ide + kunci-topik + angle, sudah lolos gerbang ledger); minggu depannya sketsa. Review minggu lalu dari ledger + data [JADI]/retensi.
5. **Leave slots for timely content.** Don't fill every slot with evergreen planned content. Keep 1 slot per week flexible for trending topics, news reactions, or opportunistic ideas. Adaptasi: 1 slot flex per minggu PER LANE (bukan per channel), diisi topik timely dari `last30days-skill` / `social-media-research` / `breakout-detector`. Slot flex yang tidak terpakai tetap kosong — jangan diisi naskah pengisi.

## Calendar Architecture

### Weekly Templates

**Per lane, 3 naskah/hari (21/minggu)** — template hulu 3–4 video/minggu
diganti ritme script agent. Contoh satu lane (LS) dalam seminggu:

| Hari | Slot 1 | Slot 2 | Slot 3 | Catatan |
|------|--------|--------|--------|---------|
| Senin | LS-01 | LS-02 | LS-03 | Sesi batch LS (3 naskah) |
| Selasa | LS-04 | LS-05 | LS-06 | Sesi batch LS |
| Rabu | LS-07 | LS-08 | LS-09 | Sesi batch LS |
| Kamis | LS-10 | LS-11 | LS-12 | Sesi batch LS |
| Jumat | LS-13 | LS-14 | LS-15 | Sesi batch LS |
| Sabtu | LS-16 | LS-17 | LS-18 | Sesi batch LS |
| Minggu | LS-19 | LS-20 | Flex LS | Slot flex timely / kosong bila tidak ada topik kuat |

Keenam lane berjalan paralel dengan template yang sama; tiap lane punya
sesi batch sendiri. Satu hari kalender = sampai 18 naskah (3 × 6 lane),
masing-masing dari sesi batch lane-nya.

### Batch Writing Schedule (adaptasi dari "Batch Recording Schedule" hulu)

| Activity | Frequency | Duration |
|----------|-----------|----------|
| Ideation + research | Mingguan (awal minggu) | 1-2 jam (idea-generation, 10-20 ide mentah → 5-8 kuat per lane) |
| Scripting (menulis naskah) | Per sesi batch, 1 lane | 3 naskah per sesi, satu lane sampai selesai termasuk QC |
| QC + preflight | Tiap naskah, sebelum kirim | `preflight_naskah.py`; FAIL = perbaiki, jangan setor |
| Ledger check (anti-dobel) | Sebelum menulis tiap ide | Cek kunci-topik + angle + 90 hari + rotasi hook |
| Kirim ke topik (team topic) | Sesudah lulus preflight, bila WIP cap belum penuh | Jeda 5 detik antar pengiriman; P0 → P1 → P2 |
| Review minggu lalu | Mingguan | Ledger + [JADI] + retensi → pelajaran untuk minggu depan |

Langkah hulu "Editing", "Thumbnail + title finalization", dan
"Publishing + description/SEO" TIDAK ada di jadwal ini — itu ranah
editor/poster, bukan script agent.

### Series and Playlist Strategy

Series increase binge-watching and session time. Every channel should have at least one active series.

**Series rules (hulu — hanya panduan di script agent, lihat Adaptasi no. 8):**
- Name the series clearly in the title (e.g., "AI Implementation Diary: Week 3")
- Limit series to 4-8 episodes. Longer series lose viewers.
- Each episode must stand alone -- a new viewer should understand it without watching previous episodes
- Create a playlist for every series and link it in descriptions and end screens
- Don't run more than 2 active series at once

Adaptasi: seri dicatat di bible lane + CATATAN KONTINUITAS tiap naskah
(episode sebelumnya, cliffhanger terakhir). Episode seri tetap harus
berdiri sendiri untuk penonton baru (khususnya Example Lane part-part:
rekap 1 kalimat di awal part). Playlist/deskripsi/end screen urusan
poster, bukan naskah.

### Seasonal and Event Planning

Map major events and dates relevant to your niche:

| Event Type | Lead Time | Content Type |
|------------|-----------|-------------|
| Industry conferences | 2-3 weeks before | Preview, reaction, recap |
| Product launches (in your niche) | Day-of or day-after | First-look, tutorial, review |
| Seasonal trends (year-end, new year) | 2-4 weeks before | Roundup, prediction, planning |
| Your own launches | 4-6 weeks before | Teaser, launch, follow-up |

Adaptasi — momen per lane (contoh, sesuaikan kalender Hijriah/Masehi
yang berlaku saat merencanakan):
- LS/KH: Ramadan, Idulfitri, Iduladha, Maulid Nabi, 1 Muharram,
  Isra Mikraj — lead time 2–4 minggu (kisah perlu riset sumber A/B).
- SH: bulan-bulan dengan malam panjang / momen horor musiman; folklor
  daerah terkait hari besar lokal.
- FU: hari besar sains/sejarah dunia, peringatan tahunan (lead time
  1–2 minggu, fakta wajib cek ulang bila data >12 bulan).
- TC/TK: momen komedi musiman (tahun baru, libur sekolah) — lead time
  1 minggu.

## Planning Process

### Step 1: Audit Current State

If the channel is active, review the last 4 weeks:
- Were videos published on schedule?
- Which pillar was overweight/underweight?
- Which videos performed above/below average?
- Any gaps or missed weeks?

Adaptasi: audit dari ledger + data tayang:
- Berapa naskah per lane yang mencapai JADI dalam 4 minggu terakhir?
- Lane mana yang overweight/underweight vs ritme 3/hari?
- Video mana di atas/di bawah rata-rata (views/retensi dari
  `yt-retention` + `social-content-performance`)?
- WIP cap pernah mentok di lane/bot mana? (Bila ya, kalender minggu
  depan harus memperhitungkan antrean — jangan merencanakan kirim
  melebihi cap.)
- Kunci-topik 90 hari terakhir + hook 10 naskah terakhir per lane
  (untuk gerbang ledger saat mengisi slot).

### Step 2: Map the Next 4 Weeks

For each week, assign:
- A pillar to each publishing slot
- A specific topic or idea (can be tentative)
- Any events or dates to plan around
- One flex slot for timely content

Adaptasi: tiap slot kalender = satu naskah dengan `lane` +
`kunci-topik` + `angle` + skor idea-generation + status ledger.
Slot minggu depan: ide sudah lolos gerbang ledger. Slot minggu ke-3/4:
boleh tentatif (ide + kunci-topik, skor menyusul). Satu slot flex per
minggu per lane. Target tayang (P0/P1/P2) dicatat dari brief owner;
kosong = antre normal.

### Step 3: Prioritize Ideas

Use the idea-generation scoring rubric if available. Slot the highest-scoring ideas into the nearest open publishing slot for their pillar.

Adaptasi: hanya ide skor 20+ DAN `Ledger: LOLOS` yang masuk slot.
Ide skor 15–19 yang LOLOS ledger = cadangan "perlu poles angle",
bukan slot utama. Ide yang gugur di gerbang ledger tidak masuk kalender
apa pun skornya. Prioritas slot: P0 (tenggat owner) → P1 (target
tayang) → P2 (antre normal), sama seperti urutan kirim INTI v2.

### Step 4: Set Production Milestones

For each video, set deadlines:
- Research/outline complete: 5 days before publish
- Script/talking points: 3 days before publish
- Recorded: 2 days before publish
- Edited: 1 day before publish
- Title/thumbnail finalized: Day before publish

Adaptasi — tonggak produksi NASKAH (bukan video):
- Riset sumber selesai: sebelum menulis (sumber A/B dicatat; belum
  ketemu sumber kuat = lapor, jangan menulis mengarang).
- Naskah ditulis (sesi batch 1 lane, 3 naskah): sesuai slot kalender.
- QC sendiri + preflight LULUS: sebelum kirim; FAIL = perbaiki.
- SIAP-KIRIM → DIKIRIM: hanya bila WIP cap lane/bot belum penuh;
  stok SIAP-KIRIM maks 3 hari per lane.
- Judul + caption draft + hashtag final: di dalam naskah sebelum
  preflight (caption maks 400 karakter, hashtag maks 5).
- Thumbnail final + SEO + tayang: urusan poster/editor, di luar skill ini.

## Output Format

When building a content calendar, deliver:

### 4-Week Calendar

```markdown
## Week of [Date]

| Day | Lane | Slot 1 (kunci-topik / angle) | Slot 2 | Slot 3 / Flex | Status |
|-----|------|------------------------------|--------|---------------|--------|
| Mon | LS | [kunci-topik] / [angle] | [kunci-topik] / [angle] | [kunci-topik] / [angle] | Planned |
| Mon | TC | ... | ... | ... | Planned |
| ... | ... | ... | ... | ... | ... |

**Batch sessions:** [Hari] — [Lane] (3 naskah); [Hari] — [Lane] (3 naskah)
**WIP check:** [Lane/bot mana yang mendekati cap 6/12 — slot kirim ditahan]
**Events/notes:** [Momen Islami/musiman, tenggat owner P0]
```

Repeat for 4 weeks. Satu tabel per lane per minggu bila 6 lane dalam
satu tabel terlalu padat — yang penting tiap slot punya lane +
kunci-topik + angle + skor + status ledger.

### Pillar Balance Check

| Pillar (Lane) | Target % | Actual (4 weeks) | Adjustment Needed |
|--------|----------|-------------------|-------------------|
| Example Lane (LS) | 16,7% | [Y%] | [Over/Under/On track] |
| Example Lane (TC) | 16,7% | [Y%] | [Over/Under/On track] |
| Example Lane (TK) | 16,7% | [Y%] | [Over/Under/On track] |
| Example Lane (KH) | 16,7% | [Y%] | [Over/Under/On track] |
| Example Lane (SH) | 16,7% | [Y%] | [Over/Under/On track] |
| Example Lane (FU) | 16,7% | [Y%] | [Over/Under/On track] |

Target seimbang 1/6 per lane (3 naskah/hari). "Actual" dihitung dari
naskah JADI + SIAP-KIRIM 4 minggu terakhir, bukan dari rencana saja.

### Production Notes

- Batch writing days and lane groupings (satu sesi = satu lane, 3 naskah)
- Any dependencies (guest availability, product access, etc.) — adaptasi:
  ketergantungan riset (sumber A/B belum ketemu, klip ceramah KH butuh
  link + timestamp, transkrip faster-whisper), dan status WIP cap.
- Flex slot plans (trending topics to watch, backup ideas — dari
  `last30days-skill`, `social-media-research`, `breakout-detector`)

## Anti-Patterns (script agent)

- **"Kalender penuh = semua slot harus terisi naskah."** Salah. Kuota
  3/hari/lane adalah plafon stok. Slot kosong karena sumber belum kuat
  lebih baik daripada naskah pengisi.
- **"Kalender tayang = antrean editor."** Salah. Kalender boleh
  merencanakan 4 minggu ke depan; kirim tetap dibatasi WIP cap
  (6/lane, 12/bot) dan stok SIAP-KIRIM maks 3 hari/lane.
- **"Satu sesi menulis campur 3 lane biar cepat."** Salah. Satu sesi
  satu lane sampai selesai termasuk QC (INTI v2).
- **"Slot flex diisi topik apa saja yang lagi viral."** Salah. Slot flex
  tetap wajib lolos gerbang ledger + sumber A/B untuk LS/KH/FU; klaim
  viral tanpa cek silang = peringkat C, tidak dipakai.
- **"Karena kalender bilang tayang Jumat, naskah harus dikirim Jumat."**
  Salah. script agent tidak menentukan tayang; poster yang menentukan.
  Kalender mencatat target tayang (P1) dari brief owner, bukan perintah
  kirim.

## Related Skills

Pemetaan hulu → skill script agent yang terpasang:

- **youtube-context** (hulu) → TIDAK terpasang; diganti INTI v2 +
  ledger + bible lane (lihat "Before Starting" di atas).
- **channel-strategy** (hulu) → `channel-analysis` + `brand-profile`
  — keselarasan kalender dengan strategi lane.
- **idea-generation** (hulu) → `idea-generation` — TERPASANG, satu repo
  hulu dengan skill ini (`thecraighewitt/skills`, `youtube/`); ide
  skor 20+ lolos gerbang ledger mengisi slot kalender.
- **title-craft** (hulu) → `hook-machine` + `copywriting`
  (marketingskills) — judul/hook/caption dari ide slot kalender.
- **thumbnail-design** (hulu) → `youtube-thumbnail` + `canvas-design`
  (konsep thumbnail/teks visual per naskah; finalisasi urusan poster).

Rujukan hulu ke skill yang TIDAK terpasang di script agent
(`youtube-context`, `channel-strategy`, `title-craft`,
`thumbnail-design` versi hulu) diabaikan; pakai pemetaan di atas.

## Alur Pakai di Workflow script agent

Perencanaan mingguan (di luar peta tahap INTI v2, sebagai disiplin
di atasnya): **skill ini (content-calendar)** menyusun kalender 4 minggu
— slot per lane diisi ide dari `idea-generation` (skor 20+, lolos
gerbang ledger) → sesi batch per lane (3 naskah, satu lane sampai QC
selesai) → QC + preflight → SIAP-KIRIM → kirim topik (team topic) bila WIP cap
memungkinkan → review mingguan (ledger + [JADI] + retensi) → kalender
minggu depan disesuaikan.

Catatan: `idea-generation/SKILL.md` bagian "Related Skills" masih
menulis content-calendar sebagai "tidak ada skill kalender terpisah" —
pernyataan itu kedaluwarsa sejak skill ini terpasang; yang berlaku
adalah pemetaan di file ini.
