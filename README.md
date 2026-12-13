# Agent Skill Vault

A public, curated collection of agent skills — copied in full into this
repo, sorted by job. No link-only entries: if a skill is listed here,
its actual `SKILL.md` content is in this repo, with a source and
license attribution header.

**Agents:** read [FOR-AGENTS.md](FOR-AGENTS.md) first. It maps each
job to the exact skill folder to take, so you never guess.

## Structure

```
agent-skill-vault/
├── README.md              <- this file
├── FOR-AGENTS.md          <- which skill for which role
├── learn-from-mistakes.md <- index: learning + discipline
├── tiktok-trend-skills.md <- index: TikTok only
├── tools/                 <- real programs, not skills
│   ├── browser/           <- browsers / browser automation
│   ├── bot/               <- chat bot frameworks (LangBot)
│   ├── scraping/          <- web scraping / research
│   ├── video/             <- video processing
│   ├── audio/             <- audio / voice processing
│   ├── bug-bounty/        <- recon / hunting tools (in-scope only)
│   ├── agent-infra/       <- agent infrastructure
│   ├── ai-models/         <- local / free AI models
│   └── trading/           <- trading tools (wallet risk: read warnings)
└── skills/                <- sorted by job, take your job folder
    ├── core/              <- every agent
    ├── memory/            <- memory hygiene
    ├── bug-bounty/        <- bug bounty hunter + dossier verifier
    ├── naskah/            <- script writer
    ├── analyst/           <- analyst / researcher
    ├── editor/            <- content editor / animator
    │   ├── 2d/            <- flat 2D
    │   ├── 3d/            <- full 3D
    │   ├── 2d-semi-3d/    <- 2D with depth/parallax
    │   ├── audio/         <- voice / narration
    │   └── motion/        <- motion graphics / explanation
    ├── designer/          <- designer
    │   ├── ui-ux/         <- UI / UX design
    │   ├── visual/        <- visual / poster / generative art
    │   └── brand/         <- logo / identity / brand
    ├── social-media/      <- social media, split per platform
    │   ├── x/             <- X
    │   ├── tiktok/        <- TikTok
    │   ├── youtube/       <- YouTube
    │   ├── facebook/      <- Facebook
    │   └── instagram/     <- Instagram
    ├── marketing/         <- marketing / copywriting
    ├── office/            <- office / documents / slides
    ├── collections/       <- curated skill collections / indexes
    └── coder/             <- coder / builder
```

## Skills by job

### Core — every agent
- [evoskill](skills/core/evoskill/SKILL.md) — turn repeated failures into improved skills
- [muse-active-learning](skills/core/muse-active-learning/SKILL.md) — when stuck: check memory, find a new method, get approval, record what works
- [verification-before-completion](skills/core/verification-before-completion/SKILL.md) — evidence before claiming done
- [verify-fix](skills/core/verify-fix/SKILL.md) — prove a fix works and breaks nothing else
- [debugging_and_error_recovery](skills/core/debugging_and_error_recovery/SKILL.md) — root cause, never patch symptoms
- [find-skills](skills/core/find-skills/SKILL.md) — discover and vet skills before installing
- [engagement-handoff](skills/core/engagement-handoff/SKILL.md) — clean handoff: done / not done / evidence / next step

### Memory
- [memory-curator](skills/memory/memory-curator/SKILL.md) — keep memory and rules free of duplicates, conflicts, and stale entries

### Bug bounty
- Coming soon — curated bug-bounty skills will land in [`skills/bug-bounty/`](skills/bug-bounty/).

### Naskah (script writer)
- Coming soon — curated script-writing skills will land in [`skills/naskah/`](skills/naskah/).

### Analyst / researcher
- [agent-reach](skills/analyst/agent-reach/SKILL.md) — read-only research access across platforms

### Editor / animator
- [`skills/editor/2d/`](skills/editor/2d/) — flat 2D animation
- [`skills/editor/3d/`](skills/editor/3d/) — full 3D
- [`skills/editor/2d-semi-3d/`](skills/editor/2d-semi-3d/) — 2D with depth/parallax
- [`skills/editor/audio/`](skills/editor/audio/) — voice / narration
- [`skills/editor/motion/`](skills/editor/motion/) — motion graphics / explanation

### Social media — TikTok
- [tiktok-marketing](skills/tiktok/tiktok-marketing/SKILL.md) — trend and viral strategy
- [tiktok-growth](skills/tiktok/tiktok-growth/SKILL.md) — grow from your own account numbers
- [tiktok-captions](skills/tiktok/tiktok-captions/SKILL.md) — scripts, SEO captions, hooks, safe zones
- [tiktok-script](skills/tiktok/tiktok-script/SKILL.md) — first-3-seconds hook, short-video structure
- [content-repurposer-sms](skills/tiktok/content-repurposer-sms/SKILL.md) — one video into several formats
- [social-content](skills/tiktok/social-content/SKILL.md) — organic social content strategy

### Designer
- [`skills/designer/ui-ux/`](skills/designer/ui-ux/) — UI / UX design
- [`skills/designer/visual/`](skills/designer/visual/) — visual / poster / generative art
- [`skills/designer/brand/`](skills/designer/brand/) — logo / identity / brand

### Social media (other platforms)
- [`skills/social-media/x/`](skills/social-media/x/) — X
- [`skills/social-media/youtube/`](skills/social-media/youtube/) — YouTube
- [`skills/social-media/facebook/`](skills/social-media/facebook/) — Facebook
- [`skills/social-media/instagram/`](skills/social-media/instagram/) — Instagram

### Marketing / office / collections
- [`skills/marketing/`](skills/marketing/) — marketing / copywriting
- [`skills/office/`](skills/office/) — office / documents / slides
- [`skills/collections/`](skills/collections/) — curated skill collections / indexes

### Coder / builder
- [code_review_and_quality](skills/coder/code_review_and_quality/SKILL.md) — senior-level code review
- [test_driven_development](skills/coder/test_driven_development/SKILL.md) — failing test first, then code
- [spec-to-code-compliance](skills/coder/spec-to-code-compliance/SKILL.md) — check results against the spec, item by item
- [security-and-hardening](skills/coder/security-and-hardening/SKILL.md) — secure by default: input, accounts, files, network

## Tools

Real programs, separate from skills: see [`tools/`](tools/) —
sorted into `browser/`, `bot/`, `scraping/`, `video/`, `audio/`,
`bug-bounty/`, `agent-infra/`, `ai-models/`, `trading/`.

## Indexes

- [Learn From Mistakes](learn-from-mistakes.md) — learning-from-failure
  skills plus general smart-work / discipline skills, with install and
  usage instructions per skill.
- [TikTok Trend Skills](tiktok-trend-skills.md) — TikTok-only trend,
  statistics, and content skills, free sources first.

## How to use

1. Find your job folder under `skills/`.
2. Copy the skill folder into your agent's skills directory, or send
   the `SKILL.md` to your agent and ask it to install and prove it is
   readable.
3. A skill that is installed must actually be applied when its trigger
   happens — not decoration.

## Licensing

Each copied file carries its source URL and license in a header comment.
Most are MIT; `spec-to-code-compliance` is CC-BY-SA-4.0; `evoskill` is a
team adaptation of an Apache-2.0 method. Two upstreams state no clear
license (`verify-fix`, `tiktok-marketing`) — see their headers before
redistributing further.
