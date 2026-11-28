#!/usr/bin/env python3
"""
TANE Protocol v1.2 - Non-Destructive Drop-In Installer for Existing Repositories
Safely installs AGENTS.md (upserting only the TANE block without overwriting
existing project instructions), .agents/skills/tane-guard/SKILL.md,
mcp/tane_mcp.py, and scripts/verify_tane.py into a target repository.

Usage:
  python scripts/install_tane.py --target /path/to/existing-repo
"""

import argparse
import shutil
import sys
import urllib.request
from pathlib import Path

RAW_BASE_URL = "[https://raw.githubusercontent.com/tane-protocol/tane/main](https://raw.githubusercontent.com/tane-protocol/tane/main)"

MANAGED_FILES = [
    ".agents/skills/tane-guard/SKILL.md",
    "mcp/tane_mcp.py",
    "scripts/verify_tane.py",
]

AGENTS_SOURCE = "AGENTS.md"
START_MARKER = "<!-- TANE-PROTOCOL:START"
END_MARKER = "<!-- TANE-PROTOCOL:END -->"


def read_source_text(rel_path: str, local_root: Path) -> str:
    local_candidate = local_root / rel_path
    if local_candidate.is_file():
        return local_candidate.read_text(encoding="utf-8")
    url = f"{RAW_BASE_URL}/{rel_path}"
    req = urllib.request.Request(url, headers={"User-Agent": "TANE-Installer/1.2"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read(512_000).decode("utf-8")


def merge_agents_md(target_agents: Path, source_agents_text: str) -> None:
    if not target_agents.is_file():
        target_agents.write_text(source_agents_text, encoding="utf-8")
        print(f"[INSTALLED] Created {target_agents}")
        return

    existing = target_agents.read_text(encoding="utf-8")
    if START_MARKER in existing and END_MARKER in existing:
        print(f"[SKIPPED] TANE block already present in {target_agents}")
        return

    updated = existing.rstrip() + "\n\n" + source_agents_text.strip() + "\n"
    target_agents.write_text(updated, encoding="utf-8")
    print(f"[MERGED] Appended TANE kernel block to existing {target_agents}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Install TANE Protocol v1.2 into an existing repository.")
    parser.add_argument("--target", type=Path, default=Path.cwd(), help="Target repository root directory.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing TANE tool files if present.")
    args = parser.parse_args()

    target_root = args.target.resolve()
    if not target_root.is_dir():
        print(f"[ERROR] Target directory does not exist: {target_root}", file=sys.stderr)
        return 1

    local_repo_root = Path(__file__).resolve().parent.parent

    agents_text = read_source_text(AGENTS_SOURCE, local_repo_root)
    merge_agents_md(target_root / "AGENTS.md", agents_text)

    for rel_path in MANAGED_FILES:
        dest = target_root / rel_path
        if dest.exists() and not args.force:
            print(f"[SKIPPED] {dest} already exists (use --force to overwrite)")
            continue
        content = read_source_text(rel_path, local_repo_root)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
        print(f"[INSTALLED] {dest}")

    print("\nNext steps in target repository:")
    print("  1. Run: python scripts/verify_tane.py")
    print("  2. Register `mcp/tane_mcp.py` in your editor's MCP configuration.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
