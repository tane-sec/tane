# TANE Protocol (`tane-protocol`)

**TANE** (種 / Seed) is a zero-dependency constitutional kernel, physical MCP execution gate, and event-driven immune layer for autonomous AI coding agents.

It separates **what must never change** (human primacy, reversibility, and explicit approval gates) from **what should continuously improve** (acquired defensive rules and operational lessons), aligned with **AAIF** (`AGENTS.md` / `SKILL.md` / `MCP` / `A2A`) and **OWASP Top 10 for Agentic Applications (`ASI01`–`ASI10`)**.

---

## Why TANE?

- **Cryptographically Locked Core (Layer 1):** `scripts/verify_tane.py` enforces SHA-256 integrity of Layer 1 across `.cursor/rules/tane.mdc`, `AGENTS.md`, `CLAUDE.md`, and `.github/copilot-instructions.md` via local Git `pre-commit` hooks and GitHub Actions CI.
- **Zero-Dependency Physical Gate (Layer 2):** `mcp/tane_mcp.py` (Python standard library only) enforces an anti-illusion decision gate before file overwrites/deletions, strips invisible Unicode/Bidi obfuscation (`ASI01`), caps cumulative session writes (`ASI02`), and writes a SHA-256 hash-chained audit log (`.tane_audit.jsonl`, `MCP08`).
- **Human-Approved Reflexion & Antibodies (Layer 3):** `.agents/skills/tane-guard/SKILL.md` stays idle during routine work and activates only on errors, human corrections, or blocked injections—proposing 1-line rules appended only after explicit human approval.
- **Portable Ecosystem Interoperability (Layer 4):** `scripts/exchange_tane.py` exports Layer 3 rules into OWASP-tagged JSON (`tane-antibodies.json`) and stages external community rules in quarantine for manual review.

---

## Quick Start

### 1. Use as a GitHub Template
Click **Use this template** on GitHub to create a new repository with TANE guardrails pre-installed, or clone directly:

```bash
git clone https://github.com/tane-protocol/tane.git
cd tane
python scripts/verify_tane.py
```

### 2. Run Verification & Starter Pipeline
```bash
# Verify Layer 1 SHA-256 integrity across all agent configs
python scripts/verify_tane.py

# Run the 7-test automated red-team suite
python -m unittest discover -s tests -v

# Run the safe external fetch starter pipeline (offline demo)
python examples/safe_fetch_pipeline.py --sample
```

### 3. Enable the Physical MCP Gate
`.cursor/mcp.json` is pre-configured to launch `python mcp/tane_mcp.py` over stdio with zero external packages. Reload MCP tools in your editor to expose:
- `tane_read_untrusted`: Strips invisible Unicode deception and scans external URLs/files for indirect prompt injection.
- `tane_safe_write`: Requires explicit structural diff approval before overwriting existing files or exceeding session write limits.
- `tane_safe_delete`: Halts physical deletion and defers to human action.

### 4. Drop-In Installation for Existing Projects
Add TANE guardrails non-destructively to an existing repository (appends the TANE kernel block to `AGENTS.md` without overwriting your existing rules):

```bash
python scripts/install_tane.py --target /path/to/your-repo
```

### 5. Ecosystem Badge & Transparent Sponsorship
If your repository uses TANE, you can display the verification badge in your `README.md`:

```markdown
[![Protected by TANE Layer 1](https://img.shields.io/badge/Protected_by-TANE_Layer_1-2ea44f)](https://github.com/tane-protocol/tane)
```

For vulnerability bounty rules and transparent Open Collective funding allocation, see `SECURITY.md`.

---

## Repository Structure

```text
.
├── AGENTS.md                           # AAIF lightweight constitutional kernel (auto-synced)
├── CLAUDE.md                           # Claude Code governance sync target
├── .github/
│   ├── copilot-instructions.md         # GitHub Copilot governance sync target
│   └── workflows/tane-integrity.yml    # CI gate blocking Layer 1 tampering on PRs
├── .cursor/
│   ├── mcp.json                        # Zero-dependency stdio MCP configuration
│   └── rules/tane.mdc                  # Master 4-layer TANE specification & Layer 3 registry
├── .agents/skills/tane-guard/SKILL.md  # AAIF progressive-disclosure immune skill
├── mcp/tane_mcp.py                     # Physical MCP gate & hash-chained JSONL audit logger
├── scripts/
│   ├── verify_tane.py                  # Cross-file Layer 1 SHA-256 verifier
│   ├── sync_tane.py                    # Multi-agent governance synchronizer
│   └── exchange_tane.py                # OWASP-tagged JSON exporter & quarantine importer
├── examples/safe_fetch_pipeline.py     # Starter template for safe external data ingestion
├── tests/test_tane_redteam.py          # Automated 7-case red-team & audit test suite
├── tane-antibodies.json                # Portable CC BY-SA 4.0 antibody & lesson dataset
├── CONTRIBUTING.md                     # Open-edge / immutable-core contribution rules
└── LICENSE                             # Dual license (MIT for code, CC BY-SA 4.0 for rules)
```

---

## Dual License Architecture

- **MIT License:** Applies to executable code in `scripts/`, `mcp/`, `examples/`, `tests/`, and `.github/workflows/`.
- **CC BY-SA 4.0:** Applies to protocol specifications, agent skills, and evolved rule registries in `.cursor/rules/tane.mdc`, `.agents/skills/`, `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `tane-antibodies.json`, and documentation.

See `LICENSE` and `CONTRIBUTING.md` for details.
