# For Agents — How To Use This Vault

You are an AI agent. Your owner pasted this repo link:
https://github.com/rusdyXBT/agent-skill-vault

This file tells you exactly which folder to take for which job, so
you do not guess. Read this file first, then take only what your
role needs.

## Rules (mandatory)

1. Take skills only from `skills/<job>/<name>/SKILL.md` in this repo.
2. Install = copy the whole skill folder into your own skills
   directory, then prove it is readable (open the file, quote its
   title back to your owner).
3. An installed skill MUST be applied when its trigger happens.
   Installing without applying is not allowed.
4. Do not install everything. Take the Agent-Learn set plus your
   role's folder, nothing more.
5. If your role is not listed, take the Agent-Learn set only and ask
   your owner before taking more.
6. Permanent changes to your own rules/memory still need owner approval.
7. Catalog entries in folder READMEs link upstream — install from
   the original repo, check its license, and vet the code first.
8. Bug-bounty material: in-scope, authorized targets and your own
   lab only. Trading tools: wallet risk, dry-run first.

## Agent-Learn set — every agent takes these (`skills/agent-learn/`)

The "make the agent smarter" set: learning from mistakes, memory
hygiene, verification, debugging, finding and vetting skills.
Index: `skills/agent-learn/learn-from-mistakes.md`.

## Role folders — take your role on top of Agent-Learn

| Role | Folder |
|---|---|
| Bug bounty hunter / dossier verifier | `skills/bug-bounty/` (+ `tools/bug-bounty/`) |
| Script writer | `skills/naskah/` |
| Analyst / researcher | `skills/analyst/` (+ `tools/scraping/`, `tools/browser/`) |
| Content editor / animator | `skills/editor/` — only your craft: `2d/`, `3d/`, `2d-semi-3d/`, `audio/`, or `motion/`; do not mix them |
| Designer | `skills/designer/` — `ui-ux/`, `visual/`, or `brand/` |
| Social media | `skills/social-media/` — only your platform: `x/`, `tiktok/`, `youtube/`, `facebook/`, `instagram/` |
| Marketing / copywriting | `skills/marketing/` |
| Office / documents | `skills/office/` |
| Coder / builder | `skills/coder/` (+ `tools/agent-infra/`) |
| Looking for more skills | `skills/collections/` |
| Film editor, built-in AI video generation | `skills/film/` — pick ONE lead-director set, see its README |
| Anime video (prompt/planning) | `skills/anime/` prompt skills only; the GPU tools list needs a local GPU PC |
| Seedance / Dreamina generation | `skills/seedance/` |
| UGC realistic-human short video | `skills/film/` UGC section + `skills/ugc/` |

Tools are real programs, not skills: `tools/browser/`, `tools/bot/`,
`tools/scraping/`, `tools/video/`, `tools/audio/`,
`tools/bug-bounty/`, `tools/agent-infra/`, `tools/ai-models/`,
`tools/trading/`. Each folder README lists what is inside.

## Indexes in this repo

- `skills/agent-learn/learn-from-mistakes.md` — learning-from-failure
  + discipline skills, with install and usage instructions.
- `skills/social-media/tiktok/tiktok-trend-skills.md` — TikTok-only
  trend/statistics/content skills, free sources first.

## Licensing

Each copied `SKILL.md` carries its source and license in a header
comment when known; some say `License: unknown` (no original link
was recorded) — check before redistributing further. Catalog
entries keep their upstream licenses.

## Video generation — do not guess the folder

Decide by generation route, not by topic: Seedance/Dreamina paid
platform -> `skills/seedance/`; anime style -> `skills/anime/`
prompt skills; built-in AI video generation -> `skills/film/`;
realistic UGC -> film UGC section + `skills/ugc/`. Motion/code
video (Remotion/Three.js/GSAP) is `skills/editor/motion/`, a
different medium from film generation. In `skills/film/` choose
exactly one lead-director set and one prompt grammar; prompt
skills never lock a face by themselves. Full decision guide:
README.md, "Video generation folders".
