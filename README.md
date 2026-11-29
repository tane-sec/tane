# TANE Protocol (`tane-protocol`)

**TANE** (種 / Seed) is a zero-dependency constitutional kernel, physical MCP execution gate, and event-driven immune layer for autonomous AI coding agents.

It separates **what must never change** (human primacy, reversibility, and explicit approval gates) from **what should continuously improve** (acquired defensive rules and operational lessons), aligned with **AAIF** (`AGENTS.md` / `SKILL.md` / `MCP` / `A2A`) and **OWASP Top 10 for Agentic Applications (`ASI01`–`ASI10`)**.

`AGENTS.md` is the single source of truth. IDE copies are projections of its marker block.

---

## Why TANE?

- **Locked Core (Layer 1):** `python scripts/tane.py verify` checks one SHA-256 across `AGENTS.md`, `.cursor/rules/tane.mdc`, `CLAUDE.md`, and `.github/copilot-instructions.md`. A missing copy is a failure. Pull requests that change the Layer 1 block or `EXPECTED_LAYER1_HASH` fail CI.
- **Physical Gate (Layer 2):** `mcp/tane_mcp.py` (Python standard library only) strips invisible Unicode, scans indirect prompt injection, counts `WRITTEN` records in `.tane_audit.jsonl`, and continues the hash chain across process restarts.
- **Human-Approved Lessons (Layer 3):** `.agents/skills/tane-guard/SKILL.md` stays idle during routine work. New rules are appended to `AGENTS.md` Section 3.3 only after an explicit human yes, then `python scripts/tane.py sync`.
- **Portable Export (Layer 4):** `python scripts/tane.py export` writes `tane-antibodies.json` and `data/tane-antibodies.jsonl` with no timestamp, so unchanged rules produce an empty diff.

---

## Quick Start

### 1. Use as a GitHub Template

```bash
git clone https://github.com/tane-protocol/tane.git
cd tane
python scripts/tane.py verify
```

### 2. Verify, sync, and run the starter checks

```bash
python scripts/tane.py verify
python scripts/tane.py sync
python scripts/tane.py export
python -m unittest discover -s tests -v
python examples/safe_fetch_pipeline.py --sample
```

### 3. Enable the physical MCP gate

`.cursor/mcp.json` launches `python mcp/tane_mcp.py` over stdio. Reload MCP tools to expose:

- `tane_read_untrusted` — strips invisible Unicode and flags injection text. The body stays observational data.
- `tane_safe_write` — blocks protected paths. Overwrites and writes past the persistent cap require a human summary of at least 15 characters, or the value of `TANE_APPROVAL_SECRET` when that variable is set.
- `tane_safe_delete` — does not delete. It stops and asks a human to act.

The server anchors its workspace by walking parent directories until it finds `AGENTS.md` or `.git`.

### 4. Install into an existing repository

```bash
python scripts/tane.py install --target /path/to/your-repo
```

This updates the `AGENTS.md` marker block, copies the CLI, MCP server, skill, Cursor MCP config, integrity workflow, and `DATA_LICENSE.md`, then runs `sync`. In the target repository:

```bash
python scripts/tane.py verify
```

### 5. Badge

```markdown
[![Protected by TANE Layer 1](https://img.shields.io/badge/Protected_by-TANE_Layer_1-2ea44f)](https://github.com/tane-protocol/tane)
```

Vulnerability reports and funding rules are in `SECURITY.md`.

---

## Repository Structure

```text
.
├── AGENTS.md                              # Canonical 4-layer protocol
├── CLAUDE.md                              # Synced projection
├── DATA_LICENSE.md                        # CC BY-SA 4.0 for rules, skills, datasets
├── LICENSE                                # MIT for executable code
├── llms.txt                               # Index pointing at AGENTS.md and README.md
├── tane-antibodies.json                   # Deterministic CC BY-SA export
├── data/tane-antibodies.jsonl             # Deterministic JSONL export
├── .cursor/rules/tane.mdc                 # Synced projection plus Cursor front matter
├── .cursor/mcp.json                       # stdio MCP launch config
├── .github/copilot-instructions.md        # Synced projection
├── .github/workflows/tane-integrity.yml   # verify, clean sync/export, PR hash guard, tests
├── .github/pull_request_template.md
├── .agents/skills/tane-guard/SKILL.md
├── mcp/tane_mcp.py
├── scripts/tane.py                        # verify, sync, export, stage, install
├── examples/safe_fetch_pipeline.py
└── tests/test_tane_redteam.py
```

---

## Licenses

- **MIT** (`LICENSE`): code under `scripts/`, `mcp/`, `examples/`, `tests/`, and `.github/workflows/`.
- **CC BY-SA 4.0** (`DATA_LICENSE.md`): `AGENTS.md` and its synced copies, the skill, and the antibody datasets.
