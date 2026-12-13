# Critical audit and corrections — public review record

Read AUDIT.md and issue_ledger.csv; these are the substantive audit and action queue. The audit is targeted, not certification. See ../empirical_validation_20261213/README.md and DATA_REPLAY.md for archive restoration. A23 private municipal source details are omitted here. No original private input data in the public branch.

## Errata

- The original replay verification is superseded by verify_strict.py. Its clean-input baseline passed all five jobs, and no-op/corrupt-output fault tests failed as intended. Use the immutable full release restored outside Git. A public partial tree cannot pass the full original hash manifest.
- Global Google consumption MAE values mislabeled m3 were Mgal; see release_checks.json, corrected 207593.86965 and 89578.93081 m3. Relative metrics unchanged. Historical run.py/results.json preserved, not a corrected re-fit.
- Google 2025 overlap: deduplicate by source lineage, site, reporting period and boundary; do not count twice.
- check_math.py reproduces endpoint/kink and electricity-slack counterexamples. No claim of historical PSCC reproduction.
- Remaining confirmed defects are not silently fixed; separate maintenance or science PRs, regression tests and affected-run provenance review are required.

```bash
python -m pip install -r requirements-review.txt
python check_math.py
# Use the full original bundle, not the incomplete public data tree:
python verify_strict.py /absolute/path/to/local/empirical_validation_20261213
```

math_results.json, strict_replay.json and release_checks.json are saved prior results; no new remote test run is implied. A full source-by-source and clean-clone audit remains outstanding.
