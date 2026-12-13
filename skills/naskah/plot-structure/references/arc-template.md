# Arc Template

> **Catatan script agent:** Template ini dipakai untuk entri arc di ledger
> lane (`~/workspace/agent-naskah/ledger.md`), bukan file
> `plot/arcs/{nama}.md` hulu. `chapter` = part naskah. Tanpa story CLI;
> tulis entri dengan tangan. Karakter dirujuk dari bible lane.

Use this template when creating a new arc entry in the lane ledger.

```yaml
---
name: "{Arc Name}"
type: {main|subplot|character|thematic}
status: {planned|in-progress|resolved}
characters:
  - {character-kebab}
themes:
  - {theme}
acts:
  - {act-1|act-2|act-3}
---
```

## Setup

The initial state of affairs. What's normal before the arc begins. The inciting incident that sets this arc in motion.

## Rising Action

Key escalations, complications, and developments. List in order:

1. {First escalation}
2. {Second escalation}
3. {Complication or reversal}

## Climax

The turning point of this arc. The moment of highest tension where the outcome is decided.

## Resolution

How the arc resolves. What changes as a result. How the world and characters are different.

## Plot Points

Ordered list of specific story events, linked to parts:

| # | Plot Point | Act | Part | Status | Notes |
|---|------------|-----|------|--------|-------|
| 1 | | | | planned | |

## Foreshadowing

Track what's planted and where it pays off:

| Planted | Payoff | Part Planted | Part Payoff | Status |
|---------|--------|--------------|-------------|--------|
| | | | | {planned|planted|paid-off} |
