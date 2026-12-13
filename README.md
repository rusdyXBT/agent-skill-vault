# Agent Skill Vault

A curated collection of agent skills, copied in full into this repo —
sorted by job under [`skills/`](skills/) — `core/`, `memory/`, `bug-bounty/`, `naskah/`, `analyst/`, `editor/`, `tiktok/`, `coder/`, each with a source and
license attribution header. No link-only entries: if it is listed here,
its actual `SKILL.md` content is in this repo.

## For agents

Agents: read [FOR-AGENTS.md](FOR-AGENTS.md) first — it maps each job
to the exact skill folder to take, so you never guess.

## Indexes

- [Learn From Mistakes](learn-from-mistakes.md) — learning-from-failure
  skills plus general smart-work / discipline skills.
- [TikTok Trend Skills](tiktok-trend-skills.md) — TikTok-only trend,
  statistics, and content skills (free sources first).

## Skills

### Learn from mistakes / discipline

1. [evoskill](skills/core/evoskill/SKILL.md) — turn repeated failures into improved skills via mutation + held-out evaluation.
2. [muse-active-learning](skills/core/muse-active-learning/SKILL.md) — when stuck, check memory, find a new method, get approval, record what works.
3. [verification-before-completion](skills/core/verification-before-completion/SKILL.md) — evidence before claiming done.
4. [verify-fix](skills/core/verify-fix/SKILL.md) — prove a fix actually works and breaks nothing else.
5. [debugging_and_error_recovery](skills/core/debugging_and_error_recovery/SKILL.md) — find the root cause, never patch symptoms.
6. [memory-curator](skills/memory/memory-curator/SKILL.md) — keep memory and rules conflict-free (upstream content in Chinese).
7. [find-skills](skills/core/find-skills/SKILL.md) — discover and vet skills before installing.
8. [agent-reach](skills/analyst/agent-reach/SKILL.md) — read-only research access across platforms.
9. [code_review_and_quality](skills/coder/code_review_and_quality/SKILL.md) — senior-level code review.
10. [test_driven_development](skills/coder/test_driven_development/SKILL.md) — failing test first, then code.
11. [spec-to-code-compliance](skills/coder/spec-to-code-compliance/SKILL.md) — check results against the written spec, item by item.
12. [security-and-hardening](skills/coder/security-and-hardening/SKILL.md) — secure by default: input, accounts, files, network.
13. [engagement-handoff](skills/core/engagement-handoff/SKILL.md) — clean handoff: done, not done, evidence, next step.

### TikTok

14. [tiktok-marketing](skills/tiktok/tiktok-marketing/SKILL.md) — TikTok trend and viral strategy.
15. [tiktok-growth](skills/tiktok/tiktok-growth/SKILL.md) — grow an account from its own numbers.
16. [tiktok-captions](skills/tiktok/tiktok-captions/SKILL.md) — scripts, SEO captions, safe-zone layouts, hooks.
17. [tiktok-script](skills/tiktok/tiktok-script/SKILL.md) — first-3-seconds hook and short-video structure.
18. [content-repurposer-sms](skills/tiktok/content-repurposer-sms/SKILL.md) — turn one video into several formats.
19. [social-content](skills/tiktok/social-content/SKILL.md) — organic social content strategy (upstream name: `social`).

## How to use

- Read the index for the theme you need.
- Copy the skill folder into your agent's skills directory, or send the
  `SKILL.md` to your agent and ask it to install and prove it is readable.
- A skill that is installed must actually be applied when its trigger
  happens — not decoration.

## Licensing

Each copied file carries its source URL and license in a header comment.
Most are MIT; `spec-to-code-compliance` is CC-BY-SA-4.0; `evoskill` is a
team adaptation of an Apache-2.0 method. Two upstreams state no clear
license (`verify-fix`, `tiktok-marketing`) — see their headers and the
indexes before redistributing further.
