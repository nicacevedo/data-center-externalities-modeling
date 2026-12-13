# Research handoff: empirical validation and critical audit (2026-12-13)

**Start here for a local research agent.** This branch records all four December research passes and their critical review. It supplements the existing scientific baseline, not a new calibrated model. The original main commit inspected was `5a66d74646da10fc418ff063627ad9b24e0f514a`. The separate synthetic-groundwater branch was not examined or changed. PR #1 is a draft.

## Read in this order

1. [PROJECT_STATE.md](PROJECT_STATE.md) — research purpose, key evidence, frozen restrictions, next priorities and model interfaces.
2. [Critical audit](../critical_audit_20261213/AUDIT.md), [issue ledger](../critical_audit_20261213/issue_ledger.csv), [mathematical tests](../critical_audit_20261213/check_math.py) and [release checks](../critical_audit_20261213/release_checks.json) — confirmed defects, non-defect restrictions and untested scope.
3. [Claims](registry/claims.csv), [dataset inventory](registry/data_inventory.csv), [54 sources](registry/sources.csv), [acquisition queue](registry/acquisition.csv) — expected file paths, units, lineage, status, hashes and exact retrieval references.
4. [Integrated model contract](protocols/MODEL_CONTRACT.md), [validation protocol](protocols/VALIDATION_PROTOCOL.md) and [research record policy](protocols/RESEARCH_RECORD_POLICY.md). Read audit A29 as an amendment: all modeled ratios must be marked modeled; non-steady storage/solute flows and conservative integration are explicit extensions. This is a proposal, not fitted parameters.
5. [Historical release README](README_HISTORICAL_LOCAL.md), [historical changelog](CHANGELOG_HISTORICAL.md), [current changelog](CHANGELOG.md), and the four snapshot README files. Original historical statements about failed remote writes and original standalone paths describe their creation time; current publication status is here.
6. [DATA_REPLAY.md](DATA_REPLAY.md) — restoring the immutable local archive, requirements, replay commands and current missing files.

## Scientific status at a glance

The new numerical results challenge stationary annual withdrawal intensity and support conditional site-specific consumption fractions in Google's annual data. Independent cooling-tower field data support component-level tests, not a validated data-center water model. Vizag and Umatilla are static/arithmetic and descriptive counterexamples, not calibrated AP groundwater dynamics. Existing historical PSCC and OCWD forcing gates remain blocked. No source coefficient transfers or end-to-end planning promotion are authorized by these results.

## Publication status

This public branch contains the research and audit narrative, the machine-readable ledgers, generated model/test scripts and selected numerical summaries. The original complete, byte-preserved 72-file bundle remains available to the project owner as `dc_github_update_20261213.zip` (exact SHA-256 in DATA_REPLAY.md). The nine review-only input tables and their row-level derivative artifacts remain in that local bundle; none is implied to be in the remote branch. Original proposal PDFs and private municipal records are not included. The audit A23 source-specific notes were redacted in the public copy; this does not change the documented issue. CSV registry and aggregate output copies are rendered as normalized CSV, not the original byte stream. Source registries retain hashes of the original local input bytes. Historical checksum manifests are not a manifest of this partial public tree. Do not apply the old three Git patches wholesale to this branch: paths overlap.

The authoritative local strict replay is `critical_audit_20261213/verify_strict.py` with the restored complete local empirical release. Five numerical jobs previously passed that verifier, but the raw ESIF telemetry, network acquisition and original source verification are excluded. Full repository-wide code review and clean-clone execution remain incomplete. See DATA_REPLAY for reproducibility.

