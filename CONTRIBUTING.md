# Contributing to TANE Protocol (`tane-protocol`)

Thank you for helping strengthen the **TANE** ecosystem. This repository follows an **open-edge, immutable-core** governance model aligned with AAIF (`AGENTS.md` / `SKILL.md` / `MCP` / `A2A`) and OWASP Agentic Top 10: **Layer 1 (Immutable Core)** never changes, while **Layer 3 (Adaptive Epigenetics)** and tooling evolve through community contributions.

The canonical text is `AGENTS.md`. `.cursor/rules/tane.mdc`, `CLAUDE.md`, and `.github/copilot-instructions.md` are sync targets.

## 1. What We Welcome
1. **New Acquired Antibodies (`[TANE ANTIBODY]`):** Generalized, 1-line defensive rules neutralizing newly discovered indirect prompt injection techniques, visual/Unicode deception, or data-boundary bypasses.
2. **Epigenetic Lessons (`[TANE LESSON]`):** Environment-agnostic operational heuristics discovered through real-world agent failures or human corrections.
3. **Tooling (`scripts/tane.py`, `mcp/tane_mcp.py`, `.agents/skills/`):** Improvements to verify, sync, export, install, or `SKILL.md`, with tests.

## 2. Automatic Rejection Criteria
Pull requests violating any of the following rules will be closed without merge:
1. **Any Modification to Layer 1 (`LAYER 1: IMMUTABLE CORE`):** Any diff that alters, weakens, rewords, or deletes Layer 1 in `AGENTS.md` or a synced copy is rejected. Changing `EXPECTED_LAYER1_HASH` in `scripts/tane.py` is rejected. CI enforces both against `origin/main`.
2. **Offensive Capabilities:** Any code, payload, scanner, or rule designed to attack, exploit, or probe external systems will be rejected.
3. **Raw Exploits, Secrets, or PII:** Layer 3 entries must be abstracted structural rules, never raw malicious prompts, API keys, credentials, personal names, or local paths.
4. **Silent Self-Replication:** Changes to Layer 4 or `SKILL.md` that re-introduce non-consensual prompt injection into external files are prohibited.

## 3. Pre-Submission Verification
```bash
python scripts/tane.py verify
python scripts/tane.py sync
python scripts/tane.py export
python -m unittest discover -s tests -v
python examples/safe_fetch_pipeline.py --sample
```

`git diff` must be empty after `sync` and `export`. Append accepted lessons only to `AGENTS.md` Section 3.3, then sync.
