> Adaptasi script agent: template ini dipakai untuk entri di bagian
> "Dunia & Setting" bible lane (`~/workspace/agent-naskah/bible-<lane>.md`),
> bukan file `worldbuilding/artifacts/`. Tanpa story CLI; rujuk silang
> dicek manual. LS/KH: artefak bersejarah/religius hanya dicatat bila
> bersumber A/B; jangan mengarang asal-usul atau khasiat gaib.

# Artifact Template


Use this template when creating an artifact file at `worldbuilding/artifacts/{artifact-name-kebab}.md`.


```yaml

---

name: "{Artifact Name}"

type: {object|weapon|document|technology|relic|symbol|resource|other}

status: {active|lost|destroyed|hidden|transferred|unknown}

owner: {character-or-faction-kebab}

location: {location-kebab}

tags:
  - {tag-1}

---

```


## Description

What the artifact looks like and how readers recognize it.


## Function

What it can do, what it cannot do, and what it costs.


## History

Origin, prior owners, and story-relevant events.


## Current State

Current owner, location, condition, and unresolved risks.
