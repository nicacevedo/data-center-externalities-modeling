# DC Externalities Modeling

Ongoing research on public-data and optimization models of data-center
operations: electricity use, cooling-water use and workload scheduling.

## About

- **Approach.** Reconstruct a facility's resource use from public records
  (operator reports, weather, grid, water-system and permit data), then use the
  reconstruction to study operational decisions such as workload shifting.
- **Status.** Work in progress. The models reconcile to reported annual totals;
  hourly behavior is modeled, not observed (no IT telemetry is available), so
  outputs are estimates rather than validated facility-level predictions.


The canonical Meta Prineville public-data reconstruction is `Meta_Prineville_Oregon_v3/`. The `Meta_Forest_City_North_Carolina_v*` packages are a second site. The `simulation/` directory holds other prototype simulations; it does not contain a second copy of the Prineville v3 package.
