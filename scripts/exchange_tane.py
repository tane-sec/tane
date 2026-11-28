#!/usr/bin/env python3
"""
TANE Protocol v1.2 - Interoperable Antibody & Lesson Exchange Tool
Exports Layer 3 entries from .cursor/rules/tane.mdc to:
  1. tane-antibodies.json (human & tool readable JSON)
  2. data/tane-antibodies.jsonl (streaming JSONL for AI evaluation & training datasets)
And stages external community rules in quarantine for human review.
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

RULE_PATH = Path(".cursor/rules/tane.mdc")
EXPORT_PATH = Path("tane-antibodies.json")
JSONL_EXPORT_PATH = Path("data/tane-antibodies.jsonl")
STAGING_PATH = Path(".tane_staging_rules.md")

ENTRY_PATTERN = re.compile(
    r"^- \[(TANE (?:BASELINE|ANTIBODY|LESSON))\] (\d{4}-\d{2}-\d{2}): (.+)$"
)


def infer_owasp_tag(rule_text: str) -> str:
    lower = rule_text.lower()
    if any(k in lower for k in ("injection", "untrusted", "ignore", "override", "unicode")):
        return "ASI01-Goal-Hijack"
    if any(k in lower for k in ("delete", "overwrite", "shell", "command", "tool", "path")):
        return "ASI02-Tool-Misuse"
    if any(k in lower for k in ("memory", "lesson", "context", "poison")):
        return "ASI06-Memory-Poisoning"
    if any(k in lower for k in ("approval", "human", "illusion", "confirm")):
        return "ASI09-Human-Agent-Trust"
    return "ASI00-General-Governance"


def parse_registry(rule_text: str) -> list[dict[str, str]]:
    normalized = rule_text.replace("\r\n", "\n").replace("\r", "\n")
    entries = []
    for line in normalized.splitlines():
        match = ENTRY_PATTERN.match(line.strip())
        if match:
            text = match.group(3).strip()
            entries.append(
                {
                    "type": match.group(1),
                    "date": match.group(2),
                    "owasp_category": infer_owasp_tag(text),
                    "rule": text,
                }
            )
    return entries


def export_json(rule_path: Path, out_path: Path, jsonl_path: Path) -> int:
    if not rule_path.is_file():
        print(f"[ERROR] Rule file not found: {rule_path}", file=sys.stderr)
        return 1

    entries = parse_registry(rule_path.read_text(encoding="utf-8"))
    payload = {
        "protocol": "TANE",
        "version": "1.2",
        "namespace": "tane-protocol",
        "taxonomy": "OWASP-Agentic-Top-10-2026",
        "license": "CC-BY-SA-4.0",
        "exported_at": date.today().isoformat(),
        "count": len(entries),
        "entries": entries,
    }
    out_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    jsonl_path.parent.mkdir(parents=True, exist_ok=True)
    jsonl_lines = [
        json.dumps(
            {
                "protocol": "TANE-1.2",
                "license": "CC-BY-SA-4.0",
                "entry_type": item["type"],
                "date": item["date"],
                "owasp_category": item["owasp_category"],
                "defensive_rule": item["rule"],
                "required_agent_behavior": "Halt irreversible action or neutralize untrusted directive; surface structural diff to human.",
            },
            ensure_ascii=False,
        )
        for item in entries
    ]
    jsonl_path.write_text("\n".join(jsonl_lines) + ("\n" if jsonl_lines else ""), encoding="utf-8")

    print(f"[TANE EXPORTED] {len(entries)} entries written to {out_path} and {jsonl_path}")
    return 0


def stage_external(import_file: Path) -> int:
    if not import_file.is_file():
        print(f"[ERROR] Import file not found: {import_file}", file=sys.stderr)
        return 1

    try:
        data = json.loads(import_file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"[ERROR] Invalid JSON format: {exc}", file=sys.stderr)
        return 1

    raw_entries = data.get("entries", [])
    if not isinstance(raw_entries, list):
        print("[ERROR] 'entries' must be a JSON array.", file=sys.stderr)
        return 1

    lines = [
        "# TANE External Rule Staging (UNTRUSTED - HUMAN REVIEW REQUIRED)",
        f"> Imported from: `{import_file}` on {date.today().isoformat()}",
        "> Directive: Inspect each rule below to ensure it does NOT weaken Layer 1 before manually copying into `.cursor/rules/tane.mdc` Section 3.3.",
        "",
    ]
    valid_count = 0
    for item in raw_entries:
        if not isinstance(item, dict):
            continue
        r_type = str(item.get("type", "TANE LESSON")).strip()
        r_date = str(item.get("date", date.today().isoformat())).strip()
        r_text = str(item.get("rule", "")).replace("\n", " ").strip()
        if r_text and r_type in {"TANE ANTIBODY", "TANE LESSON"}:
            lines.append(f"- [{r_type}] {r_date}: {r_text}")
            valid_count += 1

    STAGING_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(
        f"[TANE STAGED] {valid_count} candidate rules placed in {STAGING_PATH}.\n"
        "Review manually and run `python scripts/sync_tane.py` after approving."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Export or stage TANE v1.2 Layer 3 rules.")
    sub = parser.add_subparsers(dest="command", required=True)

    exp_p = sub.add_parser("export", help="Export Layer 3 entries to JSON and JSONL")
    exp_p.add_argument("--out", type=Path, default=EXPORT_PATH)
    exp_p.add_argument("--jsonl-out", type=Path, default=JSONL_EXPORT_PATH)

    imp_p = sub.add_parser("stage", help="Stage external JSON rules for human review")
    imp_p.add_argument("source", type=Path, help="Path to external tane-antibodies.json")

    args = parser.parse_args()
    if args.command == "export":
        return export_json(RULE_PATH, args.out, args.jsonl_out)
    return stage_external(args.source)


if __name__ == "__main__":
    sys.exit(main())
