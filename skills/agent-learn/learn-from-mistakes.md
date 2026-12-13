# Learn From Mistakes

Two learning-from-failure skills for Muse agents, plus a general
smart-work / discipline set. Every skill below is copied in full into
[`skills/`](skills/) in this repo — not just linked.

Combined loop: BUILD → TEST → LEARN → EVALUATE → IMPROVE.

## 1. EvoSkill — [skills/evoskill/SKILL.md](skills/evoskill/SKILL.md)

Source method: https://github.com/sentient-agi/EvoSkill (Apache-2.0).
The upstream framework is not installed or run (it needs a model
provider/API key + benchmark); the method is what we use, as a team
adaptation copied into this repo.

Trigger: repeated task failure, mismatched results, or about to conclude
something cannot be done.

1. Collect real failure trajectories; strip secrets/personal data.
2. Diagnose the failure class.
3. Propose several skill mutations at once, one hypothesis each.
4. Evaluate on held-out cases against the old version.
5. Keep only the winners; discard losers and record why.

## 2. Muse Active Learning — [skills/muse-active-learning/SKILL.md](skills/muse-active-learning/SKILL.md)

Source: https://github.com/shuo4476-ship-it/muse-active-learning (MIT).
Upstream content is in Chinese; the agent translates while applying it.

Trigger: task stuck, result does not match, about to lower the bar, say
"cannot", ask the owner to pay, or ask for more info.

1. Judge the problem. Non-technical: answer directly. Login/authorization/
   payment is the owner's job — explain what is needed.
2. Check memory first, then search outward. Reuse owner-confirmed methods
   that still apply. Otherwise search the most relevant sources (official
   docs, GitHub, issues), stripping secrets from queries; check source,
   fit, license, permissions, cost.
3. Use a new method only after owner approval, with reasons and limits.
   If it fails or is rejected, offer a viable alternative. Record the
   method only once the owner is satisfied.
4. Record proven methods in the method bank; count uses and improvements.
5. Promote to a standalone skill only after ≥5 uses, ≥2 improvements,
   and owner approval.

## Combined

- Stuck on a task: Muse Active Learning first (memory → find method →
  owner approval → try → record).
- Repeated failure: EvoSkill (failure trajectories → skill mutations →
  held-out evaluation → keep winners).
- Proven method, 5 uses + 2 improvements + owner approval: promote to a
  standalone skill.

## 3. Smart-work / discipline skills

Selected 13 Dec 2026: skills that make the agent smarter and work
properly — not bug/audit skills. Duplicates removed. All 11 copied in
full into this repo:

1. [verification-before-completion](skills/verification-before-completion/SKILL.md) — evidence before claims. Before saying done: define the check that proves the claim, run it in full, read the output, then claim. (MIT, obra/superpowers)
2. [verify-fix](skills/verify-fix/SKILL.md) — prove the fix. Re-run the steps that failed, show they pass now, check nothing else broke. (license not stated at source, openai/plugins)
3. [debugging_and_error_recovery](skills/debugging_and_error_recovery/SKILL.md) — root cause first. Read the full error, isolate causes one by one, prove the root, then fix. (MIT, addyosmani/agent-skills)
4. [memory-curator](skills/memory-curator/SKILL.md) — conflict-free memory. One rule, one place; newest wins conflicts; obsolete rules removed/marked; facts never lost. Upstream in Chinese. (MIT, Rick-newbit/memory-curator)
5. [find-skills](skills/find-skills/SKILL.md) — find the right knowledge. Search GitHub first, then skills.sh; read and vet the candidate `SKILL.md` before installing. (MIT, vercel-labs/skills)
6. [agent-reach](skills/agent-reach/SKILL.md) — wide research reach (YouTube/GitHub/Reddit etc.); results still verified against primary sources. (MIT, Panniantong/Agent-Reach)
7. [code_review_and_quality](skills/code_review_and_quality/SKILL.md) — review like a senior: correctness, readability, security, performance. (MIT, addyosmani/agent-skills)
8. [test_driven_development](skills/test_driven_development/SKILL.md) — test first: failing test, make it pass, clean up. (MIT, addyosmani/agent-skills)
9. [spec-to-code-compliance](skills/spec-to-code-compliance/SKILL.md) — match the spec item by item; anything unmatched is called not done. (CC-BY-SA-4.0, trailofbits/skills)
10. [security-and-hardening](skills/security-and-hardening/SKILL.md) — secure by default: validate input, least privilege, secrets never in chat/logs/plain files. (MIT, addyosmani/agent-skills)
11. [engagement-handoff](skills/engagement-handoff/SKILL.md) — clean handoff: what is done, what is not, evidence, exact next step. (MIT, Rifteo/skills)

## How to install

Copy the skill folder from `skills/` into your agent's skills directory,
or send the `SKILL.md` to your agent with: "Install this skill, read the
SKILL.md first, then prove it is readable." If your agent flags an
execution-risk warning for external code: stop, read its report, continue
only if you approve.

## MUST BE APPLIED AND USED

These skills are not decoration.

- When a trigger above happens, the matching skill MUST be used.
- Stuck/failing: Muse Active Learning first; repeated failure: EvoSkill.
- Before claiming done: verification-before-completion + verify-fix, always.
- Trigger never happens → skill unused is fine. Trigger happens and the
  skill is skipped → that breaks this rule.
- Permanent changes from learning (new/mutated skills) still need owner
  approval, per the EvoSkill and Muse Active Learning gates.
