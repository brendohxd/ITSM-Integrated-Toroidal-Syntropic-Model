# A10 radial residuals in the saved SPARC sentinels

4 December 2026. The [frozen contract](SPARC_SENTINEL_RESIDUAL_V1_CONTRACT_2026-12-04.md)
uses the highest saved log-density draw in each retained ensemble. It
preserves both sampler arms and all four independent starts per arm. No
new sampling or parameter optimization was performed.

| Galaxy | Radial group with largest share of squared residual | Share across eight representatives | Total squared standardized residual | Signs of mean observed minus predicted residual, inner to outer |
|---|---|---:|---:|---|
| UGC00128 | Inner, 8 of 22 points, 1.25 to 18.71 kpc | 75.66–75.68% | 120.168–120.325 | positive, negative, positive |
| UGC02953 | Middle, 38 of 115 points, 3.43 to 13.22 kpc | 43.51–43.60% | 637.674–637.695 | negative, positive, negative |

The group-mean signs held for every representative of each galaxy. The
UGC00128 inner group had mean standardized residual 0.638–0.651. The
UGC02953 middle group had mean 0.091–0.107 despite carrying the largest
squared residual share, so its squared discrepancy contains substantial
cancellation in the signed mean.

The result locates where the fixed empirical comparator misses within
these saved, high-score samples. The pattern is visible in both arms
despite their different sampling diagnostics. It cannot isolate geometry,
baryonic modelling, covariance, likelihood misspecification or prior
effects as the cause. The same observations selected the representatives
and supplied the residuals. Both sentinels retain their sampling failure,
and the full-sample count remains 157/175. Prior sensitivity, posterior
adequacy and predictive comparisons remain open.

The [executable](../../../Analysis/STAT/STAT-001/sparc_sentinel_residual_v1.py)
verified all 192 raw block hashes and the original source/data
pins. The original log density reproduced exactly for all 16 selected
draws, the squared residuals reassembled the Gaussian term, and the
[receipt](../../../Analysis/STAT/STAT-001/outputs/sparc_sentinel_residual_v1_20261204/receipt.json)
replayed byte for byte. Rule-9 review is deferred and inherits the
sentinel comparison. Scope is methods only, with `physics_pass=false`
and `gate_effect=NONE`.
