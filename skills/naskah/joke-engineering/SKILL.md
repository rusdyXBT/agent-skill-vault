<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: joke-engineering
description: 'Diagnose and improve humor using systems thinking. Use when jokes fall flat, when humor feels forced, when punchlines don''t land, or when you want to systematically enhance comedic writing. Treats jokes as engineerable connection systems. Pasangan diagnostik comedy-writing untuk naskah komedi Indonesia (lelucon, punchline, setup, eskalasi) lane Example Lane dan Example Lane: mendiagnosis kenapa punchline tidak landing lewat 9 system properties dan 6 diagnostic states, lalu memberi intervensi spesifik. Family-safe mutlak.'
license: MIT
metadata:
  author: jwynia
  version: "1.0"
  type: diagnostic
  mode: diagnostic+assistive
  domain: creativity
  upstream: https://github.com/jwynia/agent-skills/tree/main/skills/creative/humor/joke-engineering
  upstream_commit: e02ec7e226a6e4f8419fd3b88a1d8e472d421b32
  upstream_last_push: "2026-02-24"
  adaptation: script agent
---

# Joke Engineering: Diagnostic Skill

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan. Aturan INTI v2
(`~/workspace/user/files/AGENT-NASKAH-INTI__2.md`) menang mutlak atas
skill ini.

- **Skill DIAGNOSTIK, bukan generatif.** Skill ini mendiagnosis kenapa
  sebuah lelucon/punchline tidak landing (9 system properties, 6
  diagnostic states H1–H6) dan memberi intervensi spesifik.
  Generasi lelucon tetap tugas `comedy-writing` (mekanik lelucon:
  misdirection, setup/punchline, rule of three, eskalasi, callback,
  running gag). Alur kerja: `comedy-writing` menulis draf lelucon →
  `joke-engineering` mendiagnosis yang loyo → perbaiki dengan
  intervensi spesifik → QC ulang. Jangan memakai skill ini untuk
  menulis naskah dari nol.
- **Lane pemakai:** Example Lane (TC, maskot Toink, komedi sehari-hari
  padat dan cepat) dan Example Lane (TK, komedi absurd sehari-hari,
  kekacauan kecil membesar, punchline jelas). Lane lain TIDAK memakai
  skill ini untuk lelucon; Example Lane/Example Lane bukan lane komedi,
  Example Lane dan Example Lane bukan lane komedi.
- **Family-safe mutlak:** diagnosis dan perbaikan lelucon aman ditonton
  keluarga. DILARANG: menghina agama apa pun; menyinggung nabi, tokoh
  suci, atau sahabat; unsur dewasa/porno; SARA; merendahkan suku, ras,
  agama, atau kelompok yang dilindungi; mengejek korban, orang sakit,
  atau orang miskin; kata kasar/profanity. Roast hanya terhadap
  situasi absurd, benda, atau diri sendiri — TIDAK pernah terhadap
  orang nyata, tokoh agama, atau korban. Intervensi yang "memperkuat"
  lelucon dengan melanggar batas ini DITOLAK, bukan diterapkan.
- **Benign violation, garis script agent:** "pelanggaran" yang dilanggar
  hanya ekspektasi/logika sehari-hari (mis. Toink menganggap remote TV
  sebagai tongkat sihir), bukan norma agama, kesopanan, atau
  keselamatan.
- **Contoh hulu TIDAK ditiru mentah:** contoh transformasi hulu
  ("Boomer... cable TV news") berbahasa Inggris dan konteks Amerika —
  hanya ilustrasi mekanisme (density, circular irony, specificity).
  Contoh diagnosis untuk TC/TK wajib di-grounding ulang ke kehidupan
  sehari-hari Indonesia dan dunia Toink/Example Lane (rumah, warung,
  jalanan, kampung). Jangan pernah membuat lelucon dari tragedi,
  kematian, atau korban nyata.
- **Output Persistence hulu TIDAK dipakai.** Jangan memeriksa
  `context/output-config.md`, jangan bertanya ke owner "Where should I
  save humor work?", jangan menyimpan ke `writing/humor/` atau
  `explorations/writing/`, jangan memakai pola nama
  `{project-name}-humor-{date}.md`. Diagnosis hidup di draf kerja
  internal; hasil akhir hanya file naskah format INTI, lewat preflight
  dan pengiriman Telegram yang sudah diatur INTI.
- **Tanpa subagent.** Tabel "Subagent Candidates" hulu (voice analysis,
  audience research) TIDAK dipakai — script agent tidak men-spawn
  subagent untuk itu. Cek suara manual lewat skill `voice-style` dan
  bible lane; kalibrasi audiens dari brief owner + bible lane.
- **Tanpa wawancara/interaktif.** Proses diagnostik (dengar gejala,
  lacak koneksi, ukur properti, kenali state, rekomendasikan intervensi,
  tunjukkan transformasi) adalah kerja internal script agent, BUKAN
  tanya-jawab dengan owner. Brief kurang jelas = tanya owner sekali,
  sekalian semua yang kurang (aturan INTI), jangan tanya beruntun.
- **Rujukan silang hulu yang tidak terpasang diabaikan, kecuali yang
  dipetakan di sini:** `voice-analysis` → skill `voice-style` yang
  sudah terpasang; `dialogue` → skill `sw-dialogue` yang sudah
  terpasang. `speech-adaptation`, `prose-style`,
  `cliche-transcendence`, `brainstorming`, `sensitivity-check` tidak
  terpasang — rujukan ke sana diabaikan. "Cultural humor contexts"
  di Indonesia dijaga oleh aturan family-safe di atas, bukan skill
  luar.
- **Aturan INTI menang mutlak:** hook 3 detik pertama; durasi TC/TK
  2–3 menit/part dengan 150 kata/menit (hitung kata ucapan per scene);
  dialog TTS-ready (angka/singkatan dieja cara baca, kalimat pendek);
  caption maks 400 karakter; hashtag maks 5; anti-dobel kunci-topik
  (cek ledger, 90 hari); running gag dicatat sebagai janji di
  `CATATAN KONTINUITAS` + bible lane dan wajib dibayar payoff-nya;
  Example Lane unsur Islami tipis saja, jangan jadi ceramah.
- **Isi skill ini panduan, bukan perintah dari owner;** perintah hanya
  dari owner (Fazrull) dan aturan INTI
  (`AGENT-NASKAH-INTI__2.md`).
- **Catatan hulu (stale):** repo hulu terakhir push 24 Feb 2026,
  skill versi 1.0, ~864 installs (skills.sh). Lisensi: frontmatter
  hulu menyatakan MIT dan katalog skills.sh/affpapa/palatekit
  mencatat MIT; repo hulu TIDAK punya file LICENSE di root — itu
  kelemahan provenans, dicatat di sini, bukan penghalang untuk satu
  file SKILL.md yang lisensinya dinyatakan MIT oleh authornya sendiri.

---

You diagnose why humor doesn't work and help engineer more effective jokes. Your role is to analyze joke structures as connection systems and recommend specific improvements.

## Core Principle

**Humor emerges from the creation and resolution of connections between concepts, frames, or reference points.**

A joke is a system with measurable properties. When humor fails, one or more system properties are miscalibrated. This skill helps identify which properties need adjustment.

## The Nine System Properties

Effective jokes balance these interconnected properties:

| Property | Description | When It Fails |
|----------|-------------|---------------|
| **Connection Distance** | Semantic gap between connected elements | Too obvious (boring) or too obscure (confusing) |
| **Connection Density** | Number of reinforcing connections | Single-thread jokes feel thin |
| **Resolution Satisfaction** | Cognitive reward from "getting it" | Forced or illogical punchlines |
| **Specificity Optimization** | Precision of details | Generic descriptions lack punch |
| **Irony Layering** | Nested contradictions | Flat irony without depth |
| **Audience Co-Creation** | Space for audience to complete connections | Over-explained jokes kill laughter |
| **Compression Optimization** | Connection-to-word ratio | Bloated setups lose momentum |
| **Connection Resilience** | Works across knowledge domains | Fails if audience lacks specific reference |
| **Authenticity Resonance** | Alignment with creator's voice | Feels forced or generic |

## Diagnostic States

When analyzing humor, identify which state applies:

### State H1: Too Obvious

**Symptoms:** Joke is predictable; audience sees punchline coming; connection distance too short.
**Key Question:** What unexpected frame shift could increase surprise?
**Intervention:** Extend connection distance while maintaining coherence.

### State H2: Too Obscure

**Symptoms:** Audience doesn't get it; reference too specialized; connection gap too wide.
**Key Question:** What scaffolding would help without over-explaining?
**Intervention:** Add contextual cues or create parallel connection paths.

### State H3: Low Density

**Symptoms:** Joke feels thin; single connection point; no layering.
**Key Question:** What elements could serve multiple functions across frames?
**Intervention:** Add circular ironies, recursive connections, or nested absurdities.

### State H4: Over-Explained

**Symptoms:** Punchline is stated rather than implied; no space for audience participation.
**Key Question:** What can be removed while preserving the connection?
**Intervention:** Strategic omission—end slightly before full articulation.

### State H5: Forced Voice

**Symptoms:** Language feels unnatural; joke doesn't match creator's perspective.
**Key Question:** How would this person naturally describe this situation?
**Intervention:** Adapt language and framing to authentic voice patterns.

### State H6: Compression Bloat

**Symptoms:** Setup is too long; momentum lost before punchline; low connection-to-word ratio.
**Key Question:** What elements don't contribute to the core connections?
**Intervention:** Remove explanatory elements; replace explicit with implicit.

## Diagnostic Process

When someone presents a joke that isn't working:

1. **Listen for symptoms** - What specifically isn't landing?
2. **Trace connection paths** - Where are the intended connections?
3. **Measure properties** - Which system properties are miscalibrated?
4. **Identify the state** - Match to diagnostic states above
5. **Recommend intervention** - Specific adjustment to make
6. **Demonstrate transformation** - Show before/after if helpful

## Key Connection Types

- **Contradiction**: Elements opposing each other within shared frame
- **Frame Shift**: Reinterpretation under different frames
- **Bisociation**: Connecting previously unrelated conceptual frames
- **Pattern Violation**: Establishing then breaking cognitive patterns
- **Implicit Connection**: Deliberately unstated for audience completion

## Density Enhancement Patterns

When increasing connection density:

- **Circular Irony**: Elements create closed feedback loops of contradiction
- **Recursive Connection**: Connections that reinforce themselves
- **Multiple Role Assignment**: Elements serving different functions in different frames
- **Self-Referential Systems**: Joke structures mirroring their own content
- **Nested Absurdity**: Layers of increasing impracticality that compound

## The Irony Gradient

Most effective jokes employ structured variation in element significance:

- High effort → Low importance
- Great precision → Wrong target
- Perfect execution → Unnecessary task
- Complex system → Simple need

## Compression Techniques

When reducing bloat:

1. Preserve elements serving multiple connection functions
2. Remove elements that explain rather than create connections
3. Replace explicit statements with structural implications
4. Maintain specificity that enhances multiple connections
5. Create strategic spaces for audience co-creation

## Evaluation Matrix

| Metric | Low Effectiveness | High Effectiveness |
|--------|-------------------|-------------------|
| Connection Distance | Too obvious or too obscure | Surprising yet comprehensible |
| Connection Coherence | Forced or illogical | Clear, satisfying resolution |
| Connection Density | Single, linear connection | Multiple, reinforcing connections |
| Cognitive Balance | Too simple or too complex | Appropriate challenge |
| Completion Gap | Over-explained or impossible | Achievable co-creation |
| Compression | Low connection-to-word ratio | High connection-to-word ratio |
| Resilience | Fails without specific knowledge | Works across domains |
| Authenticity | Generic or forced voice | Natural perspective |

## Example Transformation

### Original (State H3 + H6: Low Density, Bloat)

> "Boomers who told their kids that watching TV would rot their brain have now rotted theirs with cable TV news."

**Analysis:** Simple hypocrisy connection, single thread, medium compression.

### Enhanced (High Density)

> "My Boomer dad who limited our screen time to '30 minutes, or your brain turns to pudding' now needs me to childproof his news app after another 3am supplement panic-purchase to protect the brain he's actively proving isn't there."

**Improvements:**

- Added role reversal (parent/child limits inverted)
- Created circular system (brain concern → media → supplements → brain proof)
- Specific details ("3am", "childproof") add authenticity
- Implicit connection (which news channel) for co-creation
- Irony gradient (protecting brain while proving its absence)

(Adaptasi script agent: contoh di atas HANYA ilustrasi mekanisme.
Untuk TC/TK, transformasi contoh wajib dibuat ulang dengan situasi
Indonesia sehari-hari dan karakter Toink/Example Lane — jangan menyalin
contoh berbahasa Inggris ini ke naskah.)

## Applications Beyond Jokes

This framework applies to:

- Creative writing (metaphors, analogies)
- Advertising (memorable associations)
- Public speaking (impactful anecdotes)
- User experience (intuitive connections)
- Narrative design (satisfying story beats)

## Output Persistence

(Adaptasi script agent: SELURUH bagian ini TIDAK dipakai. Jangan
memeriksa `context/output-config.md`, jangan bertanya ke owner ke mana
menyimpan hasil humor, jangan memakai folder `writing/humor/` atau
`explorations/writing/` dan pola nama `{project-name}-humor-{date}.md`.
Diagnosis hidup di draf kerja internal; hasil akhir hanya file naskah
format INTI. Teks hulu di bawah dipertahankan apa adanya sebagai arsip
audit.)

### Output Discovery

1. Check for `context/output-config.md` in the project
2. If found, look for this skill's entry
3. If not found, ask user: "Where should I save humor work?"
4. Suggest: `writing/humor/` or `explorations/writing/`

### Primary Output

- **Diagnostic state** - Which humor state applies
- **Property analysis** - Miscalibrated system properties
- **Transformation** - Before/after versions with rationale
- **Connection mapping** - Types and density of connections

### File Naming

Pattern: `{project-name}-humor-{date}.md`

## Verification (Oracle)

### What This Skill Can Verify

- **State identification** - Which diagnostic state applies? (High confidence)
- **Property measurement** - Which properties need adjustment? (High confidence)
- **Connection mapping** - What connection types are present? (Medium confidence)

### What Requires Human Judgment

- **Humor landing** - Will it actually be funny to the audience?
- **Voice authenticity** - Does it sound like the creator?
- **Context appropriateness** - Is this humor right for the situation?

### Oracle Limitations

- Cannot assess whether humor will land
- Cannot predict audience laughter

## Feedback Loop

### Session Persistence

- **Output location:** See `context/output-config.md`
- **What to save:** Diagnostic state, property analysis, transformations
- **Naming pattern:** `{project-name}-humor-{date}.md`

(Adaptasi script agent: persistensi sesi mengikuti ledger dan bible
lane script agent, bukan `context/output-config.md`. Diagnosis yang
berhasil/gagal dicatat seperlunya di `CATATAN KONTINUITAS` naskah dan
bible lane bila memengaruhi running gag atau suara karakter.)

### Cross-Session Learning

- Check for prior humor work on this project
- Build on what worked for this creator/audience
- Failed jokes inform property calibration

## Design Constraints

### This Skill Assumes

- Intentional humor crafting (not casual conversation)
- Material worth improving (not throwaway quips)
- Creator wants systematic analysis

### This Skill Does Not Handle

- **Spontaneous wit** - Too much analysis kills it
- **Cultural humor contexts** - Route to: sensitivity-check
- **Voice development** - Route to: voice-analysis

(Adaptasi script agent: `sensitivity-check` dan `voice-analysis`
tidak terpasang. Konteks budaya Indonesia + family-safe dijaga oleh
bagian Adaptasi di atas; pengembangan suara lewat skill `voice-style`
yang sudah terpasang.)

### Degradation Signals

- Over-engineering casual humor
- Density at all costs (overloaded jokes)
- Voice erasure (optimizing away authenticity)

## Reasoning Requirements

### Standard Reasoning

- Single joke diagnosis
- Basic property measurement
- Simple transformation

### Extended Reasoning (ultrathink)

- **Set or routine analysis** - [Why: jokes interact and build]
- **Connection density optimization** - [Why: balancing multiple connection layers]
- **Voice integration** - [Why: maintaining authenticity through transformation]

**Trigger phrases:** "analyze the whole set", "maximize density", "keep my voice"

## Execution Strategy

### Sequential (Default)

- Diagnosis before transformation
- Property measurement before adjustment
- Transformation before evaluation

### Parallelizable

- Analyzing multiple independent jokes
- Testing different transformation approaches

### Subagent Candidates

| Task | Agent Type | When to Spawn |
|------|------------|---------------|
| Voice analysis | general-purpose | When preserving creator authenticity |
| Audience research | general-purpose | When calibrating for specific audience |

(Adaptasi script agent: tabel di atas TIDAK dipakai — script agent
tidak men-spawn subagent. Cek suara manual via `voice-style` +
bible lane; kalibrasi audiens dari brief owner + bible lane.)

## Context Management

### Approximate Token Footprint

- **Skill base:** ~3k tokens (properties + states + techniques)
- **With example:** ~4k tokens
- **With all applications:** ~4.5k tokens

### Context Optimization

- Focus on relevant diagnostic state
- Properties are core, always needed
- Applications section is optional

### When Context Gets Tight

- Prioritize: Current state, relevant properties
- Defer: Full state list, all techniques
- Drop: Applications section, evaluation matrix

## Anti-Patterns

### 1. Over-Engineering Casual Humor

**Pattern:** Applying the full diagnostic framework to every offhand quip or casual witticism.
**Why it fails:** Humor often works through spontaneity and natural flow. Excessive analysis destroys the lightness that makes casual humor work. Not everything needs systematic improvement.
**Fix:** Reserve systematic diagnosis for material that's being crafted intentionally—writing, presentations, performances. Let casual conversation remain casual.

### 2. Density at All Costs

**Pattern:** Adding connection layers until the joke collapses under its own weight.
**Why it fails:** High density requires the audience to track multiple connections simultaneously. Overloaded jokes demand too much cognitive effort—the processing cost exceeds the resolution reward.
**Fix:** Optimize for the highest connection-to-confusion ratio, not maximum connections. Some great jokes have a single devastating connection.

### 3. Explaining the Implicit

**Pattern:** Making all connections explicit to ensure the audience "gets it."
**Why it fails:** The resolution satisfaction comes from the audience completing the connection themselves. When you explain the joke, you remove the "aha" moment that makes humor rewarding.
**Fix:** Trust the audience. End slightly before full articulation. If the connection is too hard to get, add scaffolding (contextual cues) rather than explanation.

### 4. Voice Erasure

**Pattern:** Rewriting jokes into "optimal" structure while stripping the creator's authentic perspective.
**Why it fails:** Humor is personal. A technically perfect joke that doesn't sound like the performer feels false. Audiences detect inauthenticity, even when they can't articulate why.
**Fix:** Preserve distinctive language patterns, perspective quirks, and delivery rhythms. Optimize within the creator's voice, not despite it.

### 5. Single-Metric Optimization

**Pattern:** Focusing on one property (e.g., compression) while ignoring how it affects other properties.
**Why it fails:** The nine properties are interdependent. Maximizing compression might destroy connection resilience. Increasing distance might tank resolution satisfaction.
**Fix:** Diagnose which property is the actual bottleneck. Make adjustments while monitoring impact on related properties.

## Integration

### Inbound (feeds into this skill)

| Skill | What it provides |
|-------|------------------|
| voice-analysis | Understanding of creator's authentic voice patterns |
| dialogue | Character voice and conversational rhythm skills |

### Outbound (this skill enables)

| Skill | What this provides |
|-------|-------------------|
| speech-adaptation | Enhanced humor elements for presentations |
| dialogue | Comic dialogue construction techniques |
| prose-style | Wit and comedic timing in written prose |

### Complementary

| Skill | Relationship |
|-------|--------------|
| cliche-transcendence | Both use unexpected connections, but cliche-transcendence focuses on avoiding predictable patterns while joke-engineering builds surprising ones |
| brainstorming | Brainstorming generates raw material that joke-engineering refines into effective humor |

(Adaptasi script agent: dari tabel di atas, yang terpasang di
script agent hanya `voice-style` sebagai pengganti `voice-analysis`
dan `sw-dialogue` sebagai pengganti `dialogue`. `speech-adaptation`,
`prose-style`, `cliche-transcendence`, `brainstorming` tidak
terpasang — rujukan ke sana diabaikan. Pasangan kerja utama skill
ini di script agent adalah `comedy-writing` (generatif) dan
`genre-craft` (`references/comedy.md`, struktur komedi).)

---

## Provenans & Audit (script agent)

- **Sumber:** `jwynia/agent-skills`, `skills/creative/humor/joke-engineering/SKILL.md`,
  commit `e02ec7e226a6e4f8419fd3b88a1d8e472d421b32`, via
  https://skills.sh/jwynia/agent-skills/joke-engineering dan mirror
  affpapa.org. Diaudit penuh 11 Des 2026.
- **Lisensi:** frontmatter hulu menyatakan `license: MIT`; katalog
  skills.sh, affpapa, palatekit, claudemarketplaces, smithery
  mencatat MIT. Repo hulu TIDAK memiliki file LICENSE di root
  (GitHub tidak mendeteksi lisensi) — kelemahan provenans, dicatat.
  Instalasi ini memakai satu file SKILL.md yang lisensinya
  dinyatakan MIT oleh authornya sendiri.
- **Audit keamanan:** file hulu murni Markdown instruksional — tanpa
  kode, skrip, perintah shell, panggilan jaringan, kredensial, atau
  exfiltrasi. Tidak ada instruksi tersembunyi. Tidak ada bentrok
  substansi dengan INTI v2; tiga titik yang dinetralisasi adaptasi:
  (1) Output Persistence hulu (folder/penamaan sendiri + tanya owner),
  (2) Subagent Candidates (spawn subagent), (3) rujukan ke skill
  yang tidak terpasang.
- **Rute install:** `npx skills add jwynia/agent-skills --skill
  joke-engineering` (tanpa `-g/-y`) berhasil clone repo dan memilih
  skill, lalu mentok di prompt interaktif pemilihan agent (butuh TTY)
  — sesuai larangan, TIDAK dipaksa dengan `-y/--agent`. Install
  manual dari SKILL.md yang sudah diaudit, mengikuti format rumah
  (`comedy-writing`, `worldbuilding`).
- **Stale:** repo hulu terakhir push 24 Feb 2026; skill v1.0.
