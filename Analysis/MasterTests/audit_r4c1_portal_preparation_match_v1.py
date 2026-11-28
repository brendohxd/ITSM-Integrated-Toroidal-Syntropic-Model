"""Independent quadratic-generator and exact elimination checks."""
from pathlib import Path

import sympy as sp

import test_01_r4c1_b1_propagator_v1 as bg
from r4c1_portal_preparation_match_v1 import BASE, ROOT, TWO_TIME, load, record


SELF = Path(__file__).relative_to(ROOT).as_posix()
PARENT = BASE + "r4c1_portal_preparation_match_v1_20261129/receipt.json"
SOURCES = (
    TWO_TIME,
    "Analysis/MasterTests/test_01_r4c1_b1_propagator_v1.py",
    bg.PARENT, bg.DRIFT, bg.INSTANT,
)


def calculate():
    variables, wave, flow, initial, generator, _, _ = bg.symbolic_inputs()
    _, _, u, v, r, _, vd, _, _, _, _ = variables
    x, y, z = sp.symbols("x y z", nonnegative=True)
    magnitude = {u**2: x, r**2: y, vd**2: z}
    seed = dict(zip(variables, initial))
    free = {key: val for key, val in seed.items() if key not in (u, r, vd)}
    G = generator.subs(wave, 4)
    time = lambda value: sum(value.diff(key) * rate for key, rate in zip(variables, flow))
    # Compute the on-diagonal velocity rates through the quadratic generator;
    # keep the angular derivative of the radial readout.
    jets = []
    for row in (16, 18):
        step = G[:, row]
        jet = G[row, :] * step
        result = jet[0] + time(G[row, row])
        if row == 16:
            result += 3 * vd / u * G[17, 16] - 3 * vd**2 / u**2
        jets.append(sp.cancel(result.subs(free).subs(magnitude)))
    data = load(PARENT)["details"]
    expected = [sp.sympify(data[f"matched_diagonal_jet_3_{name}"],
                           locals={"x": x, "y": y, "z": z}) for name in ("radial", "reservoir")]
    constraints = sp.sympify(data["friedmann_guard_polynomial"], locals={"x": x, "y": y, "z": z})
    ref = {x: 1, y: 1, z: 1}
    z_match = sp.solve(expected[1] - expected[1].subs(ref), z)[0]
    radial_match = sp.cancel(expected[0] - expected[0].subs(ref)).subs(z, z_match)
    y_match = sp.solve(radial_match, y)[0]
    eliminated = sp.factor(constraints.subs(z, z_match).subs(y, y_match))
    poles = sp.factor(sp.fraction(eliminated)[1])
    quintic = sp.Poly(sp.cancel(sp.fraction(eliminated)[0] / (x-1)), x)
    first = (sp.Rational(4188, 1000), sp.Rational(4189, 1000))
    second = (sp.Rational(4343, 1000), sp.Rational(4344, 1000))
    y_num, y_den = sp.fraction(sp.factor(y_match))
    Dy = sp.Poly(y_num.diff(x), x)
    sustained = time((G[18, :] * G[:, 18])[0] + time(G[18, 18]))
    signed_difference = sp.simplify(sustained.subs({**seed, r: -1}) - sustained.subs(seed))
    return {
        "independent_quadratic_generator_gives_both_exact_diagonals": all(
            sp.cancel(e-a) == 0 for e, a in zip(expected, jets)
        ),
        "separate_Sturm_count_detects_only_two_positive_nonreference_roots": (
            quintic.count_roots(0, sp.oo) == 2
            and quintic.count_roots(*first) == 1 and quintic.count_roots(*second) == 1
        ),
        "both_positive_nonreference_roots_require_negative_reservoir_square": (
            all(Dy.eval(a) > 0 and y_num.subs(x, a) > 0 and y_den.subs(x, b) < 0
                for a, b in (first, second))
            and Dy.diff().eval(first[0]) > 0 and Dy.diff().diff().eval(0) > 0
        ),
        "pole_is_not_a_solution_of_original_radial_matching": (
            poles.subs(x, sp.Rational(22, 5)) == 0
            and sp.cancel(x * radial_match).subs(x, sp.Rational(22, 5)) != 0
            and not sp.cancel(x * radial_match).subs(x, sp.Rational(22, 5)).has(y)
        ),
        "separate_quadratic_generator_resolves_the_reservoir_sign": (
            signed_difference == sp.Rational(12958, 1925)
        ),
    }, {"excluded_x_intervals": [[str(a), str(b)] for a, b in (first, second)],
        "injection_time_diagonal_derivative_sign_difference": str(signed_difference)}


if __name__ == "__main__":
    record(calculate, SELF, PARENT, SOURCES)
