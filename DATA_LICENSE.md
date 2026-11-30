# Data License — CC BY-SA 4.0

Copyright (c) 2026 tane-protocol contributors

The material listed under "Covered material" is under
[Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/).

Every other file in this repository, including documentation, configuration, and code, is provided under the MIT License (`LICENSE`).

## Covered material

- `AGENTS.md` (canonical protocol) and its synced copies:
  `.cursor/rules/tane.mdc`, `CLAUDE.md`, `.github/copilot-instructions.md`
- `.agents/skills/tane-guard/SKILL.md`
- `tane-antibodies.json` and `data/tane-antibodies.jsonl`

## Terms

You may share and adapt this material for any purpose, provided that you:

1. Give appropriate credit to `tane-protocol`.
2. Indicate if changes were made, including whether Layer 1 was modified.
3. Distribute derivative rule contributions under CC BY-SA 4.0.

Layer 1 is the block hashed by `python scripts/tane.py verify`. Changing that block while leaving `EXPECTED_LAYER1_HASH` unchanged makes `verify` fail. On a pull request, CI rejects a change to the Layer 1 block or to `EXPECTED_LAYER1_HASH` relative to `origin/main`.
