<!-- Copied into Agent Skill Vault. Source: bundle Dossier (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: evm-audit-checklists
description: 20 domain-specific EVM smart-contract audit checklists (500+ sourced non-obvious items: lending, AMM, bridges, oracles, proxies, ERC4626, governance, assembly, signatures, staking, flash loans, NFTs, DoS, access control, precision math, chain quirks, ERC4337, ERC20, general). Load the master index first, then the checklists matching the target's protocol type. Use on every EVM contract hunt alongside agentic-bug-hunter.
metadata:
  source: "https://github.com/austintgriffith/evm-audit-skills (MIT)"
  source_copy: "~/workspace/bug-bounty/evm-audit-skills/"
  version: "1.0.0"
  adapted: "2026-11-12 — house rules override the source methodology where they differ (see below)"
---

# EVM Audit Checklists (adapted)

20 OpenClaw-style agent skills by Austin Griffith / clawdbotatg (MIT), each a dense,
sourced checklist of non-obvious vulnerabilities for one domain. ~1,900 lines,
500+ items. Sources: Dacian, beirao.xyz, SigmaPrime, Decurity, RareSkills,
weird-erc20, Spearbit, Hacken, LayerZero, Cyfrin, OpenZeppelin, SWC registry.

## This workspace's hard rules (override the source repo wherever they differ)

1. **NEVER file issues, NEVER submit, NEVER contact the team.** The source master
   skill's Phase 5 (`gh issue create` for Medium+) is FORBIDDEN here. Dossiers
   are an archive; the user submits reports himself.
2. **Local/fork PoC only.** Never send a transaction to a live network, never
   call a live contract with state-changing input.
3. **Novelty sweep FIRST.** Before deep validation, sweep the project's FULL
   public tracker / disclosures / known-issues / prior audits. Already-reported
   root cause = duplicate, not counted, no matter how valid the PoC is.
4. **Payout check mandatory.** Every dossier opens with the program's payout
   terms (KYC/identity, payment method/currency, eligibility, deadlines).
5. **A checklist hit is a LEAD, never a counted bug.** Every candidate must pass
   the 7-Question Gate (see agentic-bug-hunter) and a local Foundry PoC.
6. **1 project = 1 dossier file** in `~/workspace/your_files/bug-bounty/`,
   written in ENGLISH; the per-project list carries name + valid count only.

## How to use

1. **Load the master index FIRST:** `evm-audit-master/SKILL.md` (routing table
   + methodology + finding format). Then read the contract(s) under audit.
2. **Always load** `evm-audit-general` + `evm-audit-precision-math`.
3. **Add domain skills from the routing table** (master index). Typical DeFi
   target = 6–8 skills. Each skill's content is its `references/checklist.md`.
4. Walk each loaded checklist systematically against the code. For every hit:
   record file:line, the checklist item, and why it applies — then Gate + PoC.
5. Cross-cutting synthesis: check interactions between categories (e.g. oracle
   manipulation + liquidation), state-machine consistency, economic vectors
   combining multiple findings.

## Skill index (all under this directory)

| Skill dir | Domain |
|---|---|
| `evm-audit-master/` | Routing table + methodology. Load first. |
| `evm-audit-general/` | Cross-cutting EVM footguns (46+ items) |
| `evm-audit-precision-math/` | Rounding, division order, decimals (23+) |
| `evm-audit-erc20/` | Weird tokens: FoT, rebasing, hooks, pauses (27+) |
| `evm-audit-defi-amm/` | AMM/DEX, CLM, Uniswap V3/V4 hooks (30+) |
| `evm-audit-defi-lending/` | Liquidation, bad debt, CDP, AAVE/Compound forks (33+) |
| `evm-audit-defi-staking/` | Liquid staking, restaking, EigenLayer (30+) |
| `evm-audit-erc4626/` | Vault share math, inflation attack, 85+ patterns (42+) |
| `evm-audit-erc4337/` | Account abstraction, paymasters, session keys (18+) |
| `evm-audit-bridges/` | LayerZero V2, CCIP, Wormhole, Across (32+) |
| `evm-audit-proxies/` | UUPS/Transparent/Beacon/Diamond, storage collision (18+) |
| `evm-audit-signatures/` | Replay, malleability, EIP-712, permits (19+) |
| `evm-audit-governance/` | DAO attacks, voting, timelocks, multisig (23+) |
| `evm-audit-oracles/` | Chainlink staleness, TWAP, L2 sequencer (29+) |
| `evm-audit-assembly/` | Inline assembly memory bugs, uint128 overflow (27+) |
| `evm-audit-chain-specific/` | L2/alt-chain quirks: Arbitrum, OP, zkSync, Blast, BSC (29+) |
| `evm-audit-flashloans/` | Flash-loan attack patterns, composability (15+) |
| `evm-audit-erc721/` | NFT callbacks, enumeration DoS, royalties (20+) |
| `evm-audit-dos/` | Unbounded loops, gas griefing, return bombs (18+) |
| `evm-audit-access-control/` | Modifiers, 2-step ownership, roles, pause (15+) |

## Related references (not installed as skills)

- `../solidity-security-audit/` — mariano-aguero's skill (MIT, installed
  2026-11-12). ~70% overlap with this suite; consult it ONLY for domains this
  suite lacks: Uniswap V4 hooks deep-dives, RWA, prediction markets,
  options/perpetuals, Safe modules, ERC-7702/transient storage, severity
  decision trees, diff/re-audit workflow, exploit case studies. Its
  `references/` dir holds the content; do not treat it as a second checklist
  suite to walk in full. Source clone at
  `~/workspace/bug-bounty/solidity-security-audit-skill/`.
- `../agentic-bug-hunter/` — the hunting methodology (10 bug classes, grep
  arsenal, 7-Question Gate, PoC template, variant hunting). Checklists here
  complement it; they do not replace the Gate.
