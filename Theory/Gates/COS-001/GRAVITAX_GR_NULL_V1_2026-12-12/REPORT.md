# GRAVITAX–CAMB flat-GR baseline

**Disposition.** The external GR linear-matter and background smoke test passed within its registered scope. Evidence Watch stage 6 and A11 remain open for action-derived ITSM closure. `physics_pass=false`, `gate_effect=NONE`, Rule 9 deferred.

## Setup

The inputs are the flat, massless-neutrino fiducial in [GRAVITAX v1, Table 2](https://arxiv.org/html/2612.06208v1). CAMB 1.6.6 supplies the independent linear Einstein–Boltzmann comparison. A separate radiation-inclusive Friedmann calculation supplies $H(z)$ and a quadrature for the comoving distance. Power is linear matter power in `Mpc³`. With zero neutrino mass, the GRAVITAX baryon-plus-CDM power coincides with its total-matter power. The comparison grid has 16 prescribed wavenumbers from 0.01 to 0.2 per Mpc at each of $z=0,1,2$. The GRAVITAX variance integral uses 112 points spanning 0.0001 to 2 per Mpc, including all comparison nodes.

## Results

| Quantity | Maximum fractional difference | Criterion |
|---|---:|---:|
| Linear matter power, GRAVITAX versus CAMB | 0.2061% | <2% |
| `sigma8`, GRAVITAX versus CAMB | 0.1182% | <1% |
| Expansion, either solver versus Friedmann | $2.154\times10^{-7}$ | <0.2% |
| Comoving distance, either solver versus quadrature, excluding $z=0$ | $2.627\times10^{-7}$ | <0.2% |
| Drag sound horizon, GRAVITAX versus CAMB | 0.001024% | Reported diagnostic |

The drag radii are 147.23117 and 147.23268 Mpc for GRAVITAX and CAMB respectively. This check uses each solver's drag epoch. The GRAVITAX epoch is tabulated at $z=1060$. All three [comparison and solver receipts](results/) replayed byte for byte.

## Reproduction and scope

Run the commands below from the repository root, with CAMB installed and GRAVITAX 1.0.0 plus its JAX CPU dependencies importable for the second command. The exact package versions are in the receipts. Set `OMP_NUM_THREADS=2`, `JAX_PLATFORMS=cpu` and `BOLTZMANN_CACHE_DIR` to a writable local cache directory. Use an output directory outside the sealed results.

```powershell
$p = 'Theory/Gates/COS-001/GRAVITAX_GR_NULL_V1_2026-12-12'
$out = '.local/itsm-context/gravitax-gr-replay'
python -B "$p/baseline.py" camb --output $out
python -B "$p/baseline.py" gravitax --performance --output $out
python -B "$p/baseline.py" compare --output $out
```

The successful run uses the published package's Rodas5P performance preset on CPU. The slower default Kvaerno5 attempt was stopped without a result after the Rodas5P replay. Native Windows required an isolated cache override and an import adapter that raises if the POSIX CMB lock is called. The [preflight receipt](results/windows_preflight.json) preserves the two failures that motivated those workarounds. The package's numerical equations were used unchanged.

This check establishes a working conventional linear-matter comparison for one cosmology and grid. CMB angular spectra, massive neutrinos, likelihoods and the two-function sufficiency test remain open. The latter needs the same-action expansion, independent plenum initial data, exchange perturbations and the corresponding matter and Weyl response. Proceed with independent cosmological controls while those inputs remain open.
