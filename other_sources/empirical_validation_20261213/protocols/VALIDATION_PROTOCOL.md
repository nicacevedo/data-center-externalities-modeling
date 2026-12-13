# Proposed validation and promotion protocol

The December 13 experiments were retrospective and exploratory. Do not call this protocol a preregistration of results already viewed. Freeze a dated experiment configuration before inspecting new outcomes; keep calibration/selection/test populations separate. Preserve previous model and negative results. Use physical boundary checks before statistical fit.

| Layer | Comparators | Holdout unit | Acceptance evidence |
|---|---|---|---|
| Workload to node AC | Hardware mean, utilization, workload/temperature model | Complete jobs, hardware and workload families | Matched full-node AC, component reconciliation; errors by family, no silent transfer |
| Thermal partition and cooling power | Fixed fraction, load/setpoint model, constrained physics | Whole configuration, facility, season | Measured Q, flow/T, electrical boundary, closure residual; distinguish COP/auxiliary |
| Cooling heat to water | Proportional, affine, weather, physical makeup model | Whole chronological blocks/regimes and facility | Matched measured heat and makeup, weather, CoC, blowdown and control state; nonnegative prediction/physical balance |
| Annual withdrawal | Volume persistence, pooled/site intensity, weather/architecture model | Rolling years and unseen sites/operators | Same observed/forecast inputs, same scope and rows; WAPE, MAE, bias, tail/large site sensitivity; no universal coefficients |
| Withdrawal to consumption | Fixed 80%, pooled, prior-site fraction | Rolling years and unseen sites | Same conditional observed withdrawal, distinguish rounded estimates from meter data; no causal or raw forecast claim |
| Supply mapping | Accounting reconciliation, alternative-source scenarios | Meter service periods and supply zones | Authoritative source and meter identity, withdrawals/returns, source split and uncertainty |
| Groundwater | Persistence, season/climate, measured forcing, spatial forcing, network | Spatial blocks, time blocks, entire intervention | Identity/datum/screen QA, observed pumping/recharge, common support, placebos, trajectory error and uncertainty; no OCWD B7 before gate |
| Planning | M0_new/M0S/M1L/M1N, separate technology contrast | Common scenarios/candidates, reference replay | Feasible sources, cost and constraint equivalence, no ranking based on unsupported dynamic parameters |

## Metrics and decision rules

WAPE = sum absolute residual / sum absolute actual (undefined if denominator zero), MAE and RMSE with units, signed bias. Report coverage and number of independent experimental units; samples within one job or site are not independent. Use site/job/experiment or temporal block resampling where support is sufficient; show uncertainty, do not claim robust improvements on tiny samples. Require prespecified practically relevant improvement and uncertainty criteria appropriate to the new domain, plus physical validity; exact thresholds chosen before new outcomes with project owners. If added complexity loses or is not identified, preserve simpler baseline. Missing input means ineligible, not zero. Use common-support comparisons, train-only scalers, validation-only hyperparameters; never choose models based on held-out results. Distinguish conditional reconstruction, hindcast, actual forecast, and optimization replay.

## First next experiments (pending acquisition)

A. The Dalles: pin original workbook; audit meter ID, service dates, resets, units, calendar alignment, supply zones and known operator boundary; reconcile against annual reports without imputing a source fraction. Acquire source-wise withdrawals and service-area allocation before groundwater coupling.

B. Luleå and Almería: hash archive and license, preserve original files; audit experimental IDs, steady-state criteria and heat/power/water control volumes; hold out entire configurations; no fit when required target absent. Then MGHPCC/North China joint load/weather/water records and HAWK measured setpoints; never upsample monthly water as observed.

C. AP and West Trenton: obtain station/experiment metadata, actual observation timestamps, pumping and barometric/background forcing; split by intervention/source and spatial blocks. For AP follow proposed 2023 train/2024 validation/2025 test only if actual coverage permits; 2026 prospective not yet analyzed. Existing OCWD B4–B6 and S* frozen; no B7 promotion without earned evidence.

D. Frontier/Harvard: acquire bounded complete job/day windows with job identity, node AC and component sensors; document sample selection before outcomes. Compare energy integrated over job and peak at matched cadence. Avoid false independence across nodes.
