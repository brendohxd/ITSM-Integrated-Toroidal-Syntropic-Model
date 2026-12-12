# Nonlinear strong-lensing caustic control

Use the circular power-law lens in Lombardi v1 Appendix E.1, Toy A, at fixed
truth Einstein radius 1 and slope 1.8. Generate matched noisy outer-double
families with isotropic error 0.01 and 0.03 Einstein radii. For each noise
level use 256 sources sampled uniformly in the selected disk and 128 sources
in a separately labeled caustic stress band at 0.95–0.999 of the caustic
radius. Use seed 20261212. The stress band is diagnostic and is excluded from
selection-averaged summaries.

Compute the Section 9 second-order screen on 64 directions at the observed
images. Freeze threshold 0.15 and harmful log-likelihood deficit >2. A source
without an exact outer pair triggers the wall. Record false negatives and
positives by noise and selection group. Profile both exact branches with
analytic optimization of source angle, then marginalize the image-plane
likelihood over angle and radius under explicit uniform-disk selection and
under the Appendix F determinant-floor weight. Keep both models on the
same data. Require root and independent angular/derivative checks and
validate radial refinement on every family. Keep unmatched screen behaviour
or unresolved quadrature visible. This fixed-lens control precedes the
nonlinear cluster posterior and real VENUS stages.
