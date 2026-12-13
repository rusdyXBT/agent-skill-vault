# Question Template

> **Catatan script agent:** Template ini dipakai untuk pertanyaan
> kontinuitas/misteri di `CATATAN KONTINUITAS` naskah + bible lane,
> bukan file `continuity/questions/{nama}.md` hulu. `chapter` = part
> naskah. Tanpa story CLI; status diperbarui dengan tangan.

Use this template for open mystery or continuity-question records in `CATATAN KONTINUITAS` + the lane bible.

```yaml
---
title: "{Question}"
status: {open|answered|resolved|abandoned|dropped}
introduced: Part-{NN}
resolved: ""
characters:
  - {character-kebab}
---
```

Leave `resolved` empty while the question is `open`: set it, together with `status: answered` or `resolved`, only once the answer is on the page. Plan when it should land under "Resolution Plan". `introduced` may name a part that is not written yet.

## Question

What needs to be answered or protected for continuity.

## Evidence

Known clues, constraints, and contradictions.

## Resolution Plan

How and when the answer should land.
