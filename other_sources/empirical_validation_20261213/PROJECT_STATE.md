# Project state and scientific decisions

## Objective

The project is network-based, source-resolved planning for data centers and shared resources. The public canonical documents (main_documents/master.tex, main_documents/glossary/Network_Based_Data_Center_Glossary.tex) set out the goals: reduced groundwater dynamics and uncertainty; coupled electricity, cooling, water-source and multisector infrastructure siting; policy, equity and strategic comparisons. Facility operational physics is a means of producing defensible planning demands, not the end of the research. Do not substitute annual WUE for source extraction, WSF for head, or a successful replay for a validated network.

## Existing parent packages: read the original final statuses first

| Module | Authoritative pointer | Current restriction |
|---|---|---|
| Prineville | Meta_Prineville_Oregon_v3/outputs/structural_revision/FINAL_PRINEVILLE_STRUCTURAL_REVISION_STATUS.json | Early PRN1 direct air design physics implemented; campus load shares and effective airflow unknown; later chilled water heat rejection unidentified; not calibrated |
| Forest City | Meta_Forest_City_North_Carolina_v3/outputs/FINAL_CLAIMS_LEDGER.md | Frozen v3; replay of weather/control on observed support, not actual water or causal validation; FRC1 vs later campus scope unresolved |
| IT power | other_sources/it_power/docs/IT_POWER_FINAL_REPORT.md | CPU 0.7007 kW/node in exclusive Kestrel domain; H100 compute restricted to source runs; no same-system full-node bridge; cross-generation transfer fails |
| ESIF electrical | other_sources/nlr_esif_fullstack/facility_overhead/docs/ESIF_FACILITY_OVERHEAD_REPORT.md | TEST cooling/HVAC/aux WAPE 66.3/85.5/60.1%; regime shift; no generic transfer |
| ESIF water | other_sources/nlr_esif_fullstack/heat_rejection_water/docs/ESIF_HEAT_REJECTION_WATER_REPORT.md | Structural accounting only; water meter period and boundary, modeled counterfactual savings not observations |
| Lei–Masanet | other_sources/masanet/docs/final_repro_v2/FINAL_MASANET_SUMMARY.md | Partial reproduction, joint tail 0.020; adapter promotion blocked |
| Cooling proxies | other_sources/cooling_technology_proxies/docs/COOLING_PROXY_REPORT.md | 19,000 modeled scenarios not observations; PRN1 benchmark disagrees; no hourly promotion |
| M100 / Frontier | other_sources/m100/ and other_sources/masanet/external/frontier/ | Existing measurement boundaries and gap diagnostics; do not transfer power/thermal coefficients silently |
| OCWD climate | other_sources/ocwd_groundwater_gw1_climate/outputs/FINAL_GW1C_REPORT.md | Climate improvement 3.59% temporal/1.05% spatiotemporal; realized-weather conditional hindcast; shared-shock uncertainty caveat |
| OCWD forcing | other_sources/ocwd_groundwater_gw1b/outputs/v2/FINAL_GW1B_V2_REPORT.md | WRMS missing; BC ⊂ B4 recharge/injection ⊂ B5 total pumping ⊂ B6 spatial forcing, common S* not constructed; B7 not earned |
| AP preflight | other_sources/andhra_pradesh_planning_preflight/outputs/FINAL_AP_PLANNING_PREFLIGHT_REPORT.md | Prior 87,239 raw manual rows / 71,384 QA-usable; median cadence 92 days, coverage 1996–2023; identity/datum/layer and actual forcing unresolved |
| PSCC control | other_sources/pscc_m0_recovery_audit/PSCC_M0_RECOVERY_REPORT.md | Historical source bundle and inputs not recovered; no historical reproduction; new baseline must be distinctly named |

Root master.tex and glossary contain historical statements that need review against these statuses. No frozen parent file changed by this publication.

## Four new evidence passes (December 13)

- **AP / groundwater / facility evidence:** NWDP six-hourly state telemetry catalog 2021–25 and 2026+; separate manual and rain resources. Actual raw unavailable. Umatilla (USGS Table 4) farther well 9700 ft, fitted response 13.3 ft vs nearer 7100 ft/7.5 ft; monotone radial minimum max error 2.9 ft, one intervention, no physical parameter transfer. West Trenton controlled intervention data targeted. AAU/PSNC and additional facility experiments located.
- **Vizag source-resolved screening:** Mudasarlova design 512 MW, 246 m3/day fresh + 61 internal recycle = 307 gross; not operational WUE. CGWB 2024 mandal-stage scenarios with hypothetical equal 246 m3/day full-local pumping produce +3.526/+0.310/+0.344 percentage points, not actual drawdown or entitlement. Local source fraction, water contracts and actual operation unknown. Typical reported fractured-aquifer T/S ranges yield indicative diffusion times, not calibrated network response. 
- **Global facilities:** Meta and Microsoft 49 location records across 17 countries/markets, plus 40 Google location records with overlap in physical locations. Meta 84 paired site-year observations. 2025 Meta test 18 campuses: pooled/site-specific/persistence WAPE 73.43/50.45/26.40%; site coefficient loses to persistence 3/4 rolling years, conditional on current observed electricity; 10,000 rounding perturbations preserve ranking. Microsoft estimated water may depend on energy and technology, not fully independent. 2025 PRN/FC reported consumption 38/2 Mgal vs withdrawal 61/5 Mgal, no historic or source mapping. ESIF March remote audit 12,651 raw rows, 49 conflicting timestamps excluded, 12,545 eligible, sample median liquid share 82.07%, air/liquid rise 10.50/13.44 C, irregular cadence, raw file not retained locally.
- **Targeted benchmarks:** Google historical panel 128 site-years/40 locations; previous-site consumption fraction 3.75/3.16/5.09% held-out WAPE with observed current withdrawal. 40 overlapping 2025 records are one lineage. Independent LA City Hall East tower component benchmark (not DC): 145 daily records, proportional model best conventional treatment 9.10%, weather best alternative 4.83%; no causal treatment result. MGHPCC 24 approximate monthly figure observations, seasonal 17.55 vs constant 23.28% WAPE not robust to digitization tolerance. The Dalles original city workbook not acquired; secondary nominal-year comparison 2025 gap 105.586 Mgal, no source/pumping attribution.

## Critical audit and correction precedence

The detailed issue ledger is the authoritative work queue. A01–A05 two-region optimization kink/corner/ties and regime classification; A06 PSCC-form MAD electricity slack loophole; A07 psychrometric fallback; A08 recenter/clip; A09 legacy dimensional bug; A10–11 replay false-pass defect; A12 Google MAE units; A13 duplicated evidence; A14 raw ESIF audit literal not replay; A15–17 unmapped submodules, tracked environment, CI and stale status; A18–30 restrictions, uncertainties and missing gates. Five strict clean-input numerical replays passed (not new measurements); 300 randomized LP comparisons passed; old verifier incorrectly passes no-op/corrupt output. Use corrected verifier. Original source outputs remain immutable; Google old values 54.8405 and 23.66425 are million US gal, corrected MAE m3 207593.86965/89578.93081. Relative metrics unchanged. New corrections must be tested and committed separately. The audit did not review every source line, all data or run the full upstream suite.

## Next experiments and decisions

1. Recover actual raw source data and IDs, source allocations and meter coverage. The Dalles original meter workbook and source blending; Luleå heat partition, Almería wet tower, MGHPCC/North China joint heat/load/water, HAWK/AAU, bounded Frontier/Harvard job telemetry. Exact references in registry and snapshot notes. Never claim catalog alone is data.
2. AP telemetry + station IDs/datum/screens, source entitlements and time-resolved pumping/recharge/return; source geometry; agricultural and municipal demands; local grid response. Independent West Trenton pumping tests as methodological benchmark; no AP coefficient transfer. Preserve OCWD WRMS ingestion protocol and B4–B6 common support; don't use synthetic forcing as empirical evidence.
3. Correct mathematical and engineering defects before new planning; formulate M0_new with exact utilized electricity balance and explicit curtailment, no historical lineage claim. Compare static/source-resolved/local/network on same candidate/forcing support; separate facility fidelity F0–F3 from groundwater planning G0–G3. Require validated reference replay, feasible constraints, uncertainty and meaningful decision regret. 
4. Focus on proposal's multisector/agriculture, infrastructure decisions and policy: comparative coastal/inland, reuse/desalination, firm water and power, absolute burden and distributional constraints. No claims of completed thrusts.

No new quantitative fit or source acquisition is implied by this handoff. All current and historical claims retain their evidence class and restrictions.
