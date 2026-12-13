<!-- Adapted into Agent Skill Vault. Source method: https://github.com/sentient-agi/EvoSkill | License: Apache-2.0. This is a team adaptation of the method, not the upstream framework. -->

---
name: evoskill
description: Turn repeated agent failure trajectories into new or improved skills via mutation plus held-out evaluation. Use after repeated task failure or mismatched results, before concluding something cannot be done.
---
# EvoSkill (team adaptation)
## Loop
1. Collect real failure trajectories (task, steps, failure point, evidence); strip secrets and personal data.
2. Diagnose the failure class, not the symptom: missing knowledge, wrong order, wrong tool, weak verification.
3. Propose several skill/prompt mutations at once (not one guessed revision); each mutation is one clear hypothesis.
4. Evaluate on held-out cases not used to design the mutations; compare against the old version, not against zero.
5. Keep only mutations that win on held-out cases; discard losers and record why.
## Gates
- Permanent skill changes still need owner approval.
- Do not generalize from one failure; require a repeated pattern or strong evidence.
- A mutated skill must not weaken applicable scope, safety, or submission rules.
