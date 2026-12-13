# Empirical validation release — 2026-12-13 (v1.0.0)

**Status:** additive, exploratory evidence; ready for local scientific review. No frozen model promoted, no raw-data access gate silently cleared. Target repository `nicacevedo/data-center-externalities-modeling`, baseline `5a66d74646da10fc418ff063627ad9b24e0f514a` (main observed at consolidation). Proposed branch `research/empirical-validation-ledger-20261213`.

## Purpose

Keep evidence, data, equations, experiments, negative results, uncertainty and acquisition decisions together. This is the index for the four December 13 research passes, not a replacement for existing site-specific or groundwater packages. Snapshot READMEs retain their original proposed standalone paths for historical provenance; the canonical location for this release is this directory. Do not install all four standalone copies as well.

| Record | Path | Role |
|---|---|---|
| Research history | [CHANGELOG.md](CHANGELOG.md) | Chronological, additive record |
| Data inventory | [registry/data_inventory.csv](registry/data_inventory.csv) | Input boundaries, evidence and redistribution gates |
| Source registry | [registry/sources.csv](registry/sources.csv) | URLs, record types and scope |
| Claims | [registry/claims.csv](registry/claims.csv) | Supported findings and non-claims |
| Acquisition | [registry/acquisition.csv](registry/acquisition.csv) | Prioritized gaps, required acceptance evidence |
| Model specification | [protocols/MODEL_CONTRACT.md](protocols/MODEL_CONTRACT.md) | Equations, units, interfaces, identification |
| Experiments | [protocols/VALIDATION_PROTOCOL.md](protocols/VALIDATION_PROTOCOL.md) | Proposed prospective protocol, promotion gates |
| Governance | [protocols/RESEARCH_RECORD_POLICY.md](protocols/RESEARCH_RECORD_POLICY.md) | Future updates and public release policy |
| Replay | [reproducibility/replay_results.json](reproducibility/replay_results.json) | Actual verification of saved computations |
| Original evidence | [snapshots/](snapshots/) | Four byte-preserved packages, with data/code/output |

## Key results (not causal)

- Meta 2025 temporal withdrawal test, 18 campuses: previous-year pooled intensity 73.43% WAPE; site intensity 50.45%; volume persistence 26.40%. Conditional on observed electricity, not ex-ante forecast. Persistence wins 3/4 annual transitions against site intensity. Microsoft–Meta transfer errors large; reporting/estimated values and portfolio differences matter.
- Google 2022–25: 128 site-years / 40 locations. Prior-site consumption/withdrawal fraction reconstructs consumption at 3.75%, 3.16%, 5.09% WAPE (23,29,36 matched sites); conditioned on current withdrawal. Secondary transcription, no independent raw meter record. The 2025 Google rows overlap the earlier 40-location sample; do not count twice.
- Meta 2025 consumption is now reported at campus scope: Prineville 38/61 Mgal (62.3%); Forest City 2/5 Mgal (40%, coarse rounding). No implication for historical PRN1/FRC1 or groundwater origin.
- ESIF March: 12,651 raw rows analyzed remotely; 49 conflicting timestamp groups excluded; 12,545 eligible positive-total-flow rows; median liquid pathway share 82.07%, air/liquid temperature rise 10.50/13.44 C. Mixed sampling cadence; no hourly water. Raw file pinned but absent from archive. Same ESIF site, not independent facility validation.
- LA City Hall East tower (not DC): 145 published daily rows, chronological test. Proportional model best conventional treatment (9.10% WAPE); load + weather best alternative treatment (4.83%). Delivered cooling load is not tower heat or IT load. No causal treatment inference.
- MGHPCC: 24 approximate digitized monthly values; seasonal baseline 17.55% vs constant 23.28%, not robust to assumed digitization tolerance. No joined meter series.
- The Dalles: city delivery proxy vs Google withdrawal gap grows to 105.586 Mgal in 2025; unresolved boundary difference, not evidence of undocumented pumping. Original workbook not acquired.
- Vizag: CGWB annual host-mandal resource estimates; equal hypothetical 246 m3/day local groundwater pulse gives +3.526, +0.310, +0.344 percentage points in extraction stage at Mudasarlova, Tarluvada and Rambilli respectively. No actual local source fractions or entitlement established. Design 246 fresh +61 internal reuse =307 m3/day, not operational WUE. 512 MW nameplate comparison is boundary-mismatched illustration only.
- Umatilla: published drawdown estimates at two detected wells contradict monotone distance-only response; minimum worst-point discrepancy 2.9 ft. One intervention; no inferred AP hydraulic coefficients.

## Replay

From this directory: `python -m pip install -r reproducibility/requirements.txt` in a suitable isolated environment, then `python reproducibility/verify.py`. Verified with Python 3.13.5, numpy 2.3.5, pandas 2.2.3. Replays run in temporary copies, check JSON numerically (rtol 1e-9, atol 1e-8), record byte differences for CSVs, and verify hashes. Five scripts passed; all CSV byte comparisons matched. The ESIF raw audit and AP acquisition are explicitly not replayed. No source accuracy or licensing audit implied. `registry/SHA256SUMS` covers release files except itself; regenerate only for a new recorded release.

## Publishing decision

The repository is public. This complete bundle is for **local review**; do not push the full evidence commit until redistribution rights for transcriptions and inherited source artifacts have been reviewed. No private municipal meter uploads, proprietary telemetry, grant materials or original third-party PDFs/archives included. Public-safe index-only patch can be applied separately; it intentionally does not include snapshots or claim they are already in GitHub. See `PUBLICATION.md` in the delivery root for exact commands. GitHub integration rejected branch creation HTTP 403; remote commit/PR not made by this release.
