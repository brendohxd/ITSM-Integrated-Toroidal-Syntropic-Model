"""Independent exact controls for the weighted currents and tangent lift."""

import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_physical_tangent_rate_lift_v1_20261201/receipt.json"


def calculate():
    x, t, epsilon = s.symbols("x t epsilon", real=True)
    # Two-cell, two-component weighted momentum solve. The differentiated
    # raw mean is used as a separate row in the direct coordinate solve.
    u = [s.Matrix([[2, 1], [1, 3]]), s.Matrix([[3, -1], [-1, 2]])]
    u_time = [s.Matrix([[1, 2], [0, 1]]), s.Matrix([[-1, 1], [1, 2]])]
    omega = [s.diag(1, 2), s.diag(3, 1)]
    k = [s.Matrix([4, -2]), s.Matrix([-1, 3])]
    k_time = [s.Matrix([1, 3]), s.Matrix([2, -3])]
    eta, eta_time = s.Matrix([3, 5]), s.Matrix([-2, 4])
    normalizer = (omega[0] * u[0] + omega[1] * u[1]).inv()
    constant = normalizer * (eta - sum((w * v * g for w, v, g in zip(omega, u, k)), s.zeros(2, 1)))
    raw_rates = [ut * (g + constant) + v * gt for ut, g, v, gt in zip(u_time, k, u, k_time)]
    constant_time = normalizer * (
        eta_time - sum((w * r for w, r in zip(omega, raw_rates)), s.zeros(2, 1))
    )
    reconstructed = [r + v * constant_time for r, v in zip(raw_rates, u)]
    direct_operator = s.BlockMatrix([
        [u[0].inv(), s.zeros(2), -s.eye(2)],
        [s.zeros(2), u[1].inv(), -s.eye(2)],
        [omega[0], omega[1], s.zeros(2)],
    ]).as_explicit()
    direct = direct_operator.inv() * s.Matrix.vstack(
        u[0].inv() * raw_rates[0], u[1].inv() * raw_rates[1], eta_time
    )

    # Work directly with a varying curvature coefficient and both
    # background and perturbation momenta before taking the tangent.
    h = 1 + x + t * x**2 + epsilon * (x**2 - t * x)
    pi = 2 + x**2 - t * x + epsilon * (x + t * x**3)
    curvature, frame = 1 + h**2, 2 - h
    local = h * pi + s.diff(h, x)**2
    trace = curvature * s.diff(h, x, 2) - frame * s.diff(pi, x) + local
    current = curvature * s.diff(h, x) - frame * pi

    def variation(value):
        return s.diff(value, epsilon).subs(epsilon, 0)

    differentiated_current = s.diff(variation(current), x, t)
    reconstructed_current = s.diff(
        variation(trace - local + s.diff(curvature, x) * s.diff(h, x) - s.diff(frame, x) * pi), t
    )

    # Independent primitive and source data in the compatible density
    # relation. Differentiate the conserved density, then quotient.
    volume = 2 + t + epsilon * (1 - 2 * t)
    density = 3 - t / 2 + epsilon * (2 + t**2)
    energy = 1 + 2 * t + epsilon * (t - 3 * t**2)
    auxiliary = 2 - t + epsilon * (4 + t)
    conserved = volume * density
    density_rate = (
        s.diff(variation(conserved), t)
        - s.diff(volume.subs(epsilon, 0), t) * variation(density)
        - s.diff(density.subs(epsilon, 0), t) * variation(volume)
        - density.subs(epsilon, 0) * s.diff(variation(volume), t)
    ) / volume.subs(epsilon, 0)
    reconstructed_density = (
        density_rate + s.diff(variation(energy), t)
        + s.diff(auxiliary.subs(epsilon, 0) * variation(auxiliary), t) / 3
    )
    direct_density = s.diff(variation(density + energy + auxiliary**2 / 6), t)
    result = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "original_weighted_momentum_mean_rate_matches_direct_coordinate_solve": (
            direct == s.Matrix.vstack(*reconstructed, constant_time)
            and sum((w * r for w, r in zip(omega, reconstructed)), s.zeros(2, 1)) == eta_time
            and constant_time != s.zeros(2, 1)
        ),
        "differentiated_curvature_current_retains_both_coefficient_drifts": (
            s.expand(differentiated_current - reconstructed_current) == 0
            and s.expand(s.diff(variation(s.diff(curvature, x) * s.diff(h, x)), t)) != 0
            and s.expand(s.diff(variation(s.diff(frame, x) * pi), t)) != 0
        ),
        "conserved_density_and_regulator_rate_match_compatible_canonical_density": (
            s.simplify(reconstructed_density - direct_density) == 0
            and s.simplify(s.diff(variation(volume), t)) != 0
            and s.diff(auxiliary.subs(epsilon, 0) * variation(auxiliary), t) != 0
        ),
        "actual_tangent_input_closes_potential_only_and_keeps_other_work_open": (
            result["complete_added_force_potential_row_H1_upper"] == "1e18840"
            and result["remaining_original_ordinary_and_second_force_source_work"] == "OPEN"
            and result["numerical_duration_and_coupling_error"] == "OPEN"
        ),
    }, {"scope": "EXACT_WEIGHTED_MOMENTUM_CURVATURE_AND_CONSERVED_DENSITY_RATE_CONTROLS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
