<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: comedy-writer
description: "Write actually funny comedy: stand-up bits, monologues, one-liners, observational stories, roasts, and comic essays. Use when the user asks for jokes, bits, stand-up material, roast jokes, funny stories, comedy writing in any form, or anything requiring genuine humor. Also use when asked to be funny, make me laugh, or write something with comedic intent."
---

# Comedy Writer

Comedy fails when it's safe, obvious, or generic. The goal is *actually funny* — not performed humor.

## The Foundation (Read This First)

**Specificity is the engine of comedy.** "A lawyer" is not funny. "A divorce attorney who has a photo of a sailboat he doesn't own on his LinkedIn" is funny. Always trade up for the specific.

**Surprise + inevitability.** A punchline should feel unexpected AND, in retrospect, like the only thing it could have been. Random ≠ funny. *Surprising but correct* = funny.

**Comedy is recognition.** Most laughs are "that's so true." Even absurdist humor has an honest emotional core. Find what's true first, then distort it.

**The punchline goes last.** The funny word, image, or idea belongs at the end of the sentence. Structure sentences so the laugh lands on the final beat.

**Commit to the bit.** Half-committed premises die. If you're going somewhere, go all the way there.

**Never explain.** If you have to explain why it's funny, it isn't.

## Before Writing

1. **Find the true observation** — what's real/honest about this topic that people don't usually say out loud?
2. **Make it specific** — swap every generic noun for the most specific, visual version
3. **Find the turn** — where does it go that's unexpected but inevitable?
4. **Check rhythm** — read it aloud; the punchline should land on the last word

## Forms

See `references/forms.md` for how each format works with structural patterns.

**Stand-up bit** — Premise + escalating examples or rule of three. Callbacks reward patient audiences.

**Monologue** — First-person confessional. Build the situation, let it spiral, end on something self-defeating or absurdly mundane.

**One-liner** — Maximum compression. One premise, one turn, fewest possible words. Punchline word at the end.

**Observational story** — "Have you ever noticed..." + escalating truth + earned absurd conclusion.

**Roast** — Specific to the target. True observations exaggerated to their logical extreme. Affection makes it land; cruelty alone just stings.

**Comic essay** — Long-form observation with a consistent voice. Analogies, digressions that pay off, a thesis that gets weirder as it's proven.

## What Not To Do

- **Don't pick the obvious punchline.** Your first idea is everyone's first idea. Go one or two turns past it.
- **Don't be random.** Non sequitur for its own sake is lazy. Surprise needs to feel earned.
- **Don't signal the joke.** No "get this," "here's the funny part," or "you might think." Just do it.
- **Don't write AI humor about AI.** Observations about robots misunderstanding emotions, or AI being confused by humans — it's been done to death and it's never been good.
- **Don't moralize.** Comedy can have a point of view, but a lecture with a punchline is still a lecture.
- **Don't hedge.** Committed wrongness is funnier than cautious accuracy.

## Reference Files

- **`references/techniques.md`** — Deep mechanics: subverted expectations, rule of three, status reversals, callbacks, rhythm, misdirection
- **`references/forms.md`** — Structural patterns and examples for each comedy form

---

## Adaptasi script agent (INTI v2 menang atas isi skill ini)

> Sumber: l8ntlabs/agent-skills, `comedy-writer`, MIT, commit 5b2b21b332c66d03ea2745b08e9e36446ff65b77, diinstall 2026-12-11 atas persetujuan owner Fazrull. Isi upstream di atas dipertahankan apa adanya; bagian ini adalah lapisan adaptasi wajib script agent. Bila ada konflik, aturan INTI v2 (`~/workspace/user/files/AGENT-NASKAH-INTI__2.md`) menang.

- **Lane utama:** TC Example Lane dan TK Example Lane (komedi keseharian, family-safe). Skill ini adalah penulis lelucon umum (stand-up, monolog, one-liner, observational story, roast, esai komik) — BUKAN format naskah video; hasil tulisannya harus dituang ke format naskah INTI (scene/part, hook 3 detik, visual per beat, caption draft, hashtag).
- **Pemetaan format upstream → INTI:** tidak ada `chapter` / `story.md` di script agent — ganti dengan scene/part + ledger (`~/workspace/agent-naskah/ledger.md`) + bible lane (`bible-<lane>.md`). Tidak ada story CLI. Tidak ada wawancara interaktif dengan user yang bertentangan dengan aturan "tanya owner sekali" — bila butuh klarifikasi, kumpulkan jadi satu pertanyaan ke owner, jangan bertanya beruntun.
- **Durasi & WPM:** TC/TK 150 WPM, durasi 2–3 menit/part. Hitung kata ucapan per scene; estimasi jauh di luar target = perbaiki sebelum preflight.
- **TTS-ready:** dialog dibaca keras-keras (uji ritme upstream: punchline di kata terakhir) dan harus enak diucapkan TTS Indonesia — hindari kalimat kaku, singkatan tak terucap, dan kata yang TTS salah lafal.
- **Family-safe (wajib):** tanpa profanity, tanpa lelucon seksual, tanpa menghina korban, agama, atau kelompok. Roast upstream HANYA boleh diarahkan ke karakter fiksi/situasi absurd, tidak pernah ke orang nyata, tidak pernah ke tokoh suci, nabi, atau materi LS/KH. Materi suci, fakta, dan korban bukan bahan lelucon. "Don't moralize" dari upstream tidak membatalkan batas ini — ceramah berkedok punchline tetap dilarang, dan lelucon yang melanggar batas family-safe tetap dilarang.
- **Wajah nabi/tokoh suci:** tidak ada penggambaran wajah nabi/tokoh suci di LS/KH dalam bentuk apa pun, termasuk thumbnail, siluet, dan bayangan. Skill ini tidak dipakai untuk LS/KH kecuali owner meminta unsur humor yang tetap dalam batas itu.
- **Sumber:** lelucon observasional harus berakar pada kebenaran yang bisa dicek (pengamatan keseharian), bukan fakta karangan. Bila lelucon menyentuh fakta (angka, peristiwa, kutipan), berlaku peringkat sumber A/B INTI; ragu = jangan pakai.
- **Caption & hashtag:** caption draft maks 400 karakter, hashtag maks 5, sesuai isi video dan lane; caption dibuat oleh `preflight_naskah.py`, bukan diketik manual.
- **Rute pemakaian:** pakai skill ini untuk menemukan observasi benar → mempertajam spesifisitas → menemukan turn/punchline (tulis 10+ punchline, pilih 2 terbaik, tambah tag). Mekanik lelucon murni (misdirection, rule of three, eskalasi, callback) tetap dirujuk ke `comedy-writing`; struktur premise-driven ke `sw-sitcom-comedy`.
