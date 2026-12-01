"""Independent periodic check of the moving weighted Green composition."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FULL_MIXED_TANGENT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_full_mixed_tangent_v1_20261130/receipt.json"


def calculate():
    z, t = sp.symbols("z t", real=True)
    s, c = sp.sin(z), sp.cos(z)
    integral = lambda f: sp.integrate(sp.expand(f), (z, 0, 2 * sp.pi))
    v = 3 + (1 + t) * s / 4
    V = 2 + (1 - t) * c / 5
    phi = s + t * c
    b = 1 + s / 4
    eta = (1 + t) * c / 3
    j = 2 + c / 3
    raw_y, x = 1 + t * s, 2 + c + t * s
    # The three constituent fluxes share one weighted target and one clock mean.
    lifts = (s / 3, 2 * s / 3, t * c)
    means = (2 + t, -sp.Rational(3, 5), 4 - t / 2)
    sources = tuple(-(V * f.diff(z)).diff(z) / v + m for f, m in zip(lifts, means))
    total_source = sum(sources)
    # Cancel the volume factors before applying the periodic quadrature.
    weighted_source = sum(-(V * f.diff(z)).diff(z) + v * m for f, m in zip(lifts, means))
    assert sp.cancel(v * total_source - weighted_source) == 0
    weighted_mean = sp.simplify(integral(weighted_source) / integral(v))
    divergence = lambda f: -(V * f.diff(z)).diff(z)
    first_from_original = j * (divergence(raw_y) / v + total_source)
    first_after = j * (divergence(raw_y + phi) / v + weighted_mean)
    second_original = -divergence(x) + b * raw_y.diff(z) + eta * raw_y
    second_after = -divergence(x) + b * (raw_y + phi).diff(z) + eta * (raw_y + phi)
    correction = phi.diff(t) - b * phi.diff(z) - eta * phi

    relative = total_source - weighted_mean
    rate_residual = v.diff(t) * relative + v * relative.diff(t) - divergence(phi.diff(t))
    rate_residual += (V.diff(t) * phi.diff(z)).diff(z)

    return {
        "one_weighted_projection_keeps_all_three_nonzero_sources": (
            weighted_mean == sum(means) and integral(phi) == 0 and weighted_mean != 0
        ),
        "first_row_replay_matches_before_and_after_weighted_lift": (
            sp.cancel(first_from_original - first_after) == 0
            and sp.cancel(first_from_original - first_after + j * weighted_mean) != 0
        ),
        "weighted_rate_identity_requires_volume_and_stiffness_drift": (
            sp.cancel(rate_residual) == 0
            and sp.cancel(v.diff(t) * relative) != 0
            and sp.expand((V.diff(t) * phi.diff(z)).diff(z)) != 0
        ),
        "second_row_replay_requires_transport_and_mass_rate": (
            sp.expand(second_after + correction - second_original - phi.diff(t)) == 0
            and sp.expand(second_after - second_original) != 0
        ),
    }, {"fixture": "INDEPENDENT_VARIABLE_WEIGHT_GREEN_MEAN_ADVECTION_AND_RATE"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
