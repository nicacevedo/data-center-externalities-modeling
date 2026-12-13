# Data availability, exact archive and replay

## Local evidence bundle

The complete original delivery is **dc_github_update_20261213.zip**, SHA-256:
`9d4c02e84a089a497061dbd9df361786f151bb3b3adf6bb7da932287d1db3d95`.

The project owner has this archive from the chat delivery; it is not a URL to public storage. Ask the owner to provide the original file if it is absent locally. Do not fabricate the data from narrative or copy it from an uncontrolled source. A hash mismatch means a different archive, not authorization to rebaseline. The archive has both `other_sources/empirical_validation_20261213` and `other_sources/critical_audit_20261213`. Its synthetic Git patches were tested on a synthetic repository, not the upstream clone. Do not apply those patches wholesale after checking out this branch.

All nine input tables listed in registry/data_inventory.csv are local-review-only pending rights, with original paths, schema and SHA-256. Their row-level derived tables, original output JSON/CSV and manifests are in the bundle. Some summary output tables and scripts are publicly copied here; text/CSV may be normalized. Files absent from this branch are not automatically missing from the original archive. Raw source records never acquired (AP telemetry, The Dalles workbook, Luleå etc.) remain absent even from the full bundle. No original private proposal or municipal uploads are bundled.

## Reproduce without modifying the checkout

On a machine with the authorized local archive and Python environment:

```bash
BUNDLE=/absolute/path/dc_github_update_20261213.zip
sha256sum "$BUNDLE"
# Confirm the digest above before extracting.
PRIVATE=$(mktemp -d)
unzip -q "$BUNDLE" -d "$PRIVATE"
ROOT="$PRIVATE/dc_github_update_20261213/other_sources"
python -m venv "$PRIVATE/venv"
. "$PRIVATE/venv/bin/activate"
python -m pip install -r "$ROOT/critical_audit_20261213/requirements-review.txt"
python "$ROOT/critical_audit_20261213/verify_strict.py" "$ROOT/empirical_validation_20261213"
python "$ROOT/critical_audit_20261213/check_math.py"
python "$ROOT/critical_audit_20261213/check_release.py" "$ROOT/empirical_validation_20261213" --fault
```

Prior reference environment Python 3.13.5, NumPy 2.3.5, pandas 2.2.3; math check SciPy 1.17.0. Work outside the public Git checkout and do not stage private evidence. The corrected verifier checks the original release registry/SHA256SUMS, starts from clean inputs, compares all expected CSV bytes and JSON values within specified tolerance. The historic verifier is superseded; its output is preserved as historical. ESIF raw month is not replayed; obtain exact raw file separately using the pinned commit and blob in global snapshot README and run audit_esif.py. AP acquisition is not replayed. Do not interpret a PASS as source accuracy, data rights, causal validity or complete repo reproduction. No raw acquisition has been attempted by this publication.

## Source acquisition

Use registry/sources.csv and acquisition.csv plus the snapshot READMEs for dataset URLs and source boundary. For AP, acquire_ap.py is a bounded downloader/profile only: URLs inherited from catalog, live download not tested; check access/terms first. Preserve downloaded bytes privately, hash and reconcile coordinates/IDs, measurement class, actual date span and time support before fitting. The local archive includes the complete source and output lineage. Track failures and access conditions, not only successes.

## Publication review

The original archive has restricted-review status. This PR only exposes original research code, public-source references, metadata and selected derived summary findings. Do not add original/private source material or full transcriptions without project-owner review and appropriate rights. Store permission and attribution with each new source. The branch is not independently end-to-end replayable without the local archive.
