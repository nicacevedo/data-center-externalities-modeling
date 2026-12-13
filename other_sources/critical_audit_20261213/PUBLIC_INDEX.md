# Critical audit and empirical release review — 2026-12-13

Remote baseline: `5a66d74646da10fc418ff063627ad9b24e0f514a`. Additive review record, not a certification of all code. The separate `testing/synthetic-groundwater-identifiability` branch has not been audited or changed. No upstream frozen files are modified. The full evidence and audit artifacts are pending review of redistribution and confidentiality before publication.

## Required before promotion

- Correct the two-region allocation propositions: compare endpoints and the feasible kink; equality of stress is not mandatory. The independently solved LP comparison is recorded in the full audit.
- In any new PSCC-style control, enforce electricity balance and actual utilization; prevent avoidable energy purchase from artificially reducing inequality. Historical PSCC code remains unrecovered.
- Supersede the permissive replay verifier with the clean-input verifier; reject missing or corrupted regenerated artifacts. Do not claim raw ESIF telemetry replay or independent source verification.
- Fix Google water error units (million US gallons vs cubic metres); deduplicate shared operator observations. Keep immutable source snapshots.
- Review the psychrometric fallback, recenter/clip prototype, legacy utilization dimensions, submodule mappings and stale documentation. Do not silently modify frozen results.
- Groundwater network, integrated siting and policy remain unvalidated. Acquire local forcing and source-system records before promoting these layers.

Full audit includes issue ledger, mathematical tests, strict verifier and numerical evidence. Use `other_sources/critical_audit_20261213/verify_strict.py` with the empirical release directory once the full patches are applied. The old verifier is retained solely for historical reproducibility and negative tests. If only these index files exist, the full release has not been installed.
