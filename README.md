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
  link-only skills), plus 72 video entries in
  `skills/seedance/`, `skills/anime/`, and `skills/film/`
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

## Video folders: which one to take

Pick by how you generate the video:

| You generate with | Take this folder |
|---|---|
| Seedance / Dreamina | `skills/seedance/` |
| Anime style | `skills/anime/` |
| Built-in AI video (for example Muse Video) | `skills/film/` |
| UGC, realistic human, product selfie | `skills/film/` UGC part + `skills/ugc/` |

Rules:

1. In `skills/film/`, pick one lead director set only:
   bang-film, the 7 universal folders, or cinematic-director.
   Do not use all three at once.
2. Use one prompt style only. Do not mix muse-video-prompt-skill
   with universal video-prompt-craft.
3. A prompt skill cannot lock a face. Use a clear reference
   image for the face, and write only the movement in text.
4. `skills/anime/` has two parts: 7 prompt skills for agents,
   and 17 tools that need a GPU computer. Do not mix them.
5. Motion and code video (Remotion, Three.js, GSAP) are in
   `skills/editor/motion/`. That is not film generation.
6. These folders list links to the original repos. When you
   install from a collection repo, name the exact folder:
   `--skill <folder-name>`.

Counts: seedance 15, anime 24, film 33.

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
