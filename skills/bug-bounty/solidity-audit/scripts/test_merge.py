#!/usr/bin/env python3
"""Tests for merge.py finding merger and false positive filters."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from merge import merge_findings, filter_low_confidence, apply_context_filters


class TestMergeFindings(unittest.TestCase):
    """Test finding deduplication and confidence boosting."""

    def _finding(self, fid="ETH-001", file="a.sol", line=10, conf=0.7, tool="scanner", desc="test"):
        return {"id": fid, "file": file, "line": line, "confidence": conf,
                "tool": tool, "description": desc, "category": "reentrancy",
                "severity": "CRITICAL", "title": "Test"}

    def test_no_merge_different_files(self):
        f1 = self._finding(file="a.sol")
        f2 = self._finding(file="b.sol")
        merged = merge_findings([[f1], [f2]])
        self.assertEqual(len(merged), 2)

    def test_merge_same_finding_two_tools(self):
        f1 = self._finding(tool="slither", conf=0.7)
        f2 = self._finding(tool="scanner", conf=0.7)
        merged = merge_findings([[f1], [f2]])
        self.assertEqual(len(merged), 1)
        self.assertAlmostEqual(merged[0]["confidence"], 0.80)  # +0.10

    def test_merge_three_tools_caps_at_95(self):
        f1 = self._finding(tool="slither", conf=0.85)
        f2 = self._finding(tool="aderyn", conf=0.75)
        f3 = self._finding(tool="scanner", conf=0.80)
        merged = merge_findings([[f1], [f2], [f3]])
        self.assertEqual(len(merged), 1)
        self.assertLessEqual(merged[0]["confidence"], 0.95)

    def test_keeps_longest_description(self):
        f1 = self._finding(tool="slither", desc="short")
        f2 = self._finding(tool="scanner", desc="this is a much longer description")
        merged = merge_findings([[f1], [f2]])
        self.assertIn("much longer", merged[0]["description"])

    def test_nearby_lines_merge(self):
        f1 = self._finding(line=10, tool="slither")
        f2 = self._finding(line=11, tool="scanner")
        merged = merge_findings([[f1], [f2]])
        self.assertEqual(len(merged), 1, "Lines within +-3 should merge")

    def test_distant_lines_dont_merge(self):
        f1 = self._finding(line=10, tool="slither")
        f2 = self._finding(line=50, tool="scanner")
        merged = merge_findings([[f1], [f2]])
        self.assertEqual(len(merged), 2, "Distant lines should not merge")


class TestFilterLowConfidence(unittest.TestCase):

    def test_filters_below_threshold(self):
        findings = [
            {"confidence": 0.9, "id": "ETH-001"},
            {"confidence": 0.5, "id": "ETH-002"},
            {"confidence": 0.7, "id": "ETH-003"},
        ]
        result = filter_low_confidence(findings, 0.7)
        self.assertEqual(len(result), 2)
        ids = [f["id"] for f in result]
        self.assertIn("ETH-001", ids)
        self.assertIn("ETH-003", ids)
        self.assertNotIn("ETH-002", ids)


class TestContextFilters(unittest.TestCase):
    """Test false positive removal based on code context."""

    def test_reentrancy_removed_with_nonReentrant(self):
        findings = [{"id": "ETH-001", "line": 5, "category": "reentrancy",
                      "severity": "CRITICAL", "title": "Reentrancy"}]
        code = """
pragma solidity 0.8.20;
contract C {
    function withdraw() external nonReentrant {
        msg.sender.call{value: 1}("");
        balances[msg.sender] -= 1;
    }
}
"""
        result = apply_context_filters(findings, code)
        self.assertEqual(len(result), 0, "Should remove reentrancy with nonReentrant")

    def test_reentrancy_kept_without_guard(self):
        findings = [{"id": "ETH-001", "line": 5, "category": "reentrancy",
                      "severity": "CRITICAL", "title": "Reentrancy"}]
        code = """
pragma solidity 0.8.20;
contract C {
    function withdraw() external {
        msg.sender.call{value: 1}("");
        balances[msg.sender] -= 1;
    }
}
"""
        result = apply_context_filters(findings, code)
        self.assertEqual(len(result), 1, "Should keep reentrancy without guard")

    def test_access_control_removed_with_onlyOwner(self):
        findings = [{"id": "ETH-006", "line": 4, "category": "access-control",
                      "severity": "CRITICAL", "title": "Missing AC"}]
        code = """
pragma solidity 0.8.20;
contract C {
    function setFee(uint f) external onlyOwner {
        fee = f;
    }
}
"""
        result = apply_context_filters(findings, code)
        self.assertEqual(len(result), 0, "Should remove AC finding with onlyOwner")

    def test_overflow_removed_in_solidity_08(self):
        findings = [{"id": "ETH-013", "line": 5, "category": "arithmetic",
                      "severity": "HIGH", "title": "Arithmetic Without Overflow Protection"}]
        code = """
pragma solidity 0.8.20;
contract C {
    function add(uint a, uint b) external pure returns (uint) {
        return a + b;
    }
}
"""
        result = apply_context_filters(findings, code)
        self.assertEqual(len(result), 0, "Should remove overflow in >= 0.8 without unchecked")


if __name__ == "__main__":
    unittest.main()
