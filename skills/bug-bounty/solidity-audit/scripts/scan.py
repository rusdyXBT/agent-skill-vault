#!/usr/bin/env python3
"""
Solidity Audit Scanner — Pattern detection + Slither/Aderyn orchestration.

Scans Solidity contracts for 50+ vulnerability patterns via regex,
runs Slither and Aderyn via subprocess, and outputs unified JSON findings.

Usage:
    python3 scan.py ./contracts
    python3 scan.py ./contracts --output json -f results.json
    python3 scan.py ./contracts --tools slither,aderyn,patterns
"""

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field, asdict
from datetime import datetime
from pathlib import Path
from typing import Optional


@dataclass
class Finding:
    id: str
    title: str
    severity: str  # CRITICAL, HIGH, MEDIUM, LOW, INFORMATIONAL
    confidence: float
    file: str
    line: int
    code_snippet: str
    description: str
    recommendation: str
    category: str
    swc: Optional[str] = None
    tool: str = "manual"

    def to_dict(self):
        return asdict(self)


@dataclass
class ScanResults:
    project: str
    timestamp: str
    tools_used: list
    findings: list = field(default_factory=list)
    summary: dict = field(default_factory=dict)
    security_score: int = 100

    def add_finding(self, finding: Finding):
        self.findings.append(finding)

    def calculate_score(self):
        critical = sum(1 for f in self.findings if f.severity == "CRITICAL")
        high = sum(1 for f in self.findings if f.severity == "HIGH")
        medium = sum(1 for f in self.findings if f.severity == "MEDIUM")
        low = sum(1 for f in self.findings if f.severity == "LOW")
        info = sum(1 for f in self.findings if f.severity == "INFORMATIONAL")

        self.security_score = max(
            0, 100 - (critical * 15) - (high * 8) - (medium * 3) - (low * 1)
        )
        self.summary = {
            "critical": critical,
            "high": high,
            "medium": medium,
            "low": low,
            "informational": info,
            "total": len(self.findings),
            "security_score": self.security_score,
        }

    def to_dict(self):
        return {
            "project": self.project,
            "timestamp": self.timestamp,
            "tools_used": self.tools_used,
            "summary": self.summary,
            "security_score": self.security_score,
            "findings": [f.to_dict() for f in self.findings],
        }


# ── Slither detector → ETH-xxx mapping ──────────────────────────────────────
SLITHER_TO_ETH = {
    "reentrancy-eth": "ETH-001",
    "reentrancy-no-eth": "ETH-001",
    "reentrancy-benign": "ETH-001",
    "reentrancy-events": "ETH-001",
    "reentrancy-unlimited-gas": "ETH-001",
    "tx-origin": "ETH-007",
    "suicidal": "ETH-008",
    "unprotected-upgrade": "ETH-052",
    "divide-before-multiply": "ETH-014",
    "unchecked-lowlevel": "ETH-018",
    "unchecked-send": "ETH-018",
    "low-level-calls": "ETH-020",
    "controlled-delegatecall": "ETH-019",
    "delegatecall-loop": "ETH-019",
    "arbitrary-send-eth": "ETH-006",
    "arbitrary-send-erc20": "ETH-006",
    "incorrect-equality": "ETH-034",
    "weak-prng": "ETH-037",
    "timestamp": "ETH-036",
    "boolean-cst": "ETH-075",
    "unchecked-transfer": "ETH-022",
    "erc20-interface": "ETH-041",
    "locked-ether": "ETH-032",
    "uninitialized-state": "ETH-029",
    "uninitialized-storage": "ETH-029",
    "uninitialized-local": "ETH-029",
    "variable-scope": "ETH-031",
    "shadowing-state": "ETH-031",
    "shadowing-local": "ETH-031",
    "storage-array": "ETH-033",
    "calls-loop": "ETH-066",
    "costly-loop": "ETH-066",
    "pragma": "ETH-071",
    "solc-version": "ETH-072",
    "encode-packed-collision": "ETH-073",
    "rtlo": "ETH-074",
    "dead-code": "ETH-075",
    "missing-zero-check": "ETH-045",
    "missing-inheritance": "ETH-077",
    "write-after-write": "ETH-075",
    "unused-return": "ETH-018",
    "constable-states": "ETH-076",
    "immutable-states": "ETH-076",
    "events-maths": "ETH-076",
    "events-access": "ETH-076",
}

SEVERITY_MAP = {"High": "HIGH", "Medium": "MEDIUM", "Low": "LOW", "Informational": "INFORMATIONAL"}
CONFIDENCE_MAP = {"High": 0.85, "Medium": 0.70, "Low": 0.55}


def run_slither(target_path: str) -> list:
    """Run Slither and parse JSON output into Finding objects."""
    findings = []
    try:
        result = subprocess.run(
            ["slither", target_path, "--json", "-"],
            capture_output=True, text=True, timeout=300,
        )
        if result.stdout:
            data = json.loads(result.stdout)
            for det in data.get("results", {}).get("detectors", []):
                elements = det.get("elements", [])
                file_path, line_num, snippet = "", 0, ""
                if elements:
                    src = elements[0].get("source_mapping", {})
                    file_path = src.get("filename_relative", "unknown")
                    line_num = src.get("lines", [0])[0] if src.get("lines") else 0
                    snippet = elements[0].get("name", "")

                check = det.get("check", "unknown")
                eth_id = SLITHER_TO_ETH.get(check, f"SLITHER-{check}")

                findings.append(Finding(
                    id=eth_id,
                    title=check.replace("-", " ").title(),
                    severity=SEVERITY_MAP.get(det.get("impact", ""), "INFORMATIONAL"),
                    confidence=CONFIDENCE_MAP.get(det.get("confidence", ""), 0.60),
                    file=file_path, line=line_num, code_snippet=snippet,
                    description=det.get("description", ""),
                    recommendation=det.get("markdown", ""),
                    category=check, tool="slither",
                ))
    except FileNotFoundError:
        print("[WARN] Slither not installed", file=sys.stderr)
    except subprocess.TimeoutExpired:
        print("[WARN] Slither timed out (300s)", file=sys.stderr)
    except (json.JSONDecodeError, KeyError) as e:
        print(f"[WARN] Slither parse error: {e}", file=sys.stderr)
    return findings


# ── Aderyn detector → ETH-xxx mapping ────────────────────────────────────────
ADERYN_TO_ETH = {
    "reentrancy": "ETH-001", "tx-origin": "ETH-007", "selfdestruct": "ETH-008",
    "delegatecall": "ETH-019", "unchecked-return": "ETH-018",
    "floating-pragma": "ETH-071", "outdated-solidity": "ETH-072",
    "abi-encode-packed": "ETH-073", "unsafe-erc20": "ETH-041",
    "missing-zero-address": "ETH-045", "unbounded-loop": "ETH-066",
    "weak-randomness": "ETH-037", "uninitialized-variable": "ETH-029",
    "shadowing": "ETH-031",
}

ADERYN_SEVERITY = {"High": "HIGH", "Medium": "MEDIUM", "Low": "LOW", "NC": "INFORMATIONAL"}


def run_aderyn(target_path: str) -> list:
    """Run Aderyn and parse JSON output. Falls back to markdown parsing."""
    findings = []
    json_out = "/tmp/aderyn_output.json"
    md_out = "/tmp/aderyn_output.md"

    try:
        # Try JSON output first
        result = subprocess.run(
            ["aderyn", target_path, "--output", json_out],
            capture_output=True, text=True, timeout=120,
        )

        if os.path.exists(json_out):
            with open(json_out) as f:
                data = json.load(f)

            for severity_key in ["high_issues", "medium_issues", "low_issues", "nc_issues"]:
                issues = data.get(severity_key, {})
                if isinstance(issues, dict):
                    issue_list = issues.get("issues", [])
                elif isinstance(issues, list):
                    issue_list = issues
                else:
                    continue

                sev_label = severity_key.split("_")[0].capitalize()

                for issue in issue_list:
                    title = issue.get("title", "Unknown")
                    detector = issue.get("detector_name", title.lower().replace(" ", "-"))
                    eth_id = ADERYN_TO_ETH.get(detector, f"ADERYN-{detector}")

                    instances = issue.get("instances", [])
                    for inst in instances:
                        file_path = inst.get("contract_path", "")
                        line_num = inst.get("line_no", 0)
                        snippet = inst.get("src", "")

                        findings.append(Finding(
                            id=eth_id,
                            title=title,
                            severity=ADERYN_SEVERITY.get(sev_label, "INFORMATIONAL"),
                            confidence=0.75,
                            file=file_path, line=line_num, code_snippet=snippet,
                            description=issue.get("description", title),
                            recommendation="See Aderyn documentation for remediation.",
                            category=detector, tool="aderyn",
                        ))

            os.unlink(json_out)
            return findings

        # Fallback: try markdown output
        subprocess.run(
            ["aderyn", "-s", target_path, "-o", md_out],
            capture_output=True, text=True, timeout=120,
        )
        if os.path.exists(md_out):
            with open(md_out) as f:
                content = f.read()
            # Parse markdown sections for findings
            current_severity = "INFORMATIONAL"
            for line in content.split("\n"):
                if "## High Issues" in line:
                    current_severity = "HIGH"
                elif "## Medium Issues" in line:
                    current_severity = "MEDIUM"
                elif "## Low Issues" in line:
                    current_severity = "LOW"
                elif line.startswith("### "):
                    title = line.lstrip("# ").strip()
                    findings.append(Finding(
                        id=f"ADERYN-{title[:20]}",
                        title=title, severity=current_severity,
                        confidence=0.70, file="", line=0, code_snippet="",
                        description=title,
                        recommendation="See Aderyn report for details.",
                        category="aderyn", tool="aderyn",
                    ))
            os.unlink(md_out)

    except FileNotFoundError:
        print("[WARN] Aderyn not installed", file=sys.stderr)
    except subprocess.TimeoutExpired:
        print("[WARN] Aderyn timed out (120s)", file=sys.stderr)
    except (json.JSONDecodeError, KeyError) as e:
        print(f"[WARN] Aderyn parse error: {e}", file=sys.stderr)

    return findings


def scan_patterns(target_path: str) -> list:
    """Regex-based pattern scanning for 50+ vulnerability patterns."""
    findings = []
    sol_files = list(Path(target_path).rglob("*.sol"))

    def _add(fid, title, sev, conf, fpath, ln, snip, desc, rec, cat, swc=None):
        findings.append(Finding(
            id=fid, title=title, severity=sev, confidence=conf,
            file=str(fpath), line=ln, code_snippet=snip.strip(),
            description=desc, recommendation=rec, category=cat,
            swc=swc, tool="pattern-scanner",
        ))

    for sol_file in sol_files:
        # Skip test/script/mock files
        path_str = str(sol_file).lower()
        if any(skip in path_str for skip in ["/test/", "/tests/", "/script/", "/mock/", ".t.sol", ".s.sol"]):
            continue

        try:
            content = sol_file.read_text()
            lines = content.split("\n")
        except Exception:
            continue

        cl = content.lower()
        has_safe_erc20 = "safetransfer(" in cl or "safetransferfrom(" in cl
        has_reentrancy_guard = "nonreentrant" in cl or "reentrancyguard" in cl
        has_chainid = "block.chainid" in cl or "chainid" in cl
        has_safemath = "using safemath for" in cl

        pragma_m = re.search(r'pragma solidity\s*[\^>=<~]*\s*(0\.(\d+)\.(\d+))', content)
        pragma_ver = pragma_m.group(1) if pragma_m else "0.8.20"
        pragma_minor = int(pragma_m.group(2)) if pragma_m else 8
        pragma_patch = int(pragma_m.group(3)) if pragma_m else 20
        is_old = pragma_minor < 8

        file_emitted = set()

        for i, line in enumerate(lines, 1):
            stripped = line.strip()
            if stripped.startswith("//") or stripped.startswith("*") or stripped.startswith("/*"):
                continue

            # ── ETH-001: Reentrancy ──────────────────────────────────
            if ".call{value:" in line or ".call{ value:" in line:
                local_guard = any(
                    "nonreentrant" in lines[j - 1].lower()
                    for j in range(max(1, i - 5), i)
                    if j <= len(lines)
                )
                if not local_guard and "ETH-001" not in file_emitted:
                    for j in range(i + 1, min(i + 20, len(lines) + 1)):
                        ctx = lines[j - 1]
                        if ctx.strip().startswith("//"):
                            continue
                        if (re.search(r'\w+\[.*?\]\s*[-+*]?=\s', ctx) or
                            re.search(r'balance\w*\s*[-+]?=', ctx) or
                            re.search(r'\b(state|total|amount|counter|balance)\w*\s*[-+]?=', ctx)):
                            _add("ETH-001", "Single-function Reentrancy (CEI Violation)", "CRITICAL", 0.85,
                                 sol_file, i, stripped,
                                 "External call with value transfer before state update.",
                                 "Follow CEI: update state before external call. Use ReentrancyGuard.",
                                 "reentrancy", "SWC-107")
                            file_emitted.add("ETH-001")
                            break

            # ── ETH-006: Missing Access Control ──────────────────────
            if "function" in line and ("external" in line or "public" in line):
                func_m = re.search(r'function\s+(\w+)', line)
                if func_m:
                    fname = func_m.group(1).lower()
                    sensitive = ["owner", "admin", "mint", "burn", "withdraw", "recover",
                                 "upgrade", "pause", "unpause", "kill", "destroy", "set",
                                 "change", "remove", "delete", "transfer"]
                    is_sensitive = any(s in fname for s in sensitive)
                    has_mod = any(m in line for m in [
                        "onlyOwner", "onlyAdmin", "onlyRole", "only", "auth",
                        "restricted", "whenNotPaused", "initializer", "nonReentrant"])
                    if is_sensitive and not has_mod:
                        has_write = any(
                            re.search(r'\b\w+\s*=\s*[^=]', lines[j - 1]) and
                            "==" not in lines[j - 1] and "!=" not in lines[j - 1]
                            for j in range(i, min(i + 6, len(lines) + 1))
                        )
                        if has_write:
                            _add("ETH-006", "Missing Access Control on Sensitive Function",
                                 "CRITICAL", 0.70, sol_file, i, stripped,
                                 f"Function '{func_m.group(1)}' modifies state without access control.",
                                 "Add onlyOwner, onlyRole, or similar modifier.",
                                 "access-control", "SWC-105")

            # ── ETH-007: tx.origin ────────────────────────────────────
            if "tx.origin" in line and ("require" in line or "if" in line):
                _add("ETH-007", "tx.origin Authentication", "CRITICAL", 0.90,
                     sol_file, i, stripped,
                     "tx.origin used for authentication. Vulnerable to phishing.",
                     "Replace tx.origin with msg.sender.",
                     "access-control", "SWC-115")

            # ── ETH-008: selfdestruct ────────────────────────────────
            if "selfdestruct" in line or "suicide" in line:
                _add("ETH-008", "selfdestruct Usage", "HIGH", 0.75,
                     sol_file, i, stripped,
                     "selfdestruct found. Check access control and proxy implications.",
                     "Add access control. Consider removing if not needed.",
                     "access-control", "SWC-106")

            # ── ETH-010: Uninitialized Proxy ─────────────────────────
            if re.search(r'function\s+(init|initialize)\s*\(', line) and \
               ("public" in line or "external" in line):
                has_init = "initializer" in line
                if not has_init:
                    for j in range(i, min(i + 3, len(lines) + 1)):
                        if "initializer" in lines[j - 1] or "initialized" in lines[j - 1]:
                            has_init = True
                            break
                if not has_init:
                    _add("ETH-010", "Public initialize() Without Protection", "CRITICAL", 0.85,
                         sol_file, i, stripped,
                         "Public init function without initializer modifier.",
                         "Add OpenZeppelin initializer modifier.",
                         "proxy")

            # ── ETH-013: Unchecked Arithmetic ────────────────────────
            if "unchecked" in line and "{" in line:
                _add("ETH-013", "Unchecked Arithmetic Block", "HIGH", 0.70,
                     sol_file, i, stripped,
                     "unchecked block disables overflow protection.",
                     "Ensure values cannot overflow. Add bounds checks.",
                     "arithmetic", "SWC-101")

            if is_old and not has_safemath and "ETH-013-old" not in file_emitted:
                if re.search(r'[\w\]]\s*[-+\*]=\s*\w', line) or re.search(r'\w+\s*=\s*\w+\s*[-+\*]\s*\w', line):
                    if not any(kw in line for kw in ["function", "pragma", "import", "event"]):
                        _add("ETH-013", "Arithmetic Without Overflow Protection (pre-0.8.0)",
                             "HIGH", 0.80, sol_file, i, stripped,
                             f"Solidity {pragma_ver} lacks automatic overflow checks.",
                             "Upgrade to >= 0.8.0 or use SafeMath.",
                             "arithmetic", "SWC-101")
                        file_emitted.add("ETH-013-old")

            # ── ETH-014: Division Before Multiplication ──────────────
            if re.search(r'\b\w+\s*/\s*\w+\s*\*\s*\w+', line):
                if not stripped.startswith("//"):
                    _add("ETH-014", "Division Before Multiplication", "MEDIUM", 0.70,
                         sol_file, i, stripped,
                         "Division before multiplication causes precision loss.",
                         "Reorder: (a * c) / b instead of (a / b) * c.",
                         "arithmetic")

            # ── ETH-018: Unchecked External Call ─────────────────────
            if ".call(" in line or ".call{" in line:
                has_check = any(
                    any(kw in lines[j - 1] for kw in ["require", "if", "success", "assert"])
                    for j in range(i, min(i + 4, len(lines) + 1))
                )
                if not has_check:
                    _add("ETH-018", "Unchecked External Call Return", "HIGH", 0.70,
                         sol_file, i, stripped,
                         "Low-level call return value not checked.",
                         "Check: (bool success, ) = addr.call(...); require(success);",
                         "external-calls", "SWC-104")

            # ── ETH-019: delegatecall ────────────────────────────────
            if "delegatecall(" in line:
                _add("ETH-019", "Delegatecall Usage", "CRITICAL", 0.75,
                     sol_file, i, stripped,
                     "delegatecall executes code in caller's context.",
                     "Only delegatecall to trusted, immutable contracts.",
                     "external-calls", "SWC-112")

            # ── ETH-024: Oracle Manipulation ─────────────────────────
            if "balanceOf(address(this))" in line and any(k in cl for k in ["price", "rate", "oracle"]):
                _add("ETH-024", "Price via balanceOf", "CRITICAL", 0.75,
                     sol_file, i, stripped,
                     "balanceOf(address(this)) for pricing. Flash-loan manipulable.",
                     "Use Chainlink or TWAP oracle.",
                     "oracle")

            if "getReserves()" in line and any(k in cl for k in ["rate", "price", "borrow"]):
                _add("ETH-024", "Oracle via Spot Reserves", "CRITICAL", 0.80,
                     sol_file, i, stripped,
                     "getReserves() spot price for calculations. Manipulable via flash swap.",
                     "Use TWAP oracle or Chainlink.",
                     "oracle")

            # ── ETH-027: Missing Slippage ────────────────────────────
            if re.search(r'amountOut(?:Minimum|Min)\s*:\s*0\b', line):
                _add("ETH-027", "Zero Slippage Protection", "HIGH", 0.85,
                     sol_file, i, stripped,
                     "amountOutMinimum set to 0. Accepts any output amount.",
                     "Allow user to specify minimum output.",
                     "defi")

            # ── ETH-028: Stale Oracle ────────────────────────────────
            if "latestRoundData" in line:
                has_stale_check = any(
                    any(kw in lines[j - 1] for kw in ["updatedAt", "answeredInRound", "stale"])
                    for j in range(i, min(i + 12, len(lines) + 1))
                    if j <= len(lines) and not (j > i and re.search(r'^\s*function\s', lines[j - 1]))
                )
                if not has_stale_check and "ETH-028" not in file_emitted:
                    _add("ETH-028", "Stale Oracle Data", "HIGH", 0.80,
                         sol_file, i, stripped,
                         "latestRoundData() without staleness checks.",
                         "Check updatedAt, answeredInRound, and answer > 0.",
                         "oracle")
                    file_emitted.add("ETH-028")

            # ── ETH-037: Weak Randomness ─────────────────────────────
            if ("block.timestamp" in line or "block.prevrandao" in line or "blockhash(" in line) and \
               any(k in cl for k in ["random", "seed", "lottery", "winner"]):
                _add("ETH-037", "Weak Randomness", "HIGH", 0.75,
                     sol_file, i, stripped,
                     "Block attributes used for randomness. Miner-manipulable.",
                     "Use Chainlink VRF or commit-reveal.",
                     "logic", "SWC-120")

            # ── ETH-038: ecrecover ───────────────────────────────────
            if "ecrecover" in line:
                has_zero = any(
                    "address(0)" in lines[j - 1] or "!= 0" in lines[j - 1]
                    for j in range(i, min(i + 8, len(lines) + 1))
                )
                if not has_zero:
                    _add("ETH-038", "ecrecover Without Zero Check", "HIGH", 0.80,
                         sol_file, i, stripped,
                         "ecrecover may return address(0) for invalid signatures.",
                         "require(recovered != address(0)). Use OpenZeppelin ECDSA.",
                         "logic", "SWC-117")

                if not has_chainid and "ETH-039" not in file_emitted:
                    _add("ETH-039", "Signature Replay Risk", "CRITICAL", 0.70,
                         sol_file, i, stripped,
                         "ecrecover without chain ID. Cross-chain replay possible.",
                         "Include block.chainid and nonce. Use EIP-712.",
                         "logic", "SWC-121")
                    file_emitted.add("ETH-039")

            # ── ETH-041: ERC20 without SafeERC20 ────────────────────
            if re.search(r'\b\w+\.\s*transfer\s*\(', line) and "safeTransfer" not in line:
                if "msg.sender.transfer" not in line and ".call{" not in line:
                    if re.search(r'\.transfer\s*\(\s*\w+.*,\s*\w+', line):
                        _add("ETH-041", "ERC-20 Transfer Without SafeERC20", "HIGH", 0.75,
                             sol_file, i, stripped,
                             "ERC-20 transfer without SafeERC20. USDT doesn't return bool.",
                             "Use token.safeTransfer().",
                             "token")

            # ── ETH-049: Missing _disableInitializers ────────────────
            if ("Initializable" in line or "initializer" in line) and "ETH-049" not in file_emitted:
                if "function initialize" in cl and "_disableinitializers" not in cl:
                    has_disable = False
                    for j in range(1, len(lines) + 1):
                        if "constructor" in lines[j - 1].lower():
                            for k in range(j, min(j + 15, len(lines) + 1)):
                                if "_disableInitializers" in lines[k - 1]:
                                    has_disable = True
                                    break
                            break
                    if not has_disable:
                        _add("ETH-049", "Missing _disableInitializers", "CRITICAL", 0.80,
                             sol_file, i, stripped,
                             "Initializable without _disableInitializers() in constructor.",
                             "Add constructor() { _disableInitializers(); }",
                             "proxy")
                        file_emitted.add("ETH-049")

            # ── ETH-057: Vault Share Inflation ───────────────────────
            if re.search(r'totalSupply\s*(\(\s*\))?\s*==\s*0|totalShares\s*==\s*0', line):
                if any(k in cl for k in ["deposit", "mint", "share"]):
                    _add("ETH-057", "Vault Share Inflation", "CRITICAL", 0.75,
                         sol_file, i, stripped,
                         "Share calculation at totalSupply==0. First depositor attack.",
                         "Add virtual shares offset or mint dead shares.",
                         "defi")

            # ── ETH-064: Unprotected Callback ────────────────────────
            if re.search(r'function\s+(onERC721Received|onERC1155Received|onFlashLoan|uniswapV\dCall)', line):
                has_sender = any(
                    "msg.sender" in lines[j - 1] and ("require" in lines[j - 1] or "==" in lines[j - 1])
                    for j in range(i, min(i + 8, len(lines) + 1))
                )
                if not has_sender:
                    _add("ETH-064", "Unprotected Callback", "HIGH", 0.65,
                         sol_file, i, stripped,
                         "Callback without msg.sender validation.",
                         "Verify msg.sender is the expected caller.",
                         "defi")

            # ── ETH-066: Unbounded Loop ──────────────────────────────
            if "for" in line and ".length" in line:
                _add("ETH-066", "Unbounded Loop", "HIGH", 0.70,
                     sol_file, i, stripped,
                     "Loop over dynamic array length. May exceed gas limit.",
                     "Add bounds or use pagination.",
                     "gas-dos", "SWC-128")

            # ── ETH-071: Floating Pragma ─────────────────────────────
            if "pragma solidity ^" in line or "pragma solidity >=" in line:
                _add("ETH-071", "Floating Pragma", "LOW", 0.95,
                     sol_file, i, stripped,
                     "Floating pragma allows different compiler versions.",
                     "Lock pragma: pragma solidity 0.8.x;",
                     "miscellaneous", "SWC-103")

            # ── ETH-072: Outdated Compiler ───────────────────────────
            if "pragma solidity" in line:
                for old in ["0.4.", "0.5.", "0.6.", "0.7."]:
                    if old in line:
                        _add("ETH-072", "Outdated Compiler", "LOW", 0.95,
                             sol_file, i, stripped,
                             "Outdated Solidity version. Missing security fixes.",
                             "Upgrade to Solidity 0.8.x+.",
                             "miscellaneous", "SWC-102")
                        break

            # ── ETH-073: abi.encodePacked ────────────────────────────
            if "abi.encodePacked" in line:
                _add("ETH-073", "abi.encodePacked Hash Collision", "MEDIUM", 0.65,
                     sol_file, i, stripped,
                     "abi.encodePacked with dynamic types may cause hash collisions.",
                     "Use abi.encode instead.",
                     "logic", "SWC-133")

            # ── ETH-079: transfer/send ───────────────────────────────
            if ".transfer(" in line or ".send(" in line:
                _add("ETH-079", "Hardcoded Gas (transfer/send)", "LOW", 0.80,
                     sol_file, i, stripped,
                     ".transfer()/.send() forwards only 2300 gas.",
                     "Use .call{value: amount}('') with ReentrancyGuard.",
                     "miscellaneous", "SWC-134")

            # ── ETH-081: TSTORE Slot Collision ───────────────────────
            if "tstore(" in line:
                slot_m = re.search(r'tstore\s*\(\s*(0x[0-9a-fA-F]{1,4}|[0-9]{1,3})\s*,', line)
                if slot_m:
                    _add("ETH-081", "Transient Storage Slot Collision", "CRITICAL", 0.80,
                         sol_file, i, stripped,
                         f"TSTORE uses small slot ({slot_m.group(1)}). Collision risk.",
                         "Use namespaced: keccak256('Contract.lock').",
                         "transient-storage")

            # ── ETH-086: tx.origin == msg.sender (EIP-7702) ─────────
            if "tx.origin" in line and "msg.sender" in line and "==" in line:
                _add("ETH-086", "Broken tx.origin == msg.sender (EIP-7702)", "CRITICAL", 0.90,
                     sol_file, i, stripped,
                     "tx.origin == msg.sender no longer guarantees EOA after EIP-7702.",
                     "Remove this check.",
                     "access-control")

            # ── ETH-089: extcodesize/isContract ──────────────────────
            if "extcodesize" in line or "isContract" in line:
                _add("ETH-089", "EOA Code Assumption Failure", "HIGH", 0.70,
                     sol_file, i, stripped,
                     "extcodesize/isContract unreliable for EOA detection.",
                     "Do not rely on code size for account type.",
                     "access-control")

            # ── ETH-098: Missing Input Validation ────────────────────
            if "function" in line and ("external" in line or "public" in line):
                params_m = re.search(r'function\s+\w+\s*\(([^)]+)\)', line)
                if params_m and ("uint" in params_m.group(1) or "address" in params_m.group(1)):
                    has_val = any(
                        "require(" in lines[j - 1] or "revert" in lines[j - 1]
                        for j in range(i, min(i + 6, len(lines) + 1))
                    )
                    if not has_val:
                        _add("ETH-098", "Missing Input Validation", "HIGH", 0.60,
                             sol_file, i, stripped,
                             "Parameters not validated.",
                             "Add require() for bounds and zero address.",
                             "input-validation")

            # ── ETH-004: Read-only Reentrancy ────────────────────────
            if "ETH-004" not in file_emitted:
                if ("receive()" in line or "fallback()" in line) and "external" in line:
                    for j in range(i, min(i + 15, len(lines) + 1)):
                        ctx = lines[j - 1]
                        if re.search(r'\b(target|vuln|victim)\w*\.\w+\(', ctx, re.IGNORECASE) or \
                           "get_virtual_price" in ctx or "getReward" in ctx:
                            _add("ETH-004", "Read-only Reentrancy Risk", "HIGH", 0.70,
                                 sol_file, i, stripped,
                                 "Callback reads external state during reentrancy window.",
                                 "Use reentrancy-aware oracles or check lock in view functions.",
                                 "reentrancy")
                            file_emitted.add("ETH-004")
                            break

            # ── ETH-009: Unprotected Ownership Function ──────────────
            if "function" in line and ("public" in line or "external" in line):
                func_m2 = re.search(r'function\s+(\w+)', line)
                if func_m2 and func_m2.group(1).lower() in [
                    "changeowner", "setowner", "transferownership", "updateowner"]:
                    if not any(m in line for m in ["onlyOwner", "only", "auth"]):
                        _add("ETH-009", "Unprotected Ownership Function", "CRITICAL", 0.85,
                             sol_file, i, stripped,
                             "Ownership change without access control.",
                             "Add onlyOwner modifier.",
                             "access-control", "SWC-100")

            # ── ETH-016: Rounding Errors ─────────────────────────────
            if re.search(r'Math\.mulDiv\s*\(', line):
                rm = re.search(r'Math\.Rounding\s*\(\s*([0-3])\s*\)', line)
                if rm and int(rm.group(1)) >= 2:
                    _add("ETH-016", "Asymmetric Rounding in mulDiv", "MEDIUM", 0.70,
                         sol_file, i, stripped,
                         f"Math.mulDiv uses Rounding({rm.group(1)}) — may create pricing asymmetry.",
                         "Use consistent rounding (Floor for user, Ceil for protocol).",
                         "arithmetic")

            # ── ETH-017: Precision Loss ──────────────────────────────
            if re.search(r'/\s*\(?\s*(?:\d+\s*(?:days|hours|minutes|seconds)\s*\*\s*1e\d+|1e\d{2,})', line):
                if "ETH-017" not in file_emitted:
                    _add("ETH-017", "Precision Loss in Division", "MEDIUM", 0.70,
                         sol_file, i, stripped,
                         "Division by large denominator. Small numerators round to zero.",
                         "Use mulDiv or higher precision intermediates.",
                         "arithmetic")
                    file_emitted.add("ETH-017")

            # ── ETH-021: DoS with Failed Call ────────────────────────
            if (".transfer(" in line or ".send(" in line):
                preceding = cl[max(0, content.find(line) - 200):content.find(line)]
                if "for" in preceding:
                    _add("ETH-021", "DoS with Failed Call in Loop", "HIGH", 0.70,
                         sol_file, i, stripped,
                         ".transfer()/.send() in loop. Single failure reverts batch.",
                         "Use pull-payment pattern.",
                         "gas-dos", "SWC-113")

            # ── ETH-026: MEV / Sandwich Attack ───────────────────────
            if re.search(r'\b(swap|exactInput|swapExact)\w*\(', line, re.IGNORECASE) and "ETH-026" not in file_emitted:
                has_slip = any(
                    re.search(r'(minAmount|amountOutMin|slippage|minReturn)', lines[j - 1], re.IGNORECASE)
                    for j in range(max(1, i - 5), min(i + 10, len(lines) + 1))
                )
                has_dl = any(
                    re.search(r'deadline|block\.timestamp', lines[j - 1])
                    for j in range(max(1, i - 5), min(i + 10, len(lines) + 1))
                )
                if not has_slip and not has_dl:
                    _add("ETH-026", "MEV / Sandwich Attack Risk", "HIGH", 0.70,
                         sol_file, i, stripped,
                         "Swap without slippage or deadline protection.",
                         "Add minimum output and deadline parameters.",
                         "defi")
                    file_emitted.add("ETH-026")

            # ── ETH-029: Uninitialized Storage Pointer ───────────────
            if re.search(r'\bstorage\b', line) and "function" not in line and "pragma" not in line:
                if "=" not in line:
                    _add("ETH-029", "Uninitialized Storage Pointer", "HIGH", 0.65,
                         sol_file, i, stripped,
                         "Storage pointer without initialization. May point to wrong slot.",
                         "Initialize storage pointers explicitly.",
                         "storage", "SWC-109")

            # ── ETH-030: Storage Collision (Proxy) ───────────────────
            if "delegatecall" in line and "implementation" in cl:
                if "ETH-030" not in file_emitted:
                    _add("ETH-030", "Storage Collision Risk (Proxy)", "CRITICAL", 0.70,
                         sol_file, i, stripped,
                         "delegatecall in proxy. Storage layout mismatch causes collision.",
                         "Use EIP-1967 storage slots.",
                         "storage", "SWC-124")
                    file_emitted.add("ETH-030")

            # ── ETH-032: Unexpected Ether Balance ────────────────────
            if "address(this).balance" in line:
                if re.search(r'==\s*\d|==\s*\w+', line) or re.search(r'require\s*\(.*address\(this\)\.balance\s*==', line):
                    _add("ETH-032", "Strict Equality on Ether Balance", "HIGH", 0.80,
                         sol_file, i, stripped,
                         "Strict equality on balance. Attacker can force ETH via selfdestruct.",
                         "Use >= or <= instead of ==.",
                         "logic", "SWC-132")

            # ── ETH-033: Arbitrary Storage Write ─────────────────────
            if is_old and re.search(r'\.\s*length\s*[-+]?=', line):
                _add("ETH-033", "Array Length Manipulation", "CRITICAL", 0.90,
                     sol_file, i, stripped,
                     "Direct .length modification in pre-0.6.0 enables arbitrary storage writes.",
                     "Upgrade to Solidity >= 0.6.0.",
                     "storage", "SWC-124")

            # ── ETH-034: Strict Equality on Balance ──────────────────
            if re.search(r'(balance|totalSupply|supply)\w*\s*==\s*\d', line) or \
               re.search(r'\.balanceOf\s*\([^)]*\)\s*==\s*\d', line):
                _add("ETH-034", "Strict Equality on Balance", "HIGH", 0.70,
                     sol_file, i, stripped,
                     "Strict equality on balance. Manipulable via transfer/selfdestruct.",
                     "Use >= or <= instead of ==.",
                     "logic", "SWC-132")

            # ── ETH-036: Timestamp Dependence ────────────────────────
            if "block.timestamp" in line and re.search(r'block\.timestamp\s*[><=!]+', line):
                if any(k in cl for k in ["lock", "unlock", "expire", "cooldown", "delay"]):
                    if "ETH-036" not in file_emitted:
                        _add("ETH-036", "Timestamp Dependence", "MEDIUM", 0.65,
                             sol_file, i, stripped,
                             "Logic depends on block.timestamp. Miners can manipulate ~15s.",
                             "Avoid strict equality. Consider block.number.",
                             "logic", "SWC-116")
                        file_emitted.add("ETH-036")

            # ── ETH-042: Fee-on-Transfer Token ───────────────────────
            if "transferFrom" in line and not has_safe_erc20:
                has_bal = any(
                    "balanceOf" in lines[j - 1] and ("before" in lines[j - 1].lower() or "after" in lines[j - 1].lower())
                    for j in range(max(1, i - 3), min(i + 5, len(lines) + 1))
                )
                if not has_bal and "ETH-042" not in file_emitted:
                    _add("ETH-042", "Fee-on-Transfer Incompatibility", "HIGH", 0.55,
                         sol_file, i, stripped,
                         "transferFrom without balance diff check. Fee tokens deliver less.",
                         "Check balanceOf before/after transfer.",
                         "token")
                    file_emitted.add("ETH-042")

            # ── ETH-044: ERC-777 Reentrancy Hook ────────────────────
            if re.search(r'ERC777|IERC777|tokensReceived|tokensToSend', line):
                if not has_reentrancy_guard:
                    _add("ETH-044", "ERC-777 Reentrancy via Token Hook", "HIGH", 0.75,
                         sol_file, i, stripped,
                         "ERC-777 hooks can trigger reentrancy. No guard detected.",
                         "Add nonReentrant or use ERC-20.",
                         "token")

            # ── ETH-045: Zero Address Check ──────────────────────────
            if re.search(r'function\s+\w*(set|update|change|transfer)\w*(Owner|Admin|Address)\w*\s*\(', line, re.IGNORECASE):
                if "address" in line and ("public" in line or "external" in line):
                    has_zc = any(
                        "address(0)" in lines[j - 1] and ("!=" in lines[j - 1] or "require" in lines[j - 1])
                        for j in range(i, min(i + 5, len(lines) + 1))
                    )
                    if not has_zc:
                        _add("ETH-045", "Missing Zero Address Check", "MEDIUM", 0.65,
                             sol_file, i, stripped,
                             "Critical address setter without address(0) validation.",
                             "Add require(newAddr != address(0)).",
                             "token")

            # ── ETH-046: Approval Race Condition ─────────────────────
            if ".approve(" in line and "safeApprove" not in line:
                if "ETH-046" not in file_emitted:
                    _add("ETH-046", "ERC-20 Approve Race Condition", "MEDIUM", 0.60,
                         sol_file, i, stripped,
                         "approve() vulnerable to front-running race condition.",
                         "Use safeIncreaseAllowance or set to 0 first.",
                         "token")
                    file_emitted.add("ETH-046")

            # ── ETH-047: Infinite Approval ───────────────────────────
            if "type(uint256).max" in line and "approve" in line:
                _add("ETH-047", "Infinite Token Approval", "LOW", 0.75,
                     sol_file, i, stripped,
                     "Unlimited approval. If spender compromised, all tokens at risk.",
                     "Approve only exact amount needed.",
                     "token")

            # ── ETH-048: Token Supply Manipulation ───────────────────
            if "_mint(" in line:
                has_auth2 = any(
                    any(m in lines[j - 1] for m in ["onlyOwner", "onlyRole", "only", "auth", "require"])
                    for j in range(max(1, i - 3), i + 1)
                )
                if not has_auth2:
                    _add("ETH-048", "Unprotected Token Minting", "HIGH", 0.65,
                         sol_file, i, stripped,
                         "_mint() without access control.",
                         "Restrict minting with onlyOwner/onlyRole.",
                         "token")

            # ── ETH-055: Governance Manipulation ─────────────────────
            if re.search(r'function\s+\w*(propose|vote|execute)\w*\s*\(', line, re.IGNORECASE):
                if "ETH-055" not in file_emitted:
                    has_snap = any(
                        any(k in lines[j - 1] for k in ["snapshot", "checkpoint", "getPastVotes", "getPriorVotes"])
                        for j in range(max(1, i - 20), min(i + 20, len(lines) + 1))
                    )
                    if not has_snap:
                        _add("ETH-055", "Governance Without Vote Snapshot", "HIGH", 0.65,
                             sol_file, i, stripped,
                             "Governance without snapshotting. Flash-loan voting possible.",
                             "Use ERC20Votes with getPastVotes().",
                             "defi")
                        file_emitted.add("ETH-055")

            # ── ETH-060: Missing Deadline ────────────────────────────
            if re.search(r'deadline\s*:\s*block\.timestamp\b', line):
                _add("ETH-060", "Ineffective Deadline (block.timestamp)", "MEDIUM", 0.80,
                     sol_file, i, stripped,
                     "Deadline set to block.timestamp — always passes.",
                     "Use block.timestamp + buffer or user-specified deadline.",
                     "defi")
            if "type(uint256).max" in line and any(k in cl for k in ["deadline", "swap"]):
                _add("ETH-060", "Hardcoded Max Deadline", "MEDIUM", 0.70,
                     sol_file, i, stripped,
                     "Deadline set to max — no protection.",
                     "Allow user to specify deadline.",
                     "defi")

            # ── ETH-065: Cross-protocol Risk ─────────────────────────
            if re.search(r'function\s+\w+\s*\([^)]*address\s+\w*(?:protocol|target|router|pool)', line, re.IGNORECASE):
                if "ETH-065" not in file_emitted:
                    _add("ETH-065", "User-Supplied Protocol Address", "MEDIUM", 0.60,
                         sol_file, i, stripped,
                         "Accepts user-controlled protocol address. Malicious contract risk.",
                         "Whitelist allowed addresses or validate against registry.",
                         "defi")
                    file_emitted.add("ETH-065")

            # ── ETH-075: No Effects / Dead Code ──────────────────────
            if re.search(r'\bdelete\s+\w+\[', line) and "mapping" not in line:
                _add("ETH-075", "Incorrect Array Deletion", "MEDIUM", 0.65,
                     sol_file, i, stripped,
                     "delete on array element leaves gap (sets to zero).",
                     "Swap with last element and pop.",
                     "miscellaneous", "SWC-135")

            # ── ETH-076: Missing Events ──────────────────────────────
            if re.search(r'\b(owner|admin|paused|implementation)\s*=\s*', line) and \
               "function" not in line and "constructor" not in line and "event" not in line:
                if stripped and not stripped.startswith("//"):
                    has_emit = any("emit " in lines[j - 1] for j in range(i, min(i + 4, len(lines) + 1)))
                    if not has_emit and "ETH-076" not in file_emitted:
                        _add("ETH-076", "Missing Event on Critical State Change", "LOW", 0.55,
                             sol_file, i, stripped,
                             "Critical state modified without event. Off-chain monitoring blind.",
                             "Emit event after updating critical state.",
                             "miscellaneous")
                        file_emitted.add("ETH-076")

            # ── ETH-078: Private Data On-Chain ───────────────────────
            if re.search(r'\bprivate\b', line) and any(kw in line.lower() for kw in [
                    "password", "secret", "key", "pin", "seed"]):
                _add("ETH-078", "Sensitive Private Data On-Chain", "MEDIUM", 0.70,
                     sol_file, i, stripped,
                     "Private variables are readable via storage slot inspection.",
                     "Never store secrets on-chain. Use commit-reveal.",
                     "miscellaneous", "SWC-136")

            # ── ETH-097: Known Compiler Bug (Dirty Bytes) ────────────
            if pragma_minor == 8 and pragma_patch < 15 and ".push(" in line and "bytes" in cl:
                _add("ETH-097", "Known Compiler Bug — Dirty Bytes", "HIGH", 0.70,
                     sol_file, i, stripped,
                     f"Solidity {pragma_ver} has dirty bytes bug (fixed 0.8.15).",
                     "Upgrade to >= 0.8.15.",
                     "miscellaneous")

    return findings


def run_full_scan(target_path: str, tools: list = None, threshold: float = 0.7) -> list:
    """Run all tools, merge findings, apply FP filters, and return clean results.

    Chains: scan_patterns() + run_slither() + run_aderyn() → merge → filter → return.

    Args:
        target_path: Path to contracts directory
        tools: Tools to run (default: ["patterns", "slither", "aderyn"])
        threshold: Minimum confidence to keep (default: 0.7)

    Returns:
        Deduplicated, filtered list of Finding objects
    """
    from merge import merge_findings, filter_low_confidence, apply_context_filters

    if tools is None:
        tools = ["patterns", "slither", "aderyn"]

    findings_lists = []

    if "patterns" in tools:
        findings_lists.append(scan_patterns(target_path))
    if "slither" in tools:
        findings_lists.append(run_slither(target_path))
    if "aderyn" in tools:
        findings_lists.append(run_aderyn(target_path))

    merged = merge_findings(findings_lists)

    # Build full content for context-based FP filtering
    full_content = ""
    for sol in Path(target_path).rglob("*.sol"):
        try:
            full_content += sol.read_text() + "\n"
        except Exception:
            pass
    if full_content:
        merged = apply_context_filters(merged, full_content)

    return filter_low_confidence(merged, threshold)


def main():
    parser = argparse.ArgumentParser(description="Solidity Audit Scanner")
    parser.add_argument("target", help="Path to contracts directory")
    parser.add_argument("--output", choices=["text", "json"], default="text")
    parser.add_argument("-f", "--file", help="Output file path")
    parser.add_argument("--tools", default="slither,aderyn,patterns",
                        help="Comma-separated tools")

    args = parser.parse_args()
    if not os.path.exists(args.target):
        print(f"Error: '{args.target}' not found", file=sys.stderr)
        sys.exit(1)

    tools = args.tools.split(",")
    results = ScanResults(
        project=os.path.basename(os.path.abspath(args.target)),
        timestamp=datetime.now().isoformat(),
        tools_used=tools,
    )

    print(f"Scanning {args.target} with: {', '.join(tools)}", file=sys.stderr)

    if "slither" in tools:
        for f in run_slither(args.target):
            results.add_finding(f)

    if "aderyn" in tools:
        for f in run_aderyn(args.target):
            results.add_finding(f)

    if "patterns" in tools:
        for f in scan_patterns(args.target):
            results.add_finding(f)

    results.calculate_score()

    output = json.dumps(results.to_dict(), indent=2)
    if args.file:
        with open(args.file, "w") as f:
            f.write(output)
        print(f"Results: {args.file} ({results.summary['total']} findings, score {results.security_score}/100)",
              file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
