# A09.2 actual density-source residual matrix V1

27 November 2026. Use the frozen prepared R-tau reflection-symmetric initial
root in the original coordinate. The four sources are cos(3z), sin(3z),
cos(4z), sin(4z), with all other independent data, original means and charge
targets fixed at zero as in the finite source kernel contract.

1. Construct trial fields by a real Fourier collocation solve through
   harmonic 10 on 64 periodic cell midpoints. Retain constants and both
   parities in the solver. Freeze trial coefficients after rounding to
   1e-12 for outward verification. Reuse one coefficient table across the
   four sources. A nominal solve is only a means of finding trial fields.
2. Independently bound the residual of each trial over all 64 closed cells
   of the original circle, retaining the entire inherited rate/shift root
   ball in the action evaluator. Combine identical leading/local terms
   before evaluation to reduce interval dependence. Use the full
   projected joint inverse with chart factors to certify the H1 distance
   to the true projected trace. Carry the clock and eliminated-momentum
   normalization, original longitudinal profile and off-auxiliary
   correction to the original I charge. For candidate selection,
   report every matrix interval even when no pivot is resolved.
3. Separately, start from the exact parity of the actual prepared root
   and reflection covariance of the original action. Track each term
   in the corrected operator, periodic weighted primitives and original
   residuals. Uniqueness of the projected solve permits exact zeros in
   its six-row diagnostic on those sources. Give a compatible source
   formula on the odd subspace, including the zero-pivot fallback. Keep
   root-dependent identities separate from numerical coefficients.
4. Record comparisons with the previous trace radius, a nominal
   resolution control at harmonic 8, all receipt pins and replay. Rank
   or a fixed numerical combination may be reported only where certified.
   No new action, root, scale or selected output tolerance. Physical
   normalization, evolving domain, full cross pairing and matching
   remain open.

R-tau UNADOPTED; review DEFERRED; physics_pass=false; gate_effect=NONE.
