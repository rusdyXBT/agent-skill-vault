# Real People and Permissions (script agent)

**This is a flagging checklist, not legal advice.** Law on defamation,
privacy, publicity rights, and copyright differs by country and changes.
Tell the user so, and recommend a lawyer who advises publishers before
publishing any naskah this pass flags as high risk.

## Real-people pass

### 1. List every real or recognisable person and organisation

Include public figures, historical figures, real businesses and
institutions, and invented characters recognisably based on a real,
identifiable person (the author's ex, a former boss, a local figure).
A changed name does not help if the person can still be identified by
job, place, appearance, or events. For Example Lane / Example Lane this
includes nabi, sahabat nabi, ulama, dan tokoh sejarah Islam; for
Example Lane / Example Lane true story, orang nyata dalam kisah tersebut.

### 2. Classify each portrayal

| Portrayal | Typical risk | Action |
|-----------|--------------|--------|
| Long-dead historical figure, documented acts | Low for defamation in many jurisdictions | Research accuracy; mark invented scenes as invented in the author's note if the naskah presents itself as historical |
| Public figure, background mention or public acts | Low to moderate | Keep to the public record; avoid invented private conduct |
| Living person shown committing a crime, affair, dishonesty, illness, or other discreditable act they did not do | High | Flag for a lawyer; consider fictionalising fully |
| Invented character recognisably based on a private living person | High, and a frequent source of disputes | Change enough identifying details that the person cannot be recognised, not just the name |
| Real business or institution shown as corrupt, negligent, or dangerous | Moderate to high | Invent the organisation, or flag for a lawyer |
| Real person shown sympathetically or neutrally in a plausible way | Lower, but privacy and publicity rights can still apply | Note it; ask the user whether consent was sought |
| Prophet / companion / holy figure (LS, KH) | Special: accuracy + adab | Wajah tidak ditampilkan (cahaya/dari belakang/narasi); kisah hanya dari sumber A/B; hadits sahih/hasan + kitab+nomor |

A disclaimer that "any resemblance is coincidental" does not reliably
protect a recognisable portrayal. Satire and obvious fantasy can be
treated differently; that judgement belongs to a lawyer.

### 3. Record the risk

Record per risky portrayal in the ledger entry for the naskah: who is
portrayed, what the prose asserts, what is documented (with sources,
peringkat A/B) versus invented, and the decision taken. After a legal
read, add `publishing lawyer` to the entry's `reviewed-by` list (or
the lawyer's name with consent). A note with a `risk` used in a final
naskah without `reviewed-by` is a QC finding that blocks preflight
until the owner decides.

## Permissions for quoted material

### What usually needs permission

- **Song lyrics.** Even a line or two usually needs permission from the
  music publisher, and fees can be significant. Song titles and artist
  names are generally not protected and can be mentioned freely. Suggest
  referring to the song, paraphrasing the feeling, or writing original
  lyrics for an invented band.
- **Poems.** Short poems are whole works; quoting a stanza is a large
  share. Treat as needing permission unless public domain.
- **Prose epigraphs and extracts** from in-copyright works.
- **Images, maps, and artwork** not made by the author or licensed.

### Fair use is not a plan

Fair use (US) and fair dealing (UK, Canada, and elsewhere, generally
narrower) are case-by-case defences, not permissions. Publishers commonly
require written permission for epigraphs and lyrics regardless. Never
tell the user a quotation "is fair use"; say it may need permission and
that a lawyer or the publisher's permissions team decides.

### Public domain depends on place and date

In the United States, the public-domain cutoff for published works moves
forward every January 1; in the UK and EU, protection generally runs for
70 years after the author's death. Translations and new editions can
carry their own copyright. Ask the user to confirm status for their
market; do not assert it from memory.

### Qur'an verses and hadith (LS, KH — aturan script agent)

- Ayat Qur'an: wajib sebut surah + nomor ayat; teks Arab disalin dari
  API/mushaf (AlQuran Cloud `https://api.alquran.cloud/v1`, edisi
  `quran-uthmani` + terjemahan `id.indonesian`), BUKAN dari ingatan.
- Hadits: wajib sahih/hasan + kitab + nomor yang bisa dicek; derajat
  tidak jelas = jangan pakai; dhaif/maudhu' dilarang. API hadits hanya
  alat ambil teks, bukan bukti derajat — cek silang satu sumber lagi
  bila ragu.
- Sumber kutipan agama dicatat di naskah dengan peringkat A/B.
  Peringkat C tidak dipakai.

## Permission fields (dicatat di ledger / kepala naskah)

Each epigraph or quoted passage records its state:

```yaml
permission: pending
rights-holder: "Estate of the poet, via Example Music Publishing"
credit: "Lines from 'Song Title' by Author Name. Used by permission."
```

- `permission`: `not-needed` (original text, or the user confirms no
  permission applies), `pending` (requested, not yet granted),
  `granted` (written permission received), `public-domain`.
- `rights-holder`: who granted or must grant it. Required for `granted`.
- `credit`: the exact wording the rights-holder requires; print it where
  they specify (often the copyright page or acknowledgments, or in the
  video caption/description for naskah video).

For quotations inside scenes, record the permission in the ledger
entry for the naskah.

A `pending` quotation must NOT go into a naskah sent to the editor —
flag it in the ledger and hold the send until the status is clear,
unless the owner decides otherwise explicitly.

## Permission request checklist

Help the user draft the request; the user sends it. Include: the exact
text to be quoted, where it appears, the naskah title, publisher or
self-published, formats (video, print, ebook, audio), territories,
print run or expected sales, price, and publication date. Keep the
written reply with the project records outside the naskah.
