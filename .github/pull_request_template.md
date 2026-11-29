## Summary

<!-- What changed, and why. -->

## TANE checklist

- [ ] Layer 1 in `AGENTS.md` is unchanged, and `EXPECTED_LAYER1_HASH` in `scripts/tane.py` is unchanged.
- [ ] Behavior changes include a reproducible test in `tests/test_tane_redteam.py`.
- [ ] New `[TANE ANTIBODY]` or `[TANE LESSON]` lines were appended only to `AGENTS.md` Section 3.3, and `python scripts/tane.py export` refreshed the dataset with the matching OWASP tag.
- [ ] `python scripts/tane.py verify`, `python scripts/tane.py sync`, and `python scripts/tane.py export` leave `git diff` empty.

## Test plan

- [ ] `python -m unittest discover -s tests -v`
- [ ] `python examples/safe_fetch_pipeline.py --sample`
