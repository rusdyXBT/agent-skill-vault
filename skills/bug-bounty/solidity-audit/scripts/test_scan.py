#!/usr/bin/env python3
"""Tests for scan.py pattern detection."""

import os
import sys
import tempfile
import unittest
from pathlib import Path

# Add scripts dir to path
sys.path.insert(0, os.path.dirname(__file__))
from scan import scan_patterns, Finding, ScanResults


class TestScanPatterns(unittest.TestCase):
    """Test regex-based vulnerability pattern detection."""

    def _scan(self, code: str) -> list:
        """Write code to temp .sol file and scan it."""
        with tempfile.TemporaryDirectory() as td:
            sol = Path(td) / "Test.sol"
            sol.write_text(code)
            return scan_patterns(td)

    def _find(self, findings: list, eth_id: str) -> list:
        return [f for f in findings if f.id == eth_id]

    # ── ETH-001: Reentrancy ──────────────────────────────────────────
    def test_reentrancy_cei_violation(self):
        code = """
pragma solidity 0.8.20;
contract Vulnerable {
    mapping(address => uint) balances;
    function withdraw(uint amount) external {
        (bool success, ) = msg.sender.call{value: amount}("");
        require(success);
        balances[msg.sender] -= amount;
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-001")
        self.assertTrue(len(matches) > 0, "Should detect reentrancy CEI violation")
        self.assertEqual(matches[0].severity, "CRITICAL")

    def test_reentrancy_with_guard_not_flagged(self):
        code = """
pragma solidity 0.8.20;
contract Safe {
    mapping(address => uint) balances;
    function withdraw(uint amount) external nonReentrant {
        (bool success, ) = msg.sender.call{value: amount}("");
        require(success);
        balances[msg.sender] -= amount;
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-001")
        self.assertEqual(len(matches), 0, "Should not flag with nonReentrant guard")

    # ── ETH-007: tx.origin ───────────────────────────────────────────
    def test_tx_origin(self):
        code = """
pragma solidity 0.8.20;
contract Bad {
    function check() external {
        require(tx.origin == msg.sender);
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-007")
        self.assertTrue(len(matches) > 0, "Should detect tx.origin in require")
        self.assertEqual(matches[0].severity, "CRITICAL")

    # ── ETH-008: selfdestruct ────────────────────────────────────────
    def test_selfdestruct(self):
        code = """
pragma solidity 0.8.20;
contract Bad {
    function kill() external {
        selfdestruct(payable(msg.sender));
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-008")
        self.assertTrue(len(matches) > 0, "Should detect selfdestruct")

    # ── ETH-013: Unchecked Arithmetic ────────────────────────────────
    def test_unchecked_block(self):
        code = """
pragma solidity 0.8.20;
contract Math {
    function add(uint a, uint b) external pure returns (uint) {
        unchecked {
            return a + b;
        }
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-013")
        self.assertTrue(len(matches) > 0, "Should detect unchecked block")

    # ── ETH-019: delegatecall ────────────────────────────────────────
    def test_delegatecall(self):
        code = """
pragma solidity 0.8.20;
contract Proxy {
    function forward(address impl) external {
        impl.delegatecall(msg.data);
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-019")
        self.assertTrue(len(matches) > 0, "Should detect delegatecall")
        self.assertEqual(matches[0].severity, "CRITICAL")

    # ── ETH-057: Vault Share Inflation ───────────────────────────────
    def test_vault_inflation(self):
        code = """
pragma solidity 0.8.20;
contract Vault {
    uint totalShares;
    function deposit(uint amount) external {
        uint shares;
        if (totalSupply() == 0) {
            shares = amount;
        }
        _mint(msg.sender, shares);
    }
    function totalSupply() public view returns (uint) { return totalShares; }
    function _mint(address, uint) internal {}
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-057")
        self.assertTrue(len(matches) > 0, "Should detect vault inflation pattern")

    # ── ETH-071: Floating Pragma ─────────────────────────────────────
    def test_floating_pragma(self):
        code = """
pragma solidity ^0.8.0;
contract C {}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-071")
        self.assertTrue(len(matches) > 0, "Should detect floating pragma")
        self.assertEqual(matches[0].severity, "LOW")

    def test_locked_pragma_not_flagged(self):
        code = """
pragma solidity 0.8.20;
contract C {}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-071")
        self.assertEqual(len(matches), 0, "Should not flag locked pragma")

    # ── ETH-086: tx.origin == msg.sender (EIP-7702) ──────────────────
    def test_eip7702_tx_origin(self):
        code = """
pragma solidity 0.8.20;
contract Bad {
    function isEOA() external view returns (bool) {
        require(tx.origin == msg.sender, "not EOA");
        return true;
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-086")
        self.assertTrue(len(matches) > 0, "Should detect broken tx.origin == msg.sender")

    # ── ETH-089: extcodesize ─────────────────────────────────────────
    def test_extcodesize(self):
        code = """
pragma solidity 0.8.20;
contract Bad {
    function isContract(address a) external view returns (bool) {
        uint size;
        assembly { size := extcodesize(a) }
        return size > 0;
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-089")
        self.assertTrue(len(matches) > 0, "Should detect extcodesize usage")

    # ── ETH-066: Unbounded Loop ──────────────────────────────────────
    def test_unbounded_loop(self):
        code = """
pragma solidity 0.8.20;
contract Bad {
    uint[] arr;
    function process() external {
        for (uint i = 0; i < arr.length; i++) {
            arr[i] = 0;
        }
    }
}
"""
        findings = self._scan(code)
        matches = self._find(findings, "ETH-066")
        self.assertTrue(len(matches) > 0, "Should detect unbounded loop")

    # ── Test file skipping ───────────────────────────────────────────
    def test_skips_test_files(self):
        with tempfile.TemporaryDirectory() as td:
            test_dir = Path(td) / "test"
            test_dir.mkdir()
            sol = test_dir / "Bad.t.sol"
            sol.write_text("""
pragma solidity ^0.8.0;
contract Test {
    function test() external {
        require(tx.origin == msg.sender);
    }
}
""")
            findings = scan_patterns(td)
            self.assertEqual(len(findings), 0, "Should skip test files")


class TestScanResults(unittest.TestCase):
    """Test ScanResults scoring."""

    def test_score_calculation(self):
        results = ScanResults(project="test", timestamp="2024-01-01", tools_used=["patterns"])
        results.add_finding(Finding("ETH-001", "Reentrancy", "CRITICAL", 0.9, "a.sol", 1, "", "", "", "reentrancy"))
        results.add_finding(Finding("ETH-006", "Access", "HIGH", 0.8, "a.sol", 2, "", "", "", "access"))
        results.add_finding(Finding("ETH-014", "Div", "MEDIUM", 0.7, "a.sol", 3, "", "", "", "math"))
        results.add_finding(Finding("ETH-071", "Pragma", "LOW", 0.95, "a.sol", 4, "", "", "", "misc"))
        results.calculate_score()
        # 100 - 15 - 8 - 3 - 1 = 73
        self.assertEqual(results.security_score, 73)
        self.assertEqual(results.summary["critical"], 1)
        self.assertEqual(results.summary["high"], 1)
        self.assertEqual(results.summary["total"], 4)

    def test_empty_score(self):
        results = ScanResults(project="test", timestamp="2024-01-01", tools_used=["patterns"])
        results.calculate_score()
        self.assertEqual(results.security_score, 100)


if __name__ == "__main__":
    unittest.main()
