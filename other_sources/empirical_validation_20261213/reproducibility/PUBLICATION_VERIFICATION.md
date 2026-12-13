# Verification during GitHub handoff — December 13, 2026

Verified original combined archive SHA-256 `9d4c02e84a089a497061dbd9df361786f151bb3b3adf6bb7da932287d1db3d95`. Extracted to a separate temporary directory. Ran three commands successfully, exit 0, Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0:

- `python other_sources/critical_audit_20261213/verify_strict.py other_sources/empirical_validation_20261213`: 5/5 strict jobs PASS with expected outputs regenerated; historical raw ESIF and AP download excluded.
- `python other_sources/critical_audit_20261213/check_math.py`: 300 LP comparisons, maximum absolute objective difference 1.8189894035458565e-12; mathematical counterexamples reproduced.
- `python other_sources/critical_audit_20261213/check_release.py other_sources/empirical_validation_20261213 --fault`: 10,000 rounding perturbations; prior persistence ranking preserved; duplicate Google rows and MAE unit errata reproduced. Both adversarial mutations rejected by strict verifier, accepted by old verifier as expected (old verifier is defective).

All ten published Python files matched the original Git blob SHAs by comparison of local archive bytes and remote branch inventory at commit `eccb84475a7f450f99f3a269c323baa6db9b0b3d`. This includes the AP downloader (not run live), ESIF raw audit (not replayed without source), five numerical scripts, math check, strict verifier and release audit. Some CSV registry copies normalized via connector; exact original bytes and manifests are in the archive. Audit A23 private details redacted. The current branch is a partial public release; strict replay needs the complete original input bundle. No root repository full-suite execution or independent re-verification of source tables has occurred.

See `../registry/local_archive_only.csv` for withheld or superseded original artifacts and `../DATA_REPLAY.md` for access instructions. No parent model promotion, calibration, or remote main change is implied.
