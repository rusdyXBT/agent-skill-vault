#!/usr/bin/env python3
"""
Finding Merger — Deduplication, confidence boosting, and false positive reduction.

Merges findings from multiple tool outputs, boosts confidence on multi-tool
agreement, and filters false positives based on code context.

Usage:
    python3 merge.py slither.json scan.json -o merged.json
    python3 merge.py findings.json --apply-context ./contracts -o filtered.json
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path


def _get(finding, key, default=None):
    """Get attribute from dict or dataclass."""
    if isinstance(finding, dict):
        return finding.get(key, default)
    return getattr(finding, key, default)


def _set(finding, key, value):
    """Set attribute on dict or dataclass."""
    if isinstance(finding, dict):
        finding[key] = value
    else:
        setattr(finding, key, value)


def _finding_key(finding):
    """Group key: (file, line_bucket, pattern_id_or_category)."""
    file_path = _get(finding, "file", "")
    line_num = _get(finding, "line", 0)
    fid = _get(finding, "id", "")

    pattern_key = fid if fid.startswith("ETH-") else _get(finding, "category", "unknown")
    line_bucket = (line_num // 3) * 3

    return (file_path, line_bucket, pattern_key)


def merge_findings(findings_lists):
    """Merge findings from multiple tool outputs with confidence boosting.

    Groups by (file, line±3, pattern). When multiple tools agree:
    - 2 tools: +10% confidence
    - 3+ tools: cap at 95%
    """
    groups = {}
    for findings in findings_lists:
        for finding in findings:
            key = _finding_key(finding)
            groups.setdefault(key, []).append(finding)

    merged = []
    for group in groups.values():
        # Keep finding with longest description as primary
        primary = max(group, key=lambda f: len(_get(f, "description", "")))
        tools = {_get(f, "tool", "unknown") for f in group}
        base = _get(primary, "confidence", 0.5)

        if len(tools) >= 3:
            boosted = min(0.95, base + 0.15)
        elif len(tools) == 2:
            boosted = min(0.95, base + 0.10)
        else:
            boosted = base

        _set(primary, "confidence", boosted)
        _set(primary, "tools_agreed", sorted(tools))
        merged.append(primary)

    return merged


def filter_low_confidence(findings, threshold=0.7):
    """Remove findings below confidence threshold."""
    return [f for f in findings if _get(f, "confidence", 0) >= threshold]


def apply_context_filters(findings, content):
    """Remove false positives based on code context.

    Checks compensating controls:
    - Reentrancy with nonReentrant modifier
    - Overflow in Solidity >= 0.8 outside unchecked blocks
    - Missing access control where modifier exists
    - Unsafe ERC20 where safeTransfer is used
    """
    if not content:
        return findings

    lines = content.split("\n")
    cl = content.lower()

    pragma_m = re.search(r'pragma solidity\s*[\^>=<~]*\s*(0\.(\d+)\.\d+)', content)
    pragma_minor = int(pragma_m.group(2)) if pragma_m else 8

    filtered = []
    for finding in findings:
        fid = _get(finding, "id", "")
        line_num = _get(finding, "line", 0)
        category = _get(finding, "category", "")

        # Reentrancy with nonReentrant in scope
        if fid in ("ETH-001", "ETH-002", "ETH-003") or "reentrancy" in category:
            if _has_modifier_in_scope(lines, line_num, "nonReentrant"):
                continue

        # Overflow in >= 0.8 outside unchecked
        if fid == "ETH-013" and pragma_minor >= 8:
            title = _get(finding, "title", "")
            if "Without Overflow" in title and not _is_in_unchecked(lines, line_num):
                continue

        # Missing access control where modifier exists
        if fid in ("ETH-006", "ETH-009"):
            if (_has_modifier_in_scope(lines, line_num, "onlyOwner") or
                _has_modifier_in_scope(lines, line_num, "onlyRole") or
                _has_modifier_in_scope(lines, line_num, "onlyAdmin")):
                continue

        # SafeERC20 FP
        if fid in ("ETH-041", "ETH-022"):
            if "safetransfer(" in cl or "safetransferfrom(" in cl:
                if 0 < line_num <= len(lines):
                    if "safeTransfer" in lines[line_num - 1]:
                        continue

        filtered.append(finding)

    return filtered


def _has_modifier_in_scope(lines, target_line, modifier):
    """Check if modifier exists in the function containing target_line."""
    if target_line <= 0 or target_line > len(lines):
        return False
    for i in range(target_line - 1, max(0, target_line - 30), -1):
        if re.search(r'\bfunction\s+\w+', lines[i]):
            for j in range(i, min(i + 3, len(lines))):
                if modifier in lines[j]:
                    return True
            return False
    return False


def _is_in_unchecked(lines, target_line):
    """Check if target_line is inside an unchecked {} block."""
    if target_line <= 0 or target_line > len(lines):
        return False
    depth = 0
    for i in range(target_line - 1, max(0, target_line - 20), -1):
        depth += lines[i].count("}") - lines[i].count("{")
        if "unchecked" in lines[i] and "{" in lines[i] and depth <= 0:
            return True
    return False


def main():
    parser = argparse.ArgumentParser(description="Finding Merger")
    parser.add_argument("inputs", nargs="+", help="JSON finding files to merge")
    parser.add_argument("-o", "--output", help="Output file")
    parser.add_argument("--apply-context", help="Contracts path for FP filtering")
    parser.add_argument("--threshold", type=float, default=0.7, help="Confidence threshold")

    args = parser.parse_args()

    findings_lists = []
    for path in args.inputs:
        with open(path) as f:
            data = json.load(f)
        if isinstance(data, list):
            findings_lists.append(data)
        elif "findings" in data:
            findings_lists.append(data["findings"])
        else:
            print(f"[WARN] Unexpected format in {path}", file=sys.stderr)

    merged = merge_findings(findings_lists)

    if args.apply_context:
        full_content = ""
        for sol in Path(args.apply_context).rglob("*.sol"):
            try:
                full_content += sol.read_text() + "\n"
            except Exception:
                pass
        if full_content:
            merged = apply_context_filters(merged, full_content)

    merged = filter_low_confidence(merged, args.threshold)

    output = json.dumps(merged, indent=2, default=str)
    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Merged: {len(merged)} findings → {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
