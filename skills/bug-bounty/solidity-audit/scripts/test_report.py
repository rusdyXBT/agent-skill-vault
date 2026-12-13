#!/usr/bin/env python3
"""Tests for report.py audit report generation."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from report import generate_report, _risk_level, _recommendation


class TestRiskLevel(unittest.TestCase):

    def test_minimal(self):
        self.assertEqual(_risk_level(95), "Minimal Risk")

    def test_low(self):
        self.assertEqual(_risk_level(75), "Low Risk")

    def test_medium(self):
        self.assertEqual(_risk_level(55), "Medium Risk")

    def test_high(self):
        self.assertEqual(_risk_level(30), "High Risk")

    def test_critical(self):
        self.assertEqual(_risk_level(10), "Critical Risk")


class TestGenerateReport(unittest.TestCase):

    def _data(self, findings=None, score=100):
        return {
            "project": "TestProject",
            "timestamp": "2024-01-15T12:00:00",
            "tools_used": ["slither", "patterns"],
            "security_score": score,
            "summary": {},
            "findings": findings or [],
        }

    def test_empty_findings(self):
        report = generate_report(self._data(), project="MyProject")
        self.assertIn("MyProject", report)
        self.assertIn("100/100", report)
        self.assertIn("Minimal Risk", report)
        self.assertIn("No findings detected", report)

    def test_findings_appear_in_report(self):
        findings = [
            {"id": "ETH-001", "title": "Reentrancy", "severity": "CRITICAL",
             "confidence": 0.9, "file": "Vault.sol", "line": 42,
             "code_snippet": "msg.sender.call{value: amount}",
             "description": "CEI violation", "recommendation": "Use nonReentrant",
             "tool": "scanner"},
        ]
        report = generate_report(self._data(findings, score=85), project="DeFi")
        self.assertIn("ETH-001", report)
        self.assertIn("Reentrancy", report)
        self.assertIn("CRITICAL", report)
        self.assertIn("Vault.sol:42", report)
        self.assertIn("CEI violation", report)
        self.assertIn("nonReentrant", report)

    def test_severity_ordering(self):
        findings = [
            {"id": "ETH-071", "title": "Pragma", "severity": "LOW",
             "confidence": 0.95, "file": "a.sol", "line": 1,
             "description": "", "recommendation": "", "tool": "scanner"},
            {"id": "ETH-001", "title": "Reentrancy", "severity": "CRITICAL",
             "confidence": 0.9, "file": "a.sol", "line": 2,
             "description": "", "recommendation": "", "tool": "scanner"},
        ]
        report = generate_report(self._data(findings, score=84))
        # CRITICAL should appear before LOW in the overview table
        crit_pos = report.find("CRITICAL")
        low_pos = report.find("LOW")
        self.assertLess(crit_pos, low_pos, "CRITICAL should appear before LOW")

    def test_recommendations_sections(self):
        findings = [
            {"id": "ETH-001", "title": "R", "severity": "CRITICAL",
             "confidence": 0.9, "file": "a.sol", "line": 1,
             "description": "", "recommendation": "Fix reentrancy", "tool": "s"},
            {"id": "ETH-014", "title": "D", "severity": "MEDIUM",
             "confidence": 0.7, "file": "a.sol", "line": 2,
             "description": "", "recommendation": "Fix div", "tool": "s"},
        ]
        report = generate_report(self._data(findings, score=82))
        self.assertIn("Immediate", report)
        self.assertIn("Short-term", report)
        self.assertIn("Fix reentrancy", report)
        self.assertIn("Fix div", report)

    def test_score_in_appendix(self):
        report = generate_report(self._data())
        self.assertIn("Score = 100", report)
        self.assertIn("Disclaimer", report)

    def test_tools_in_header(self):
        report = generate_report(self._data())
        self.assertIn("slither", report)
        self.assertIn("patterns", report)


if __name__ == "__main__":
    unittest.main()
