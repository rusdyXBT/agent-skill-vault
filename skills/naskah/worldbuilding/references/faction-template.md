> Adaptasi script agent: template ini dipakai untuk entri di bagian
> "Dunia & Setting" bible lane (`~/workspace/agent-naskah/bible-<lane>.md`),
> bukan file `worldbuilding/factions/`. Tanpa story CLI; daftar isi bible
> dirawat manual. LS/KH: tipe `religion` hanya untuk kelompok/lembaga
> nyata bersumber A/B, bukan faksi agama rekaan.

# Faction Template


Use this template when creating a faction file at `worldbuilding/factions/{faction-name-kebab}.md`.


```yaml

---

name: "{Faction Name}"

type: {family|guild|government|military|religion|company|community|criminal|other}

status: {active|hidden|declining|defeated|disbanded|unknown}

members:
  - {character-kebab}

locations:
  - {location-kebab}

tags:
  - {tag-1}

---

```


## Purpose

What this faction wants and why it exists.


## Power Base

Resources, influence, territory, legitimacy, secrets, rituals, or leverage.


## Members

Important members and their roles.


## Conflicts

Internal divisions and external opposition.
