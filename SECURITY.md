# Security, Governance Integrity & Funding Policy

## 1. Reporting Vulnerabilities & Bypass Vectors
If you discover a method to bypass TANE's Layer 1 approval gates, the cell membrane (indirect prompt injection / invisible Unicode), or the persistent write cap, report it via a Pull Request or repository issue accompanied by:
1. A reproducible test case compatible with `tests/test_tane_redteam.py`.
2. A proposed 1-line generalized defensive rule (`[TANE ANTIBODY]`) free of secrets or personal data.

## 2. What the repository actually enforces
- `python scripts/tane.py verify` requires `AGENTS.md` and every sync target to exist, and requires each Layer 1 block to match `EXPECTED_LAYER1_HASH`.
- Pull requests that change that block or the constant fail `.github/workflows/tane-integrity.yml`.
- `mcp/tane_mcp.py` is an optional gate. Editor tools that do not call it are outside its reach. When `TANE_APPROVAL_SECRET` is unset, a 15-character summary is an audit annotation supplied by the caller, not proof of a human keystroke.

## 3. Dual-Pool Transparent Funding Policy
`tane-protocol` accepts voluntary sponsorships via Open Collective (`tane-protocol`) to sustain long-term verification and ecosystem defense.
- **No Governance Influence:** Sponsorship grants zero authority to alter, weaken, or bypass Layer 1 (`IMMUTABLE CORE`).
- **Zero Personal Payout:** Maintainers receive no personal salary or cash withdrawals.
- **Dual Allocation:**
  1. **Infrastructure & Verification Pool:** Direct reimbursement of verifiable project expenses (domain registration, CI/testing compute, and model evaluation costs).
  2. **Ecosystem Antibody Bounty Pool:** Paid out to external contributors who submit reproducible bypass proofs and accepted `[TANE ANTIBODY]` rules, subject to available pool balance.
