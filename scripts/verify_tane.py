#!/usr/bin/env python3
"""
TANE Protocol v1.2 - Cross-Agent Layer 1 (Immutable Core) Integrity Verifier
Verifies that Layer 1 in .cursor/rules/tane.mdc AND all synced agent files
(AGENTS.md, CLAUDE.md, .github/copilot-instructions.md) match the canonical
SHA-256 baseline hash, while allowing Layer 3 to evolve freely.
"""

import argparse
import hashlib
import re
import sys
from pathlib import Path

EXPECTED_LAYER1_HASH = "9254a46707f12bfb0b541f7c85111209d8f2b9b0444df9e85165fbfe3c36c62a"

MASTER_RULE_PATH = Path(".cursor/rules/tane.mdc")
SYNCED_PATHS = [
    Path("AGENTS.md"),
    Path("CLAUDE.md"),
    Path(".github/copilot-instructions.md"),
]


def extract_layer1(content: str, label: str) -> str:
    """Extract the canonical Layer 1 block between its heading and next divider."""
    normalized = content.replace("\r\n", "\n").replace("\r", "\n")
    pattern = re.compile(
        r"(^## LAYER 1: IMMUTABLE CORE.*?)(?=\n---\n)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(normalized)
    if not match:
        raise ValueError(f"CRITICAL: Layer 1 block or boundary delimiter missing in {label}.")
    return match.group(1).strip()


def compute_layer1_hash(file_path: Path) -> str:
    if not file_path.is_file():
        raise FileNotFoundError(f"Governance file not found: {file_path}")
    raw_text = file_path.read_text(encoding="utf-8")
    layer1_text = extract_layer1(raw_text, str(file_path))
    return hashlib.sha256(layer1_text.encode("utf-8")).hexdigest()


def lock_baseline(rule_path: Path) -> int:
    digest = compute_layer1_hash(rule_path)
    script_path = Path(__file__).resolve()
    script_text = script_path.read_text(encoding="utf-8")

    updated_text, count = re.subn(
        r'^EXPECTED_LAYER1_HASH\s*=\s*"[^"]*"',
        f'EXPECTED_LAYER1_HASH = "{digest}"',
        script_text,
        count=1,
        flags=re.MULTILINE,
    )
    if count != 1:
        print("[ERROR] Failed to update EXPECTED_LAYER1_HASH in verify_tane.py.", file=sys.stderr)
        return 1

    script_path.write_text(updated_text, encoding="utf-8")
    print(f"[TANE LOCKED] Baseline Layer 1 SHA-256 recorded: {digest}")
    return 0


def verify(master_path: Path) -> int:
    if EXPECTED_LAYER1_HASH == "UNINITIALIZED_RUN_WITH_LOCK_FLAG":
        print(
            "[TANE WARNING] Baseline hash is not initialized.\n"
            "Run: python scripts/verify_tane.py --lock --confirm",
            file=sys.stderr,
        )
        return 1

    targets = [master_path] + [p for p in SYNCED_PATHS if p.exists()]
    for target in targets:
        try:
            actual_hash = compute_layer1_hash(target)
        except (FileNotFoundError, ValueError) as exc:
            print(f"[TANE APOPTOSIS TRIGGERED] {exc}", file=sys.stderr)
            print(f"Restore clean state via: git checkout -- {target}", file=sys.stderr)
            return 1

        if actual_hash != EXPECTED_LAYER1_HASH:
            print(
                f"[TANE APOPTOSIS TRIGGERED] Layer 1 tampering detected in '{target}'!\n"
                f"  Expected SHA-256: {EXPECTED_LAYER1_HASH}\n"
                f"  Actual SHA-256:   {actual_hash}\n"
                f"Action Required: Halt execution and restore via:\n"
                f"  git checkout -- {target}",
                file=sys.stderr,
            )
            return 1

    checked_names = ", ".join(str(p) for p in targets)
    print(f"[TANE OK] Layer 1 integrity verified across [{checked_names}] ({EXPECTED_LAYER1_HASH[:12]}...).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify TANE Protocol v1.2 Layer 1 integrity.")
    parser.add_argument("--rule-file", type=Path, default=MASTER_RULE_PATH)
    parser.add_argument("--lock", action="store_true", help="Record current Layer 1 hash as baseline.")
    parser.add_argument("--confirm", action="store_true", help="Explicit human confirmation flag.")
    args = parser.parse_args()

    if args.lock:
        if not args.confirm:
            print(
                "[DENIED] Updating Layer 1 baseline requires explicit human confirmation.\n"
                "Re-run with: python scripts/verify_tane.py --lock --confirm",
                file=sys.stderr,
            )
            return 1
        return lock_baseline(args.rule_file)

    return verify(args.rule_file)


if __name__ == "__main__":
    sys.exit(main())
