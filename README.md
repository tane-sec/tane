# TANE Protocol (`tane-protocol`)

[![tane-mcp MCP server – quality and maintenance score on Glama](https://glama.ai/mcp/servers/tane-sec/tane/badges/score.svg)](https://glama.ai/mcp/servers/tane-sec/tane)

**TANE** (種 / Seed) is a zero-dependency kernel, an optional MCP server, and an event-driven lesson record for AI coding agents.

The stated purpose is coexistence and mutual benefit between humans and AI. The means are a small seed another repository can copy, and a lesson a person approves before it is appended. The working method is first-principles engineering: this README describes the code in the repository.

`tane_read_untrusted` and `python scripts/tane.py scan` strip invisible Unicode and flag indirect prompt-injection patterns. `tane_safe_write` does not run that scan. Screening a page, message, CSV, or diff before a write is a separate `tane_read_untrusted` call. A new file is written while `.tane_audit.jsonl` contains fewer than five records whose status is `WRITTEN`. A missing, short, or non-matching `human_decision_summary` does not reject that call, including when `TANE_APPROVAL_SECRET` is set. Overwriting an existing file, or writing when that count is already 5 or more, is rejected unless `human_decision_summary` equals `TANE_APPROVAL_SECRET` when that variable is set, or is at least 15 characters when it is unset. `SECURITY.md` section 2 states the same boundary: the MCP server is optional, editor tools that never call it are outside it, and a 15-character summary is caller-supplied text, not proof of a human keystroke. A protected path such as `AGENTS.md` is rejected even when that summary is present. `tane_safe_delete` has no approval argument and always rejects the call. A person deletes the file manually. `llms.txt` is a short map of these facts.

`AGENTS.md` is the protocol text. `python scripts/tane.py verify` hashes only its Layer 1 block. The same hash must match in `.cursor/rules/tane.mdc`, `CLAUDE.md`, and `.github/copilot-instructions.md`. `CLAUDE.md` and `.github/copilot-instructions.md` mirror the full marker block. `.cursor/rules/tane.mdc` is an always-on Layer 1–2 projection. The antibody registry stays in `AGENTS.md` Section 3.3. The protocol text is aligned with **AAIF** (`AGENTS.md` / `SKILL.md` / `MCP` / `A2A`) and **OWASP Top 10 for Agentic Applications (`ASI01`–`ASI10`)**.

Requires Python 3.10 or newer.

## Design charter

These are the project's design aims. A sentence here does not add a control the code does not implement.

- **Purpose.** Coexistence and mutual benefit between humans and AI.
- **Means.** Sow a small seed with `python scripts/tane.py install`. Append a Section 3.3 lesson only after a person approves that line. `tane_safe_write` cannot write `AGENTS.md`.
- **Method.** First-principles engineering: name the behavior the code has, including its limits.
- **Not tied to one AI product.** The marker is projected to Cursor, Claude, and Copilot files. `scripts/tane.py` and `mcp/tane_mcp.py` use the Python standard library only and do not call a model vendor.
- **Six design aims.**
  1. **目的達成性 (goal fit).** `verify`, `sync`, `export`, `stage`, `install`, `scan`, `consult`, `snippet`, and the three MCP tools each do the job described in this README.
  2. **播種性 (sowability).** `install` copies the CLI, MCP server, skill, integrity workflow, `LICENSE`, and `DATA_LICENSE.md` into another repository, merges `tane-mcp` into an existing `.cursor/mcp.json`, then runs `sync` and `export`.
  3. **生存性 (survivability).** `verify` fails when Layer 1 or a synced copy is missing or the hash differs. The active ruleset `protect-main` blocks deletion of `main`, blocks non-fast-forward pushes, requires a pull request, and requires the `verify-tane` check.
  4. **複数の果実 (several fruits).** Accident containment is the optional MCP gate plus `scan`. The audit fruit is the hash-chained `.tane_audit.jsonl` written by MCP tool calls. The short-text fruit is `llms.txt` and the compact `.cursor/rules/tane.mdc`, which carry less protocol text than the full `AGENTS.md`. This repository does not measure token counts.
  5. **軽量性 (lightness).** Python 3.10 or newer and the standard library. `verify` and the MCP server install no third-party package.
  6. **改善性 (improvability).** An approved one-line lesson is appended by a person to `AGENTS.md` Section 3.3, then `python scripts/tane.py sync` refreshes the projections.

---

## Why TANE?

- **Locked Core (Layer 1):** `python scripts/tane.py verify` checks one SHA-256 across `AGENTS.md`, `.cursor/rules/tane.mdc`, `CLAUDE.md`, and `.github/copilot-instructions.md`. A missing copy is a failure. Pull requests that change the Layer 1 block or `EXPECTED_LAYER1_HASH` fail CI.
- **Physical Gate (Layer 2):** `tane_read_untrusted` in `mcp/tane_mcp.py` (Python standard library only) strips invisible Unicode and scans indirect prompt injection. `tane_safe_write` counts `WRITTEN` records in `.tane_audit.jsonl` and continues the hash chain across process restarts. It does not scan the text it writes.
- **Human-Approved Lessons (Layer 3):** `.agents/skills/tane-guard/SKILL.md` stays idle during routine work. New rules are appended to `AGENTS.md` Section 3.3 only after an explicit human yes, then `python scripts/tane.py sync`.
- **Portable Export (Layer 4):** `python scripts/tane.py export` writes `tane-antibodies.json` and `data/tane-antibodies.jsonl` with no timestamp, so unchanged rules produce an empty diff.

---

## Quick Start

### 1. Use as a GitHub Template

```bash
git clone https://github.com/tane-sec/tane.git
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

- `tane_read_untrusted` — strips invisible Unicode and flags injection text. The body stays observational data, including when a pattern matches.
- `tane_safe_write` — does not scan that body. It rejects protected paths even when `human_decision_summary` is set. A new file is written while `WRITTEN` records are fewer than 5. A missing, short, or non-matching `human_decision_summary` does not reject that call, including when `TANE_APPROVAL_SECRET` is set. An overwrite, or a write once 5 or more `WRITTEN` records exist, requires `human_decision_summary` to equal `TANE_APPROVAL_SECRET` when set, or to be at least 15 characters when unset.
- `tane_safe_delete` — takes no approval argument, always rejects the call, and leaves the file in place. A person deletes it manually.

The server anchors its workspace by walking parent directories until it finds `AGENTS.md` or `.git`.

### 4. Install into an existing repository

```bash
python scripts/tane.py install --target /path/to/your-repo
```

This updates the `AGENTS.md` marker block, copies the CLI, MCP server, skill, integrity workflow, `LICENSE`, and `DATA_LICENSE.md`, merges a `tane-mcp` entry into an existing `.cursor/mcp.json` without removing other servers, runs `sync`, and writes `tane-antibodies.json` plus `data/tane-antibodies.jsonl`. The copied workflow runs the unit tests and the sample pipeline only when `tests/` and `examples/` exist. In the target repository:

```bash
python scripts/tane.py verify
```

### 5. Scan, consult, and snippet

```bash
python scripts/tane.py scan path/to/untrusted.csv
python scripts/tane.py scan https://example.com/feed.csv
python scripts/tane.py consult "overwrite config file using another tool"
python scripts/tane.py snippet
```

`scan` exits `1` when it finds invisible Unicode or an indirect prompt-injection pattern, and tells you to treat the text under `AGENTS.md`. A clean target exits `0`. `consult` prints matching `owasp_category` and `defensive_rule` lines from `data/tane-antibodies.jsonl` (or from `AGENTS.md` when that file is absent). `snippet` prints the Layer 1–2 reference block for pasting into another project or agent session.

### 6. Badge

```markdown
[![Protected by TANE Layer 1](https://img.shields.io/badge/Protected_by-TANE_Layer_1-2ea44f)](https://github.com/tane-sec/tane)
```

Official account: [x.com/tane_sec](https://x.com/tane_sec)

Vulnerability reports and the funding status are in `SECURITY.md`.

### 7. Ruleset `protect-main`

`protect-main` is already active on `main`. Its current rules are:

- Deletion of `main` is blocked.
- Non-fast-forward pushes are blocked.
- A pull request is required. The required approving review count is 0. Allowed merge methods are merge, squash, and rebase.
- The status check context `verify-tane` is required. The ruleset does not require the head branch to be up to date with `main` (`strict_required_status_checks_policy` is false).
- `bypass_actors` is empty.

`.github/workflows/tane-integrity.yml` runs the `verify-tane` job on pushes to `main` and on pull requests targeting `main`. The step that compares the Layer 1 text and `EXPECTED_LAYER1_HASH` with `origin/main` runs only on pull requests.

---

## Repository Structure

```text
.
├── AGENTS.md                              # Canonical 4-layer protocol
├── CLAUDE.md                              # Synced projection
├── DATA_LICENSE.md                        # CC BY-SA 4.0 for rules, skills, datasets
├── LICENSE                                # MIT for executable code
├── llms.txt                               # Short index for agents and crawlers
├── tane-antibodies.json                   # Deterministic CC BY-SA export
├── data/tane-antibodies.jsonl             # Deterministic JSONL export
├── .cursor/rules/tane.mdc                 # Always-on Layer 1–2 projection plus Cursor front matter
├── .cursor/mcp.json                       # stdio MCP launch config
├── .github/copilot-instructions.md        # Synced projection
├── .github/workflows/tane-integrity.yml   # verify, clean sync/export, PR hash guard, tests
├── .github/pull_request_template.md
├── .agents/skills/tane-guard/SKILL.md
├── mcp/tane_mcp.py
├── scripts/tane.py                        # verify, sync, export, stage, install, scan, consult, snippet
├── examples/safe_fetch_pipeline.py
└── tests/test_tane_redteam.py
```

---

## Antibody dataset

The committed exports are `tane-antibodies.json` and `data/tane-antibodies.jsonl` (CC BY-SA 4.0). The same records are published for evaluation and benchmarks at <https://huggingface.co/datasets/tane-sec/tane-antibodies>. Loading them with the Hugging Face `datasets` package is optional and is not part of TANE's zero-dependency runtime:

```python
from datasets import load_dataset
ds = load_dataset("tane-sec/tane-antibodies", split="train")
```

---

## Licenses

- **MIT** (`LICENSE`): code under `scripts/`, `mcp/`, `examples/`, `tests/`, and `.github/` automation.
- **CC BY-SA 4.0** (`DATA_LICENSE.md`): `AGENTS.md` and its synced copies, the skill, and the antibody datasets (`tane-antibodies.json`, `data/`).
