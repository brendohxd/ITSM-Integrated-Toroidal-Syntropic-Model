# A10 saved sentinel residual diagnostic

4 December 2026. Use the two registered sentinel galaxies, both arms and all
four ensembles per arm from the sealed ridge comparison. Authenticate the
configuration, all 192 raw blocks and the source/data pins. Discard the first
2,000 steps. For each ensemble take the highest saved log-density draw across
all walkers, breaking ties by earliest step then lowest walker index. Recover
its score within absolute tolerance (10^{-10}) using the original target.

Use all observed points in nominal radius order. Partition them into three
contiguous groups with point counts differing by at most one, allocating
extra points to the inner groups. For each group record mean signed
standardized residual, sign counts, squared residual sum and its share of
the total. Preserve point-level residuals and selected draw coordinates.
Check the partition against the unpartitioned Gaussian likelihood term.
Report the ranges and signs across saved representatives.

The representatives are selected using the same data whose residuals they
describe. This is an in-sample exploratory diagnostic. Both sentinels retain
their failed sampling disposition. No new chains, posterior inference,
formal significance test, ITSM prediction, model preference or gate change.
Review remains deferred.
