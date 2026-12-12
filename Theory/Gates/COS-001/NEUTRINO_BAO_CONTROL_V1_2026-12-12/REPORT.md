# Matched-acoustic neutrino response in DESI DR2 BAO

**Result.** The full-covariance background control passed 252 of 252 checks and replayed byte for byte. At fixed early densities and acoustic angle, changing the neutrino mass produces substantially different BAO responses in the four registered GR histories.

## Calculation

We use the [DESI DR2 all-tracer Gaussian likelihood inputs](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2), with all 13 released observations and their covariance in native order. The observational measurement is described by the [DESI DR2 collaboration paper](https://doi.org/10.1103/tr6y-kpc6). We compare $D_M/r_d$, $D_H/r_d$ and $D_V/r_d$, with $D_H=c/H$ and $D_V^3=zD_M^2D_H$ for flat models. CAMB computes the expansion and drag sound horizon at each mass. The double-precision score uses covariance whitening, also checked by a direct linear solve.

The model functions are from [Zhang et al., equations 3–4 and 7–9](https://arxiv.org/html/2612.04453v1). LambdaCDM and PEDE have fixed shapes. The MEDE shape uses $\Delta=0.99$, $z_t=0.437$ and CPL uses $w_0=-0.81$, $w_a=-0.71$, taken from the authors' DES-Dovekie rows. CAMB evolves PEDE and MEDE with a tabulated equation of state and PPF prescription. This run uses three degenerate masses. It holds $\omega_b$ and $\omega_c$ fixed and solves $H_0$ for the same exact acoustic angle. The angle is taken from the earlier compressed-CMB control as a fixture. It is not scored by that likelihood because the compression assumed a different neutrino prescription.

## Comparison

The table uses the higher-resolution result. Parentheses give the change relative to each history's own 0.060 eV row.

| History | BAO $\chi^2$ at 0.060 eV | BAO $\chi^2$ at 0.131 eV | $H_0$ at 0.131 eV (km/s/Mpc) |
|---|---:|---:|---:|
| LambdaCDM | 16.876 | 28.157 (+11.281) | 67.294 |
| PEDE | 32.828 | 26.318 (−6.510) | 72.290 |
| MEDE | 9.254 | 10.555 (+1.300) | 66.979 |
| CPL | 10.727 | 10.721 (−0.006) | 67.133 |

PEDE's larger matched $H_0$ coincides with a worse BAO score than MEDE or CPL at 0.131 eV. Its BAO score improves when mass is raised over this part of the grid. LambdaCDM's score degrades. Within-family changes and direct between-family comparisons therefore answer different questions. The receipt retains every mass, residual and signed score difference.

The maximum independent distance-quadrature discrepancy is $9.61\times10^{-9}$ relative. The maximum difference from the analytical normalized dark-energy density histories is $3.00\times10^{-9}$. Doubling the tabulation resolution and increasing CAMB accuracy changes BAO $\chi^2$ by at most 0.0057.

## Reproduction and open work

Run from repository root with CAMB 1.6.6 and a fresh output file.

```powershell
$env:OMP_NUM_THREADS = '4'
python -B Theory/Gates/COS-001/NEUTRINO_BAO_CONTROL_V1_2026-12-12/control.py --output .local/itsm-context/neutrino-bao-fresh.json
```

[Frozen contract](CONTRACT.md) · [Inputs](inputs.json) · [Receipt](results/control.json)

The authors' full CMB+DESI+SN neutrino mass posterior, MAP and DIC are outside this fixed-parameter calculation. No matching Zhang et al. chains or full run configurations were identified in the paper and source check. A full independent reproduction needs the stated CMB and SN likelihoods, nuisance priors and independently validated perturbation implementations. For ITSM, keep neutrino mass variable under common priors once the action supplies the background, exchange and lensing predictions. Separate BAO, CMB and SN contributions and compute evidence from the actual joint likelihood.

Rule 9 deferred. `physics_pass=false`, `gate_effect=NONE`.
