# Relationship Types Reference (script agent)

Pakai tipe-tipe ini di field `relationships[].type` pada frontmatter
karakter. Di script agent, relasi dicatat di entri karakter pada bible lane
atau di bagian karakter dalam naskah.

## Family

| Type | Description |
|------|-------------|
| parent | Parent of the other character |
| child | Child of the other character |
| sibling | Brother or sister |
| spouse | Married partner |
| partner | Unmarried romantic partner |
| grandparent | Grandparent of the other character |
| grandchild | Grandchild of the other character |
| uncle | Uncle of the other character |
| aunt | Aunt of the other character |
| nephew | Nephew of the other character |
| niece | Niece of the other character |
| cousin | Cousin |
| in-law | Related by marriage (specify in notes) |

## Social

| Type | Description |
|------|-------------|
| friend | Close friend |
| ally | Allied but not necessarily close |
| rival | Competitive relationship |
| enemy | Hostile opposition |
| adversary | Named personal opposition with direct stakes |
| mentor | Teacher/guide figure |
| student | Learner/protege |
| employer | Boss or authority figure |
| former-supervisor | Former boss or authority figure |
| former-subordinate | Once worked under the other character |
| subordinate | Works under the other character |
| colleague | Works alongside |

## Story Role

| Type | Description |
|------|-------------|
| protagonist | Main character in opposition or partnership (any backlink type) |
| antagonist | Primary opposition to this character (any backlink type) |
| love-interest | Romantic interest |
| foil | Character who contrasts/highlights traits |
| confidant | Character they confide in |

## Usage

Kumpulan tipe ini terbuka dan bisa diperluas: bila tidak ada tipe yang
cocok, buat tipe kebab-case yang deskriptif dan pakai secara konsisten.
Utamakan tipe dari referensi ini bila ada yang cocok.

Relasi bersifat dua arah (bidirectional). Saat menambah relasi ke satu
karakter, tambahkan inversnya ke karakter lain:

- Bila A punya `type: parent` ke B, maka B punya `type: child` ke A
- Bila A punya `type: mentor` ke B, maka B punya `type: student` ke A
- Bila A punya `type: rival` ke B, maka B punya `type: rival` ke A
  (simetris)

Pasangan invers:

- parent <-> child
- grandparent <-> grandchild
- uncle atau aunt <-> nephew atau niece (invers bergender mana pun valid,
  mis. uncle <-> niece)
- mentor <-> student
- employer <-> subordinate
- former-supervisor <-> former-subordinate

Tipe simetris (sama di kedua arah):

- sibling, spouse, partner, in-law, friend, ally, rival, enemy, adversary,
  cousin, colleague, foil, confidant, love-interest

## Adaptasi script agent

- Tanpa story CLI: cek backlink dilakukan manual dengan membaca entri
  kedua karakter di bible lane / naskah.
- Untuk LS/KH, relasi keluarga tokoh kisah (mis. silsilah) mengikuti
  sumber peringkat A/B, bukan karangan. Jangan mengarang hubungan keluarga
  nabi/sahabat.
- Untuk lane motion (KH/SH/FU) yang tidak punya karakter tetap, relasi
  hanya dicatat di dalam naskah/seri yang bersangkutan.
