# Initial fit failure

The initial bounded L-BFGS-B fit stopped with SciPy's `ABNORMAL` line-search
status for an interpolated likelihood. The run stopped before output.
The replacement uses bounded derivative-free Powell minimization. The
projection integral also uses a hyperbolic line-of-sight coordinate to
resolve the central cusp. Data, priors implicit in the fit bounds and
physical kernels were unchanged.
