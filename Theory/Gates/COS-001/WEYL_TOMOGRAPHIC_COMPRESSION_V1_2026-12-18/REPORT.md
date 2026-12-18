# A12.5 Weyl tomography compressed GR control — 18 December 2026

Grimm, Harscouet and Alonso report $A_J=0.936\pm0.041$ for their baseline linear Planck PR4 GMV analysis and $0.957\pm0.042$ with LRG1 omitted. Their public companion releases parameter summaries and covariance. Its README identifies the underlying SACC files as unavailable in that release. [Paper](https://arxiv.org/html/2612.26464v1) · [Pinned release](https://github.com/NastassiaG/cosmosis_weyl_cmblensing/tree/e296dcefe9b4033d97942bf912e336395afe2a54)

Fit a common amplitude to the eight posterior means using the marginal eight-by-eight covariance block and the release INI reference. The control uses $A=(t^TC^{-1}y)/(t^TC^{-1}t)$ and $\sigma_A=(t^TC^{-1}t)^{-1/2}$, with an independent whitened least-squares calculation. The second reference evaluates $\Omega_m(z)\sigma_8(z)$ with the linear flat matter–Lambda growth integral at fixed $\Omega_{m0}=0.315$ and $\sigma_{8,0}=0.811$.

| Control | All bins | LRG1 omitted |
|---|---:|---:|
| Released INI reference, full marginal covariance | 0.93615 ± 0.03980 | 0.95696 ± 0.04101 |
| Fixed flat GR growth reference, full marginal covariance | 0.93695 ± 0.03983 | 0.95767 ± 0.04104 |
| Released INI reference, diagonal covariance | 0.93387 ± 0.03291 | — |

The full-covariance INI fit lies 1.60 standard errors below unity. The LRG1 posterior mean lies 2.51 marginal standard deviations below the INI value. Discarding correlations reduces the amplitude uncertainty by 17.3% in this compression. Dropping LRG1 here means restricting the released posterior vector and covariance. The original likelihood would have to be refit to establish the consequences of discarding the underlying spectra. The released posterior already incorporates the authors' priors.

Download the three exact files named in the receipt from the pinned release into an input directory. Run `python -B control_v1.py INPUT_DIR OUTPUT.json` with NumPy, SciPy and pandas. Input hashes are checked before parsing. The initial parse stopped on trailing empty fields in the final parameter row. The parser now strips trailing tabs in memory, preserving the downloaded bytes. The final receipt replayed byte for byte on the same environment.

Full likelihood reproduction and prior sensitivity require the underlying selection and likelihood inputs, including SACC spectra, windows and measurement covariance. The ITSM arm still requires a physically admitted A11 Weyl response and observation map. This is a GR comparator. Rule-9 review is deferred, `physics_pass=false` and `gate_effect=NONE`.
