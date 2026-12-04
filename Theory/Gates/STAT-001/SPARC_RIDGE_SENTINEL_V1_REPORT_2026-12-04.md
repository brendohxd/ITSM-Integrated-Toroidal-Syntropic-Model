# A10 equal-budget SPARC sentinel comparison

The fixed covariance mixture improved several diagnostics for UGC00128 and gave conflicting diagnostics for UGC02953. Neither sampler cleared either galaxy. The full-sample status remains 157 of 175 meeting the registered sampling criteria. Scope is methods only. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Frozen comparison and provenance

The [contract](SPARC_RIDGE_SENTINEL_V1_CONTRACT_2026-12-04.md) fixed the target, starting ensembles, proposal rule and compute budget. The [executable](../../../Analysis/STAT/STAT-001/sparc_ridge_sentinel_v1.py) checked both archive manifests and the original target pins. All eight best archived log densities reproduced exactly. Each arm used four paired independent 64-walker ensembles per galaxy, 12,000 steps, and a 2,000-step discard. Each ensemble used 768,000 proposals after initialization. The covariance and its extreme axes were fixed using equal windows of archived draws before either arm ran. Both arms used the original seeds and reconstructed initial positions. The stretch arm reproduced the archived chains and log densities in all 96 overlapping blocks. It is a replayed comparator under the same seed, with no new independent stretch seeds. The mixture uses the same seeds for the paired comparison and different transitions.

All 16 ensembles finished. The [receipt](../../../Analysis/STAT/STAT-001/outputs/sparc_ridge_sentinel_v1_20261204/receipt.json) pins 192 raw draw blocks, acceptance data and their frozen configuration. The diagnostic calculation replayed byte for byte from those files. Raw blocks are retained locally under the output directory. The pinned inclination and distance priors, rotation curves and empirical force law were used throughout.

## Results

The registered pass rule is \(\hat R<1.01\), ESS at least 400 per parameter, and retained length at least 50 estimated autocorrelation times in each ensemble. The table gives the worst parameter-wise \(\hat R\), smallest ESS, and the length outcome. Values are rounded from the receipt.

| Galaxy | Arm | Worst \(\hat R\) | Smallest ESS | Length rule |
|---|---|---:|---:|---|
| UGC00128 | Stretch | 1.6773 | 126.1 | Fail |
| UGC00128 | Ridge mixture | 1.0759 | 186.6 | Fail |
| UGC02953 | Stretch | 1.0364 | 111.9 | Fail |
| UGC02953 | Ridge mixture | 1.0735 | 130.2 | Fail |

On the smallest and largest archived covariance axes in prior-scaled coordinates:

| Galaxy | Axis | \(\hat R\), stretch → mixture | ESS, stretch → mixture |
|---|---|---:|---:|
| UGC00128 | Smallest | 1.5998 → 1.0341 | 116.6 → 343.0 |
| UGC00128 | Largest | 1.6750 → 1.0760 | 127.3 → 188.1 |
| UGC02953 | Smallest | 1.0290 → 1.0882 | 162.4 → 196.0 |
| UGC02953 | Largest | 1.0361 → 1.0756 | 113.2 → 131.0 |

UGC00128 shows better mixing by these diagnostics at equal proposal budget. UGC02953 has higher estimated ESS but worse between-ensemble agreement on both axes. There is no clearance for a blanket extension of this mixture to the other 16 unresolved chains. Residual structure, prior sensitivity, model adequacy and action-derived predictions remain separate questions.
