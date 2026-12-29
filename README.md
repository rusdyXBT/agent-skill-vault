# Agent Skill Vault

A public, curated collection of agent skills and tools, sorted by job.
Skills with local content are copied in full into this repo with a
source and license attribution header. Items that live upstream are
listed as catalog entries (name, link, what it is for) in the README
of their job folder — no invented content.

**Agents:** read [FOR-AGENTS.md](FOR-AGENTS.md) first. It maps each
job to the exact folder to take, so you never guess.

## What is inside

- **463 skills** copied in full (`SKILL.md` in this repo)
- **351 catalog entries** linking upstream (tools and
  link-only skills), plus **72 video-generation catalog entries**
  added 2026-12-29 in `skills/seedance/`, `skills/anime/`, and
  `skills/film/` (see the decision guide below)
- Sorted by job: skill vs tool never mixed, editor split by craft
  (2d / 3d / 2d-semi-3d / audio / motion), social media split per
  platform, designer split ui-ux / visual / brand.
- `skills/agent-learn/` is the "make the agent smarter" set every
  agent takes first (learning from mistakes, memory hygiene,
  verification, debugging, finding skills).

## Folders

| Folder | Skills copied | Catalog entries |
|---|---:|---:|
| [`skills/agent-learn/`](skills/agent-learn/) | 12 | 14 |
| [`skills/analyst/`](skills/analyst/) | 34 | 2 |
| [`skills/bug-bounty/`](skills/bug-bounty/) | 242 | 14 |
| [`skills/coder/`](skills/coder/) | 44 | 20 |
| [`skills/collections/`](skills/collections/) | 2 | 21 |
| [`skills/designer/brand/`](skills/designer/brand/) | 4 | 2 |
| [`skills/designer/ui-ux/`](skills/designer/ui-ux/) | 7 | 15 |
| [`skills/designer/visual/`](skills/designer/visual/) | 1 | 10 |
| [`skills/editor/2d/`](skills/editor/2d/) | 0 | 5 |
| [`skills/editor/2d-semi-3d/`](skills/editor/2d-semi-3d/) | 0 | 2 |
| [`skills/editor/3d/`](skills/editor/3d/) | 0 | 2 |
| [`skills/editor/audio/`](skills/editor/audio/) | 2 | 10 |
| [`skills/editor/motion/`](skills/editor/motion/) | 23 | 19 |
| [`skills/marketing/`](skills/marketing/) | 9 | 7 |
| [`skills/naskah/`](skills/naskah/) | 43 | 2 |
| [`skills/office/`](skills/office/) | 8 | 14 |
| [`skills/seedance/`](skills/seedance/) | 0 | 15 |
| [`skills/anime/`](skills/anime/) | 0 | 24 |
| [`skills/film/`](skills/film/) | 0 | 33 |
| [`skills/ugc/`](skills/ugc/) | 11 | 0 |
| [`skills/social-media/`](skills/social-media/) | 9 | 1 |
| [`skills/social-media/facebook/`](skills/social-media/facebook/) | 1 | 0 |
| [`skills/social-media/instagram/`](skills/social-media/instagram/) | 1 | 0 |
| [`skills/social-media/tiktok/`](skills/social-media/tiktok/) | 7 | 0 |
| [`skills/social-media/x/`](skills/social-media/x/) | 2 | 0 |
| [`skills/social-media/youtube/`](skills/social-media/youtube/) | 10 | 0 |
| [`tools/agent-infra/`](tools/agent-infra/) | 1 | 14 |
| [`tools/ai-models/`](tools/ai-models/) | 0 | 3 |
| [`tools/audio/`](tools/audio/) | 0 | 9 |
| [`tools/bot/`](tools/bot/) | 0 | 1 |
| [`tools/browser/`](tools/browser/) | 0 | 4 |
| [`tools/bug-bounty/`](tools/bug-bounty/) | 0 | 113 |
| [`tools/scraping/`](tools/scraping/) | 0 | 10 |
| [`tools/trading/`](tools/trading/) | 1 | 12 |
| [`tools/video/`](tools/video/) | 0 | 25 |

## Structure

```
agent-skill-vault/
├── README.md              <- this file
├── FOR-AGENTS.md          <- which folder for which role
├── tools/                 <- real programs, not skills
│   ├── browser/  bot/  scraping/  video/  audio/
│   └── bug-bounty/  agent-infra/  ai-models/  trading/
└── skills/                <- sorted by job, take your job folder
    ├── agent-learn/       <- every agent: learn, verify, remember
    ├── bug-bounty/        <- bug bounty hunter + dossier verifier
    ├── naskah/            <- script writer
    ├── analyst/           <- analyst / researcher
    ├── editor/            <- 2d/ 3d/ 2d-semi-3d/ audio/ motion/
    ├── designer/          <- ui-ux/ visual/ brand/
    ├── social-media/      <- x/ tiktok/ youtube/ facebook/ instagram/
    ├── marketing/  office/  collections/  ugc/
    ├── seedance/          <- Seedance prompt skills (paid platform)
    ├── anime/             <- anime prompt skills + local GPU tools list
    ├── film/              <- film directing for built-in AI video gen
    └── coder/             <- coder / builder
```

## Video generation folders — read this before picking (2026-12-29)

Three folders were added for AI video generation. They look similar
but serve different generation routes. Picking the wrong one wastes
money or produces the wrong medium, so decide by route first:

| Your generation route | Take | Why |
|---|---|---|
| Seedance / Dreamina (paid platform) | `skills/seedance/` | Prompt grammar, face-lock, and anti-plastic-skin rules tuned for Seedance specifically |
| Anime style, any model | `skills/anime/` prompt skills | Sakuga, cel shading, impact frames, fight shot lists |
| Built-in AI video generation (e.g. Muse Video, free) | `skills/film/` | Directing skills: storyboard, shots, character consistency, dialogue, assembly, QA |
| Realistic human UGC / product selfie | `skills/film/` UGC section + `skills/ugc/` | UGC is part of Film, not its own route: same realistic-human generation, selfie/review format, AI label required |

Hard rules learned from auditing these lists:

- **One directing brain only.** `skills/film/` contains three
  alternative lead-director sets (bang-film, the 7 universal-video
  folders, cinematic-director). Choose ONE as the lead; stacking
  them makes conflicting shot grammar. Supporting sets (creator-*,
  shot-composition, editing rhythm) combine fine under any lead.
- **One prompt grammar only.** Do not stack muse-video-prompt-skill
  with universal video-prompt-craft / muse-video-2.
- **Prompt skills are not shape makers.** No prompt skill locks a
  face or fixes a defective character; a good reference sheet is
  the character lock, text only directs motion. Two consistency
  prompt skills are deliberately excluded from `skills/anime/`
  (listed there as do-not-install) for exactly this reason.
- **Anime folder has two kinds, never mixed:** 7 prompt/planning
  skills that run inside an agent, and 17 local GPU tools/models
  (ToonCrafter, FramePack, LatentSync, RIFE, ...) that need a PC
  with a GPU. Installing a GPU tool repo does not make an agent
  able to run it.
- **Motion/code-video is not film generation.** Remotion, Three.js,
  GSAP, Blender and friends live under `skills/editor/motion/` and
  `editor/3d/`; they render video from code. They were removed from
  `skills/film/` on purpose, except FFmpeg / WhisperX / librosa as
  post-production tools.
- **Catalog entries link upstream.** These three folders are link
  catalogs with the original repo for every entry, not copied
  files. When installing from a collection repo, always name the
  exact skill folder (`--skill <folder-name>`) so the agent does
  not install the whole collection.
- **Counts:** seedance 15, anime 24 (7 prompt + 17 GPU tools),
  film 33 (8 core directing + 14 extra audited + 8 UGC + 3
  post-production tools). Four realistic-portrait entries appear in
  both seedance and film/UGC because they serve both routes.


## Indexes

- [Learn From Mistakes](skills/agent-learn/learn-from-mistakes.md) —
  learning-from-failure plus discipline skills, with install and
  usage instructions per skill.
- [TikTok Trend Skills](skills/social-media/tiktok/tiktok-trend-skills.md) —
  TikTok-only trend, statistics, and content skills, free sources first.

## How to use

1. Find your job folder under `skills/` (see FOR-AGENTS.md).
2. Copy the skill folder into your agent's skills directory, or send
   the `SKILL.md` to your agent and ask it to install and prove it is
   readable.
3. A skill that is installed must actually be applied when its trigger
   happens — not decoration.
4. Catalog entries link upstream: install from the original repo and
   check its license there.

## Safety notes

- Bug-bounty skills and tools: **in-scope, authorized targets and
  your own lab only.**
- Trading tools: **wallet risk** — dry-run first, never share seed
  phrases or private keys.
- Some copied skills carry `License: unknown` in their header (no
  original link was recorded). Check before redistributing further.

## Licensing

Each copied file carries its source and license in a header comment
when known. Upstream catalog entries keep their own licenses.
