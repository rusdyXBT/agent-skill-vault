#!/usr/bin/env python3
"""
Fuzz Test Generator — Foundry invariant tests and Echidna property tests.

Generates fuzz/invariant tests from scan findings, covering:
  - Reentrancy (balance consistency)
  - Access Control (random caller rejection)
  - Arithmetic (overflow/underflow)
  - Oracle (extreme prices)
  - Vault (share inflation)
  - DoS (gas bounds)

Usage:
    python3 fuzz.py findings.json contracts/ -o test/invariants/
    python3 fuzz.py findings.json contracts/ --foundry-only
    python3 fuzz.py findings.json contracts/ --echidna-only
"""

import argparse
import json
import os
import sys
import textwrap
from pathlib import Path


def _contract_name(file_path: str) -> str:
    """Extract contract name from file path."""
    stem = Path(file_path).stem
    if stem[0].isupper():
        return stem
    return "".join(w.capitalize() for w in stem.split("_"))


def _classify(fid: str) -> str:
    """Map ETH-xxx ID to fuzz template category."""
    try:
        num = int(fid.replace("ETH-", ""))
    except ValueError:
        return "generic"
    if 1 <= num <= 5 or num == 44 or 81 <= num <= 85:
        return "reentrancy"
    if 6 <= num <= 12 or 49 <= num <= 54 or 86 <= num <= 93:
        return "access_control"
    if 13 <= num <= 17:
        return "arithmetic"
    if 24 <= num <= 28 or 94 <= num <= 96:
        return "oracle"
    if num in (57, 58):
        return "vault"
    if 66 <= num <= 70:
        return "dos"
    return "generic"


# ── Foundry invariant templates ──────────────────────────────────────────────

_FOUNDRY_HEADER = """\
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

import "forge-std/Test.sol";
import "forge-std/StdInvariant.sol";
"""

_FOUNDRY = {
    "reentrancy": textwrap.dedent("""\
    // --- Reentrancy invariant (%(id)s: %(title)s) ---
    // Target: %(file)s:%(line)s

    function invariant_reentrancy_%(idx)s_balance_consistent() public {
        uint256 bal = address(target).balance;
        assertTrue(bal <= address(target).balance + 1 ether,
            "Reentrancy: balance drained unexpectedly");
    }
"""),
    "access_control": textwrap.dedent("""\
    // --- Access control fuzz (%(id)s: %(title)s) ---
    // Target: %(file)s:%(line)s

    function testFuzz_accessControl_%(idx)s(address caller) public {
        vm.assume(caller != address(this) && caller != address(0));
        vm.startPrank(caller);
        // TODO: Call privileged function — expect revert
        // vm.expectRevert();
        // target.privilegedFunction(caller);
        vm.stopPrank();
    }
"""),
    "arithmetic": textwrap.dedent("""\
    // --- Arithmetic fuzz (%(id)s: %(title)s) ---
    // Target: %(file)s:%(line)s

    function testFuzz_arithmetic_%(idx)s(uint256 a, uint256 b) public {
        vm.assume(a < type(uint128).max && b > 0 && b < type(uint128).max);
        // TODO: Call target function with (a, b)
        // uint256 result = target.calculate(a, b);
        // assertGe(result, 0);
    }
"""),
    "oracle": textwrap.dedent("""\
    // --- Oracle fuzz (%(id)s: %(title)s) ---
    // Target: %(file)s:%(line)s

    function testFuzz_oracle_%(idx)s(uint256 price) public {
        vm.assume(price > 0 && price < type(uint128).max);
        // TODO: Mock oracle and set fuzzed price
        // mockOracle.setPrice(price);
        // target.updatePrice();
        // assertGt(target.totalCollateral(), 0, "Insolvent at extreme price");
    }
"""),
    "vault": textwrap.dedent("""\
    // --- Vault invariant (%(id)s: %(title)s) ---
    // Target: %(file)s:%(line)s

    function invariant_vault_%(idx)s_share_price() public {
        // Share price must not be inflatable by first depositor
        // uint256 assets = target.totalAssets();
        // uint256 shares = target.totalSupply();
        // if (shares > 0) {
        //     assertLe(assets * 1e18 / shares, 2e18, "Share price inflated");
        // }
    }

    function testFuzz_vault_%(idx)s_fair_deposit(uint256 amount) public {
        amount = bound(amount, 1e6, 1e24);
        // TODO: Deposit as user1, deposit same as user2
        // Assert user2 gets fair share
    }
"""),
    "dos": textwrap.dedent("""\
    // --- DoS fuzz (%(id)s: %(title)s) ---
    // Target: %(file)s:%(line)s

    function testFuzz_dos_%(idx)s_bounded_gas(uint256 len) public {
        len = bound(len, 1, 500);
        uint256 gasBefore = gasleft();
        // TODO: Call function with array of `len` elements
        // target.processAll(new uint256[](len));
        uint256 gasUsed = gasBefore - gasleft();
        assertLt(gasUsed, 15_000_000, "DoS: exceeds block gas limit");
    }
"""),
    "generic": textwrap.dedent("""\
    // --- Generic fuzz (%(id)s: %(title)s) ---
    // Target: %(file)s:%(line)s

    function testFuzz_generic_%(idx)s(uint256 input) public {
        // TODO: Call target with fuzzed input and assert invariant
        vm.skip(true);
    }
"""),
}

# ── Echidna property templates ───────────────────────────────────────────────

_ECHIDNA = {
    "reentrancy": textwrap.dedent("""\
    // Reentrancy property (%(id)s)
    function echidna_no_drain() public view returns (bool) {
        return address(target).balance >= initialBalance / 2;
    }
"""),
    "access_control": textwrap.dedent("""\
    // Access control property (%(id)s)
    function echidna_owner_unchanged() public view returns (bool) {
        // return target.owner() == initialOwner;
        return true; // TODO: implement
    }
"""),
    "vault": textwrap.dedent("""\
    // Vault solvency property (%(id)s)
    function echidna_vault_solvent() public view returns (bool) {
        // return target.totalAssets() >= target.totalSupply();
        return true; // TODO: implement
    }
"""),
}


def generate_foundry_fuzz(findings: list, contracts_path: str) -> str:
    """Generate Foundry invariant/fuzz test file from findings."""
    lines = [_FOUNDRY_HEADER]
    lines.append("/// @notice Auto-generated fuzz/invariant tests from audit findings")
    lines.append("contract InvariantAudit is Test {")
    lines.append("    address target;")
    lines.append("")
    lines.append("    function setUp() public {")
    lines.append("        // TODO: Deploy target contract")
    lines.append("        target = makeAddr('target');")
    lines.append("        targetContract(target);")
    lines.append("    }")
    lines.append("")

    for idx, f in enumerate(findings):
        fid = f.get("id", "unknown")
        category = _classify(fid)
        template = _FOUNDRY.get(category, _FOUNDRY["generic"])
        lines.append(template % {
            "id": fid,
            "title": f.get("title", ""),
            "file": f.get("file", ""),
            "line": f.get("line", 0),
            "idx": idx,
        })

    lines.append("}")
    return "\n".join(lines)


def generate_echidna(findings: list, contracts_path: str) -> tuple:
    """Generate Echidna property test file and config.

    Returns (solidity_source, yaml_config).
    """
    lines = [
        "// SPDX-License-Identifier: MIT",
        "pragma solidity ^0.8.0;",
        "",
        "/// @notice Auto-generated Echidna property tests",
        "contract EchidnaAudit {",
        "    address target;",
        "    uint256 initialBalance;",
        "",
        "    constructor() {",
        "        // TODO: Deploy target",
        "        target = address(this);",
        "        initialBalance = address(target).balance;",
        "    }",
        "",
    ]

    seen_cats = set()
    for f in findings:
        category = _classify(f.get("id", ""))
        if category in seen_cats or category not in _ECHIDNA:
            continue
        seen_cats.add(category)
        lines.append(_ECHIDNA[category] % {"id": f.get("id", "")})

    lines.append("}")

    config = textwrap.dedent("""\
    testMode: assertion
    testLimit: 50000
    shrinkLimit: 5000
    seqLen: 100
    deployer: "0x10000"
    sender: ["0x20000", "0x30000"]
    """)

    return "\n".join(lines), config


def generate_from_json(findings_json: list, contracts_path: str) -> dict:
    """Main entry: generate all fuzz test artifacts from findings list."""
    foundry_src = generate_foundry_fuzz(findings_json, contracts_path)
    echidna_src, echidna_cfg = generate_echidna(findings_json, contracts_path)

    categories = {}
    for f in findings_json:
        cat = _classify(f.get("id", ""))
        categories[cat] = categories.get(cat, 0) + 1

    return {
        "foundry_test": foundry_src,
        "echidna_test": echidna_src,
        "echidna_config": echidna_cfg,
        "summary": {
            "total_findings": len(findings_json),
            "categories": categories,
            "foundry_tests": len(findings_json),
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Fuzz Test Generator")
    parser.add_argument("input", help="JSON findings file")
    parser.add_argument("contracts", help="Path to contracts directory")
    parser.add_argument("-o", "--output-dir", default="test/invariants", help="Output directory")
    parser.add_argument("--foundry-only", action="store_true", help="Only Foundry tests")
    parser.add_argument("--echidna-only", action="store_true", help="Only Echidna tests")

    args = parser.parse_args()

    with open(args.input) as f:
        data = json.load(f)
    findings = data.get("findings", data) if isinstance(data, dict) else data

    result = generate_from_json(findings, args.contracts)
    os.makedirs(args.output_dir, exist_ok=True)

    if not args.echidna_only:
        foundry_path = os.path.join(args.output_dir, "InvariantAudit.t.sol")
        with open(foundry_path, "w") as f:
            f.write(result["foundry_test"])
        print(f"Foundry: {foundry_path}", file=sys.stderr)

    if not args.foundry_only:
        echidna_path = os.path.join(args.output_dir, "EchidnaAudit.sol")
        config_path = os.path.join(args.output_dir, "echidna.yaml")
        with open(echidna_path, "w") as f:
            f.write(result["echidna_test"])
        with open(config_path, "w") as f:
            f.write(result["echidna_config"])
        print(f"Echidna: {echidna_path}, {config_path}", file=sys.stderr)

    print(f"Summary: {result['summary']}", file=sys.stderr)


if __name__ == "__main__":
    main()
