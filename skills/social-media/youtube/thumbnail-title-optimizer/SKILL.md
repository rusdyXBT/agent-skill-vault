<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Thumbnail & Title Optimizer

> **Adaptasi script agent — instalasi 2026-12-11.**
> Sumber: https://github.com/EasyCanadianGamer/content-creator-suite
> (`plugins/thumbnail-title-optimizer/skills/thumbnail-title-optimizer/SKILL.md`,
> commit `93207eb2307830b5b3eafb194d09195bcaf1ffbc`, diakses 2026-12-11).
> Repo ini adalah marketplace plugin Claude Code, bukan katalog skill datar:
> path skills.sh yang mula-mula diberikan
> (`skills.sh/easycanadiangamer/content-creator-suite/thumbnail-title-optimizer`)
> mengembalikan **404** — path benar ditemukan lewat GitHub di atas.
> Lisensi: tidak dinyatakan di hulu.
>
> **Audit hulu (teks SKILL.md lengkap, 206 baris, dibaca lewat fetch halaman):**
> prosa murni, tanpa kode/skrip, tanpa perintah unduh/eksekusi, tanpa kredensial,
> API key, URL pelacak, atau instruksi tersembunyi. Tidak ada exfiltrasi.
> Satu-satunya benturan dengan INTI ada di Step 5 (lihat adaptasi 2 di bawah)
> dan pada arketipe Controversy (adaptasi 3). Selain itu aman dipasang.
>
> **Rute install:** `npx skills add https://github.com/EasyCanadianGamer/content-creator-suite --skill thumbnail-title-optimizer`
> (tanpa `-g`/`-y`/`--bypass-audit`) berhasil clone repo dan menemukan 10 skill,
> lalu mentok di prompt interaktif TTY (pilih agent tujuan: Claude Code, Codex,
> dst.) dan hasil exec-nya kena safeguard execution-risk — file hasil clone di
> `/tmp/tto-npx` TIDAK dipakai/disalin. Skill ini dipasang **manual dari teks
> SKILL.md hulu yang sudah diaudit** (rute yang sama seperti instalasi
> script agent sebelumnya saat npx mentok TTY).
>
> **Adaptasi wajib untuk script agent (aturan AGENT-NASKAH-INTI__2.md menang bila
> bertentangan):**
>
> 1. **Bahasa Indonesia.** Semua judul, teks thumbnail, dan brief berbahasa
>    Indonesia. Judul YouTube ideal 50–70 karakter; teks thumbnail 3–5 kata.
>    Judul boleh memancing penasaran, isi video wajib meluruskan (aturan INTI)
>    — clickbait yang menipu dilarang.
> 2. **Larangan wajah nabi/tokoh suci (LS Example Lane & KH Example Lane).** Aturan
>    hulu "Face close to camera if person is featured" TIDAK berlaku untuk
>    LS/KH. Wajah nabi/tokoh suci tidak pernah ditampilkan — termasuk sebagai
>    referensi foto, bayangan wajah, atau siluet yang menyerupai. Untuk LS/KH,
>    Main Subject thumbnail diganti ilustrasi adegan, maskot/pencerita (bila
>    sudah dikunci di character bible), lanskap, cahaya, atau kaligrafi.
>    Maskot Example Lane BELUM DIKUNCI owner — jangan mengarang desainnya;
>    tandai BELUM DIKUNCI bila thumbnail membutuhkannya. Cek character bible
>    (`~/workspace/agent-naskah/bible-<lane>.md`) sebelum memakai referensi
>    visual apa pun. Lane lain: Example Lane/Example Lane pakai maskot;
>    Example Lane/Example Lane pakai wajah/karakter sesuai naskah.
> 3. **Arketipe Controversy / Hot Take dibatasi.** Untuk LS/KH dilarang
>    menantang atau meragukan ajaran Islam, kisah nabi, atau hadits — arketipe
>    ini diganti "Meluruskan Miskonsepsi" (mis. "Yang Selama Ini Kita Salah
>    Pahami tentang [X]"). Untuk lane lain, hot take hanya boleh menantang
>    kepercayaan umum yang keliru, bukan memelintir fakta demi klik.
>    Hadits/kisah tidak boleh dipelintir demi clickbait.
> 4. **Trigger dipersempit.** "Always use this skill" di hulu dibaca sebagai:
>    pakai skill ini saat script agent perlu membuat/menilai judul + brief
>    thumbnail untuk sebuah naskah (langkah judul di INTI). Skill ini tidak
>    memublikasikan, mengunggah, atau mengubah apa pun di channel — outputnya
>    hanya teks judul + brief untuk editor/animator lane.
> 5. **Judul + hook + thumbnail harus selaras tapi tidak mengulang kata yang
>    sama persis** (aturan hook-machine): judul menjelaskan, thumbnail
>    menggoda, hook 3 detik membuka — ketiganya menambah info baru.
>
> **Overlap dengan skill yang sudah terpasang (dicatat, bukan dihapus):**
> - `youtube-thumbnail` — overlap BESAR di Step 5 (thumbnail brief). Bedanya:
>   skill ini memberi judul + scoring + brief ringkas; `youtube-thumbnail`
>   memberi brief + image prompt detail siap generate. Pakai skill ini untuk
>   memilih judul, lalu `youtube-thumbnail` untuk prompt gambar.
> - `hook-machine` — overlap SEDANG: scoring 1–10 dan keselarasan
>   judul/thumbnail/hook. Bedanya: hook-machine membangun rubrik dari video
>   pemenang dan menilai hook 3 detik; skill ini menilai judul.
> - `marketingskills/copywriting` — overlap SEDANG: judul/caption yang menjual
>   (INTI menunjuk copywriting untuk judul/caption). Bedanya: skill ini
>   khusus 5 arketipe + scoring 5 faktor + brief thumbnail dalam satu alur.
> - `yt-retention`, `yt-shorts`, `idea-generation` — overlap KECIL (retensi,
>   short-form, ide). Tidak ada skill `yt-title-optimizer` yang terpasang di
>   `~/workspace/custom-skills/` (dicek 2026-12-11) — overlap yang disebut di
>   tugas untuk nama itu tidak bisa diverifikasi; yang nyata adalah tiga di
>   atas. Skill ini tetap dipasang sebagai satu-satunya skill khusus
>   judul+thumbnail dengan scoring, sesuai instruksi owner "pasang semua".

---

## Thumbnail & Title Optimizer

Produces high-CTR titles, A/B options with analysis, and detailed thumbnail design briefs for any platform.

---

## Step 1: Gather Info

Before generating, confirm:

| Input | Why it matters |
| --- | --- |
| **Topic / video summary** | What the content is about |
| **Platform** | YouTube, TikTok, Instagram, LinkedIn, Twitter/X |
| **Target audience** | Who you're trying to get to click |
| **Tone** | Educational, entertaining, controversial, inspirational |
| **Keywords** | Any SEO terms the user wants to hit (YouTube especially) |
| **Lane script agent** | LS / TC / TK / KH / SH / FU — menentukan nada, batasan visual, dan sumber (lihat adaptasi di atas) |

---

## Step 2: Generate Titles

Always produce **5 title options** across different psychological triggers:

### The 5 Title Archetypes

1. **Curiosity Gap** — Leave something unanswered that makes them need to click
   - "The One Thing Nobody Tells You About [X]"
   - "I Tried [X] for 30 Days — Here's What Happened"
2. **Specificity / Number** — Concrete numbers build trust and set expectations
   - "7 Ways to [Benefit] in [Timeframe]"
   - "How I Made $X in X Days Doing [X]"
3. **Controversy / Hot Take** — Challenge assumptions
   - "Why [Common Belief] Is Actually Wrong"
   - "Stop Doing [X] — Do This Instead"
   - (Adaptasi script agent: untuk LS/KH ganti jadi "Meluruskan Miskonsepsi"; dilarang menantang ajaran Islam. Lihat adaptasi 3.)
4. **Direct Benefit / Outcome** — Tell them exactly what they'll get
   - "How to [Achieve Outcome] Without [Common Obstacle]"
   - "The Easiest Way to [Desired Result]"
5. **Personal Story / Journey** — Human and relatable
   - "I Almost Quit [X] — Until I Found This"
   - "What [X Years] of [X] Taught Me"

Semua contoh di atas diterjemahkan/diadaptasi ke Bahasa Indonesia saat dipakai untuk naskah script agent.

---

## Step 3: Title Scoring

Score each title on these 5 factors (1–10 each):

| Factor | What it measures |
| --- | --- |
| **Curiosity** | Does it open a loop the viewer needs to close? |
| **Clarity** | Is it immediately obvious what the video is about? |
| **Benefit** | Does the viewer know what they'll get? |
| **Emotion** | Does it trigger a feeling (excitement, fear, curiosity)? |
| **SEO** | Does it include searchable keywords naturally? |

Show scores in a table. Recommend the best title with a brief explanation.

---

## Step 4: Platform-Specific Title Rules

### YouTube

- Ideal length: 50–70 characters
- Front-load the most important keyword
- Avoid clickbait that misleads — it tanks watch time
- Use numbers, brackets [], or parentheses () for visual scanning
- A/B test: offer one SEO-forward title and one curiosity title

### TikTok / Instagram Reels

- Title = on-screen text hook (first 1–2 seconds)
- Short and punchy: under 10 words
- Use "POV:", "Tell me why...", "The way I...", "Nobody talks about..."

### LinkedIn

- Conversational opener, then context
- "I [did X]. Here's what I learned:" format works well
- No hashtags in titles — save them for comments

### Twitter/X

- Thread hooks: First tweet must standalone as a hook
- "I [X]. A thread 🧵" or "Hot take: [Statement]" or "[Number] things about [X]:"

(Untuk script agent, platform utama adalah YouTube / TikTok / Reels — aturan LinkedIn dan Twitter/X hanya dipakai bila lane memintanya.)

---

## Step 5: Thumbnail Brief

For every YouTube or Instagram post, generate a **thumbnail design brief**:

```
🖼️ THUMBNAIL BRIEF
Concept: [1-sentence description of the visual]
Background: [Color, gradient, scene — high contrast preferred]
Main Subject: [Person, graphic, product — what's the hero element]
Text Overlay: [Short text — 3–5 words max, large and readable]
Color Palette: [2–3 colors — avoid muddy combos]
Emotion / Expression: [If person: surprised, excited, serious, pointing]
Visual Hook: [What makes someone stop scrolling]
Style Reference: [Minimalist / Bold / Clean / Chaotic-energy / etc.]

Do's:
- High contrast between subject and background
- Face close to camera if person is featured (emotions = clicks)
  (TIDAK berlaku untuk LS/KH — lihat adaptasi 2: ganti ilustrasi/maskot/lanskap/cahaya.)
- Text that complements the title, not repeats it
- Rule of thirds for layout

Don'ts:
- Too much text
- Small faces or unrecognizable subjects
- Clashing colors
- Busy backgrounds that compete with the subject
```

---

## Step 6: A/B Testing Guidance

Always offer 2–3 title variations for A/B testing. Explain:

- **Version A**: SEO-optimized (better for search discovery)
- **Version B**: Curiosity-driven (better for browse/suggested)
- **Version C**: Benefit-forward (best for paid promotion or email)

---

## Tips

- **Existing title to improve**: Score it first, then show what's weak and offer improved versions.
- **Thumbnail feedback**: If user shares a thumbnail image, critique it against the brief criteria above.
- **Seasonal/trending titles**: Use web search to check trending angles for the topic.
- **Title + Thumbnail alignment**: The two must work together — the thumbnail teases, the title explains.
