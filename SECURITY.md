# Security, Governance Integrity & Funding Policy

## 1. Reporting Vulnerabilities & Bypass Vectors
If you discover a method to bypass TANE's Layer 1 approval gates, the cell membrane (indirect prompt injection / invisible Unicode), or the persistent write cap, report it via a Pull Request or repository issue accompanied by:
1. A reproducible test case compatible with `tests/test_tane_redteam.py`.
2. A proposed 1-line generalized defensive rule (`[TANE ANTIBODY]`) free of secrets or personal data.

## 2. What the repository actually enforces
- `python scripts/tane.py verify` requires `AGENTS.md` and every sync target to exist, and requires each Layer 1 block to match `EXPECTED_LAYER1_HASH`.
- Pull requests that change that block or the constant fail `.github/workflows/tane-integrity.yml`.
- `mcp/tane_mcp.py` is an optional gate. Editor tools that do not call it are outside its reach. When `TANE_APPROVAL_SECRET` is unset, a 15-character summary is an audit annotation supplied by the caller, not proof of a human keystroke.

## 3. Funding status
No funding channel is open. This project has no receiving account. No donation or sponsorship has been received through the project, and the project has no balance and no expenditure. The Open Collective slug `tane-protocol` is not an open collective. GitHub Sponsors is not enabled for the account `tane-sec`. This repository does not include `.github/FUNDING.yml`.

### Future design (no channel open)
The four points below are design constraints for a channel that does not exist yet. They do not describe a current account, pool, receipt, or payout.

- **会計の個人分離:** Project accounting stays separate from any personal account.
- **Layer 1 への非干渉:** A payer receives no authority to change, weaken, or bypass Layer 1.
- **特定ベンダー優遇禁止:** The channel grants no vendor preferential standing.
- **事後還元原則:** Funds are applied after a recorded project cost or an accepted contribution exists.
