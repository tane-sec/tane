#!/usr/bin/env python3
"""
TANE Protocol v1.2 - Unified constitutional CLI.

Subcommands:
  verify [--file PATH]   Check Layer 1 SHA-256 on the master and every sync target.
  sync                   Project AGENTS.md onto IDE copies.
  export                 Write deterministic antibody JSON and JSONL.
  stage SOURCE           Quarantine an external rule file for human review.
  install --target DIR   Drop TANE into another repository and sync it.
"""

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

EXPECTED_LAYER1_HASH = "9254a46707f12bfb0b541f7c85111209d8f2b9b0444df9e85165fbfe3c36c62a"

RAW_BASE_URL = "https://raw.githubusercontent.com/tane-protocol/tane/main"

MASTER_REL = Path("AGENTS.md")
SYNCED_RELS = (
    Path(".cursor/rules/tane.mdc"),
    Path("CLAUDE.md"),
    Path(".github/copilot-instructions.md"),
)
REQUIRED_RELS = (MASTER_REL, *SYNCED_RELS)

START_MARKER = '<!-- TANE-PROTOCOL:START version="1.2" -->'
END_MARKER = "<!-- TANE-PROTOCOL:END -->"
MARKER_RE = re.compile(
    r"<!-- TANE-PROTOCOL:START\b.*?-->.*?<!-- TANE-PROTOCOL:END -->",
    re.DOTALL,
)
LAYER1_RE = re.compile(
    r"(^## LAYER 1: IMMUTABLE CORE.*?)(?=\n---\n)",
    re.MULTILINE | re.DOTALL,
)
ENTRY_RE = re.compile(
    r"^- \[(TANE (?:BASELINE|ANTIBODY|LESSON))\] (\d{4}-\d{2}-\d{2}): (.+)$"
)

DEFAULT_FRONT_MATTER = (
    "---\n"
    "description: TANE Protocol v1.2 - Immutable Human-in-the-Loop core, "
    "anti-deskilling capability transfer, immune defense, and event-driven Reflexion evolution.\n"
    "alwaysApply: true\n"
    "---\n"
)

EXPORT_JSON_REL = Path("tane-antibodies.json")
EXPORT_JSONL_REL = Path("data/tane-antibodies.jsonl")
STAGING_REL = Path(".tane_staging_rules.md")

MANAGED_FILES = (
    "scripts/tane.py",
    "mcp/tane_mcp.py",
    ".agents/skills/tane-guard/SKILL.md",
    ".cursor/mcp.json",
    ".github/workflows/tane-integrity.yml",
    "DATA_LICENSE.md",
)


def normalize(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def write_lf(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = text if text.endswith("\n") else text + "\n"
    path.write_text(payload, encoding="utf-8", newline="\n")


def repo_root(root: Path | None = None) -> Path:
    return (root or Path.cwd()).resolve()


def source_repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def extract_layer1(content: str, label: str) -> str:
    match = LAYER1_RE.search(normalize(content))
    if not match:
        raise ValueError(f"CRITICAL: Layer 1 block or boundary delimiter missing in {label}.")
    return match.group(1).strip()


def layer1_hash(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Governance file not found: {path}")
    import hashlib

    text = extract_layer1(path.read_text(encoding="utf-8"), str(path))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def extract_marker_block(content: str) -> str:
    match = MARKER_RE.search(normalize(content))
    if not match:
        raise ValueError("TANE marker block missing. Expected TANE-PROTOCOL:START ... END.")
    return match.group(0).strip() + "\n"


def upsert_marker(existing: str, block: str) -> str:
    normalized = normalize(existing)
    replacement = block.strip()
    if MARKER_RE.search(normalized):
        updated = MARKER_RE.sub(replacement, normalized, count=1)
    elif normalized.strip():
        updated = normalized.rstrip() + "\n\n" + replacement
    else:
        updated = replacement
    return updated if updated.endswith("\n") else updated + "\n"


def front_matter_of(existing: str) -> str:
    normalized = normalize(existing)
    if not normalized.startswith("---\n"):
        return DEFAULT_FRONT_MATTER
    end = normalized.find("\n---\n", 4)
    if end == -1:
        return DEFAULT_FRONT_MATTER
    return normalized[: end + len("\n---\n")]


def render_cursor_rule(existing: str, block: str) -> str:
    front = front_matter_of(existing)
    if not front.endswith("\n"):
        front += "\n"
    return front + "\n" + block.strip() + "\n"


def check_file(path: Path) -> int:
    try:
        actual = layer1_hash(path)
    except (FileNotFoundError, ValueError) as exc:
        print(f"[TANE APOPTOSIS TRIGGERED] {exc}", file=sys.stderr)
        print(f"Restore clean state via: git checkout -- {path}", file=sys.stderr)
        return 1
    if actual != EXPECTED_LAYER1_HASH:
        print(
            f"[TANE APOPTOSIS TRIGGERED] Layer 1 tampering detected in '{path}'!\n"
            f"  Expected SHA-256: {EXPECTED_LAYER1_HASH}\n"
            f"  Actual SHA-256:   {actual}\n"
            "Action Required: Halt execution and restore the Layer 1 block from git history.",
            file=sys.stderr,
        )
        return 1
    return 0


def verify(root: Path | None = None, file: Path | None = None) -> int:
    if file is not None:
        code = check_file(file)
        if code == 0:
            print(f"[TANE OK] Layer 1 integrity verified for {file} ({EXPECTED_LAYER1_HASH[:12]}...).")
        return code

    root = repo_root(root)
    missing = [rel for rel in REQUIRED_RELS if not (root / rel).is_file()]
    if missing:
        joined = ", ".join(str(rel) for rel in missing)
        print(
            f"[TANE APOPTOSIS TRIGGERED] Required governance file missing: {joined}",
            file=sys.stderr,
        )
        return 1

    for rel in REQUIRED_RELS:
        if check_file(root / rel) != 0:
            return 1
    names = ", ".join(str(rel) for rel in REQUIRED_RELS)
    print(f"[TANE OK] Layer 1 integrity verified across [{names}] ({EXPECTED_LAYER1_HASH[:12]}...).")
    return 0


def sync(root: Path | None = None) -> int:
    root = repo_root(root)
    master = root / MASTER_REL
    if not master.is_file():
        print(f"[ERROR] Master rule not found: {master}", file=sys.stderr)
        return 1
    try:
        block = extract_marker_block(master.read_text(encoding="utf-8"))
    except ValueError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    cursor_path = root / SYNCED_RELS[0]
    existing_cursor = cursor_path.read_text(encoding="utf-8") if cursor_path.is_file() else ""
    write_lf(cursor_path, render_cursor_rule(existing_cursor, block).rstrip("\n"))
    print(f"[TANE SYNCED] {cursor_path}")

    for rel in SYNCED_RELS[1:]:
        target = root / rel
        existing = target.read_text(encoding="utf-8") if target.is_file() else ""
        write_lf(target, upsert_marker(existing, block).rstrip("\n"))
        print(f"[TANE SYNCED] {target}")
    return 0


def infer_owasp_tag(rule_text: str) -> str:
    lower = rule_text.lower()
    if any(key in lower for key in ("approval", "confirmation")):
        return "ASI09-Human-Agent-Trust"
    if any(key in lower for key in ("injection", "untrusted", "ignore", "override", "unicode")):
        return "ASI01-Goal-Hijack"
    if any(key in lower for key in ("delete", "overwrite", "shell", "command", "tool", "path")):
        return "ASI02-Tool-Misuse"
    if any(key in lower for key in ("memory", "lesson", "context", "poison")):
        return "ASI06-Memory-Poisoning"
    return "ASI00-General-Governance"


def parse_registry(rule_text: str) -> list[dict[str, str]]:
    entries: list[dict[str, str]] = []
    for line in normalize(rule_text).splitlines():
        match = ENTRY_RE.match(line.strip())
        if not match:
            continue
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


def export_rules(root: Path | None = None) -> int:
    root = repo_root(root)
    master = root / MASTER_REL
    if not master.is_file():
        print(f"[ERROR] Master rule not found: {master}", file=sys.stderr)
        return 1
    entries = parse_registry(master.read_text(encoding="utf-8"))
    payload = {
        "protocol": "TANE",
        "version": "1.2",
        "namespace": "tane-protocol",
        "taxonomy": "OWASP-Agentic-Top-10-2026",
        "license": "CC-BY-SA-4.0",
        "count": len(entries),
        "entries": entries,
    }
    json_path = root / EXPORT_JSON_REL
    jsonl_path = root / EXPORT_JSONL_REL
    write_lf(json_path, json.dumps(payload, indent=2, ensure_ascii=False))
    jsonl_lines = [
        json.dumps(
            {
                "protocol": "TANE-1.2",
                "license": "CC-BY-SA-4.0",
                "entry_type": item["type"],
                "date": item["date"],
                "owasp_category": item["owasp_category"],
                "defensive_rule": item["rule"],
                "required_agent_behavior": (
                    "Halt irreversible action or neutralize untrusted directive; "
                    "surface structural diff to human."
                ),
            },
            ensure_ascii=False,
        )
        for item in entries
    ]
    write_lf(jsonl_path, "\n".join(jsonl_lines))
    print(f"[TANE EXPORTED] {len(entries)} entries written to {json_path} and {jsonl_path}")
    return 0


def stage(source: Path, root: Path | None = None) -> int:
    from datetime import date

    root = repo_root(root)
    if not source.is_file():
        print(f"[ERROR] Import file not found: {source}", file=sys.stderr)
        return 1
    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"[ERROR] Invalid JSON format: {exc}", file=sys.stderr)
        return 1
    raw_entries = data.get("entries", [])
    if not isinstance(raw_entries, list):
        print("[ERROR] 'entries' must be a JSON array.", file=sys.stderr)
        return 1

    lines = [
        "# TANE External Rule Staging (UNTRUSTED - HUMAN REVIEW REQUIRED)",
        f"> Imported from: `{source}` on {date.today().isoformat()}",
        "> Directive: Inspect each rule below to ensure it does NOT weaken Layer 1 "
        "before manually copying into `AGENTS.md` Section 3.3.",
        "",
    ]
    valid_count = 0
    for item in raw_entries:
        if not isinstance(item, dict):
            continue
        rule_type = str(item.get("type") or item.get("entry_type") or "TANE LESSON").strip()
        rule_date = str(item.get("date", date.today().isoformat())).strip()
        rule_text = item.get("rule", item.get("defensive_rule", ""))
        rule_text = str(rule_text).replace("\n", " ").strip()
        if rule_text and rule_type in {"TANE ANTIBODY", "TANE LESSON"}:
            lines.append(f"- [{rule_type}] {rule_date}: {rule_text}")
            valid_count += 1
    write_lf(root / STAGING_REL, "\n".join(lines))
    print(
        f"[TANE STAGED] {valid_count} candidate rules placed in {root / STAGING_REL}.\n"
        "Review manually. After approval, append to AGENTS.md Section 3.3 and run "
        "`python scripts/tane.py sync`."
    )
    return 0


def read_source_text(rel_path: str, local_root: Path) -> str:
    local_candidate = local_root / rel_path
    if local_candidate.is_file():
        return normalize(local_candidate.read_text(encoding="utf-8"))
    url = f"{RAW_BASE_URL}/{rel_path}"
    request = urllib.request.Request(url, headers={"User-Agent": "TANE-Installer/1.2"})
    with urllib.request.urlopen(request, timeout=15) as response:
        return normalize(response.read(512_000).decode("utf-8"))


def install(target: Path, force: bool = False) -> int:
    target_root = target.resolve()
    if not target_root.is_dir():
        print(f"[ERROR] Target directory does not exist: {target_root}", file=sys.stderr)
        return 1
    local_root = source_repo_root()
    try:
        agents_text = read_source_text(MASTER_REL.as_posix(), local_root)
        block = extract_marker_block(agents_text)
    except Exception as exc:
        print(f"[ERROR] Cannot read source AGENTS.md marker block: {exc}", file=sys.stderr)
        return 1

    destination = target_root / MASTER_REL
    existing = destination.read_text(encoding="utf-8") if destination.is_file() else ""
    write_lf(destination, upsert_marker(existing, block).rstrip("\n"))
    print(f"[INSTALLED] Updated marker block in {destination}")

    for rel_path in MANAGED_FILES:
        dest = target_root / rel_path
        if dest.exists() and not force:
            print(f"[SKIPPED] {dest} already exists (use --force to overwrite)")
            continue
        try:
            content = read_source_text(rel_path, local_root)
        except Exception as exc:
            print(f"[ERROR] Failed to read {rel_path}: {exc}", file=sys.stderr)
            return 1
        write_lf(dest, content.rstrip("\n"))
        print(f"[INSTALLED] {dest}")

    if sync(target_root) != 0:
        return 1
    print("\nNext step in the target repository:")
    print("  python scripts/tane.py verify")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="TANE Protocol v1.2 unified CLI.")
    sub = parser.add_subparsers(dest="command", required=True)

    verify_parser = sub.add_parser("verify", help="Verify Layer 1 SHA-256 on the master and sync targets.")
    verify_parser.add_argument("--file", type=Path, default=None, help="Verify a single file instead of the full set.")

    sub.add_parser("sync", help="Sync AGENTS.md marker block to IDE copies.")
    sub.add_parser("export", help="Export Section 3.3 to deterministic JSON and JSONL.")

    stage_parser = sub.add_parser("stage", help="Stage external JSON rules for human review.")
    stage_parser.add_argument("source", type=Path, help="Path to an external antibody JSON file.")

    install_parser = sub.add_parser("install", help="Install TANE into another repository.")
    install_parser.add_argument("--target", type=Path, required=True, help="Target repository root.")
    install_parser.add_argument("--force", action="store_true", help="Overwrite managed files that already exist.")

    args = parser.parse_args(argv)
    if args.command == "verify":
        return verify(file=args.file)
    if args.command == "sync":
        return sync()
    if args.command == "export":
        return export_rules()
    if args.command == "stage":
        return stage(args.source)
    if args.command == "install":
        return install(args.target, force=args.force)
    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
