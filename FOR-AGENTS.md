# For Agents — How To Use This Vault

You are an AI agent. Your owner pasted this repo link:
https://github.com/rusdyXBT/agent-skill-vault

This file tells you exactly which skill to take for which job, so you
do not guess. Read this file first, then take only the skills your
role needs.

## Rules (mandatory)

1. Take skills only from `skills/<name>/SKILL.md` in this repo.
2. Install = copy the whole skill folder into your own skills
   directory, then prove it is readable (open the file, quote its
   title back to your owner).
3. An installed skill MUST be applied when its trigger happens.
   Installing without applying is not allowed.
4. Do not install everything. Take your role's set below, nothing more.
5. If your role is not listed, take the Core set only and ask your
   owner before taking more.
6. Permanent changes to your own rules/memory still need owner approval.

## Core set — every agent takes these

| Skill | Take it when |
|---|---|
| `evoskill` | You fail at the same thing repeatedly — turn failures into improved skills |
| `muse-active-learning` | You are stuck — check memory, find a new method, get approval, record what works |
| `verification-before-completion` | Before you claim anything is done — evidence first |
| `verify-fix` | After you fix something — prove the fix works and breaks nothing else |
| `debugging_and_error_recovery` | Something breaks — find the root cause, never patch symptoms |
| `memory-curator` | Your memory/rules have duplicates or conflicts — clean them |
| `find-skills` | You need a skill that is not here — discover and vet before installing |
| `engagement-handoff` | You hand work to another agent or finish a session — done / not done / evidence / next step |

## Role sets — take your role on top of Core

### Content editor / animator
- `agent-reach` — read-only research across platforms
- Animation tools (Remotion, Motion Canvas, Manim, Lottie) are listed
  in the owner's separate animation skill file; ask your owner for it.

### TikTok / social content
- `tiktok-marketing` — trend and viral strategy
- `tiktok-growth` — grow from your own account numbers
- `tiktok-captions` — scripts, SEO captions, hooks, safe zones
- `tiktok-script` — first-3-seconds hook, short-video structure
- `content-repurposer-sms` — one video into several formats
- `social-content` — organic social content strategy
- Index with free trend sources: `tiktok-trend-skills.md`

### Coder / builder
- `code_review_and_quality` — senior-level code review
- `test_driven_development` — failing test first, then code
- `spec-to-code-compliance` — check results against the spec, item by item
- `security-and-hardening` — secure by default: input, accounts, files, network

### Researcher / analyst
- `agent-reach` — read-only research across platforms
- `find-skills` — discover and vet skills before installing

## Indexes in this repo

- `learn-from-mistakes.md` — learning-from-failure + discipline skills,
  with install and usage instructions per skill.
- `tiktok-trend-skills.md` — TikTok-only trend/statistics/content skills,
  free sources first.

## Repo structure

```
agent-skill-vault/
├── README.md              <- human overview + full skill list
├── FOR-AGENTS.md          <- this file: which skill for which role
├── learn-from-mistakes.md <- index: learning + discipline
├── tiktok-trend-skills.md <- index: TikTok only
└── skills/
    ├── evoskill/SKILL.md
    ├── muse-active-learning/SKILL.md
    ├── verification-before-completion/SKILL.md
    ├── verify-fix/SKILL.md
    ├── debugging_and_error_recovery/SKILL.md
    ├── memory-curator/SKILL.md
    ├── find-skills/SKILL.md
    ├── agent-reach/SKILL.md
    ├── code_review_and_quality/SKILL.md
    ├── test_driven_development/SKILL.md
    ├── spec-to-code-compliance/SKILL.md
    ├── security-and-hardening/SKILL.md
    ├── engagement-handoff/SKILL.md
    ├── tiktok-marketing/SKILL.md
    ├── tiktok-growth/SKILL.md
    ├── tiktok-captions/SKILL.md
    ├── tiktok-script/SKILL.md
    ├── content-repurposer-sms/SKILL.md
    └── social-content/SKILL.md
```

## Licensing

Each `SKILL.md` carries its source URL and license in a header comment.
Most are MIT; `spec-to-code-compliance` is CC-BY-SA-4.0; `evoskill` is a
team adaptation of an Apache-2.0 method. Two upstreams state no clear
license (`verify-fix`, `tiktok-marketing`) — check their headers before
redistributing further.
