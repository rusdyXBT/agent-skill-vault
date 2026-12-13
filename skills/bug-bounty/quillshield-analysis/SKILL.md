<!-- Copied into Agent Skill Vault. Source: bundle Dossier (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: quillshield-analysis
description: 10 deep-dive smart-contract analysis methodologies (consistency-based guard analysis, behavioral state analysis, invariant inference, oracle/flash-loan attack-chain modeling, reentrancy variants, signature replay taxonomy, proxy/upgrade safety, DoS/griefing, external-call safety, input/arithmetic safety). Use when a checklist hit needs systematic verification, or when tools report nothing but logic bugs are suspected. Complements evm-audit-checklists (which says WHAT to look for — these say HOW to detect it).
metadata:
  source: "https://github.com/quillai-network/quillshield_skills (MIT)"
  source_copy: "/tmp/skillpeek/quillshield_skills (shallow clone, ephemeral)"
  version: "1.0.0"
  adapted: "2026-11-12 — 10 of 11 plugins installed; 'defender' (blue-team release-gate) deliberately excluded as not bug-hunting. House rules override where they differ."
---

# QuillShield Analysis Skills (adapted)

Deep-dive analysis methodologies from QuillAI Network's QuillShield skills
(MIT, markdown-only — no scripts). Unlike checklists, these teach detection
procedures: build the state-interaction matrix, trace call graphs, model the
attack chain, then verify.

## This workspace's hard rules (override the source wherever they differ)

1. **NEVER file issues, submit, or contact any team.** Dossiers are an archive;
   the user submits reports himself.
2. **Local/fork PoC only.** Never a live-network transaction.
3. **Novelty sweep FIRST.** Already-reported root cause = duplicate, never counted.
4. **Payout check mandatory** in every dossier header.
5. **A detection-method hit is a LEAD, never a counted bug.** 7-Question Gate +
   local Foundry PoC required (see agentic-bug-hunter).
6. **1 project = 1 dossier file**, English.

## Skills (each dir holds SKILL.md + references/)

| Skill dir | Use when... |
|---|---|
| `behavioral-state-analysis/` | Full audit scoping: contract-type scoping, threat engines, tiered depth. Load first for a systematic pass. |
| `semantic-guard-analysis/` | Suspected forgotten checks: functions bypassing guards others apply (Consistency Principle — the contract is its own specification). Best when tools find nothing. |
| `state-invariant-detection/` | Accounting bugs: infer invariants (supply = sum of balances, conservation laws), find functions violating them. |
| `oracle-flashloan-analysis/` | Any price-data dependency: oracle trust-model classification, stale prices, flash-loan atomicity chains. |
| `reentrancy-pattern-analysis/` | Any external call: all reentrancy variants incl. read-only + cross-contract, CEI tracing, callback vectors. |
| `signature-replay-analysis/` | Any ecrecover/ECDSA/EIP-712/permit: 5 replay types, domain separators, nonce management, malleability. |
| `proxy-upgrade-safety/` | Any upgradeable contract: storage collisions, uninitialized implementations, selector clashes, upgrade paths. |
| `external-call-safety/` | Any external/token integration: unchecked returns, weird tokens (FoT/rebasing/USDT), approve races, return bombs. |
| `input-arithmetic-safety/` | Any math/user input: zero checks, division order, rounding direction, ERC4626 inflation, unsafe casts, dust. |
| `dos-griefing-analysis/` | Loops/batches/distributions: unbounded loops, gas-limit DoS, 63/64 griefing, storage bloat, push-vs-pull. |

## How to use with the other suites

- `evm-audit-checklists` = WHAT to check per domain. QuillShield = HOW to
  systematically verify a class of bug. Walk the domain checklist first; when
  an item looks plausible but needs proof, load the matching QuillShield skill
  and run its detection procedure.
- `agentic-bug-hunter` remains the methodology spine (10 bug classes, Gate,
  PoC template, variant hunting). QuillShield procedures feed candidates into
  the Gate; they never bypass it.
- Excluded: `defender` (blue-team release-gate for deployments/upgrades —
  explicitly not exploit discovery, not bug-hunting).
