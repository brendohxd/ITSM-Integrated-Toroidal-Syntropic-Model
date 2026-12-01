"""Independent quadratic-generator and global preparation exclusion audit."""
from pathlib import Path

import sympy as sp

import test_01_r4c1_b1_propagator_v1 as action
from r4c1_portal_free_geometry_match_v1 import BASE, ROOT, RESULT, record
from r4c1_portal_probe_lift_v1 import load


SELF = Path(__file__).relative_to(ROOT).as_posix()


def calculate():
    variables, wave, flow, initial, generator, _, fields = action.symbolic_inputs()
    a, h, u, v, r, ud, vd, rd, p, psi, rho = variables
    seed = dict(zip(variables, initial))
    generator = generator.subs(wave, 4)
    flux = -fields[3, :].subs(wave, 4)/(sp.I*a)

    def along(value):
        return sum(value.diff(slot)*rate for slot, rate in zip(variables, flow))

    def observation(row):
        return row.applyfunc(along)+row*generator

    first = observation(flux)
    fixed = {key: seed[key] for key in (v, ud, h, rd, rho)}
    flux2 = [sp.factor(((first*generator[:, col])[0]+along(first[col])).subs(fixed))
             for col in (16, 18)]
    jump_rate = sp.factor(along(-rd/rho).subs(fixed))
    r_diag3 = (generator[18, 8]+(generator[18, 10:]*generator[10:, 18])[0]
               +along(generator[18, 18])).subs(fixed)
    s_diag3 = (generator[16, 6]+(generator[16, 10:]*generator[10:, 16])[0]
               +along(generator[16, 16])+3*vd*generator[17,16]/u-3*vd**2/u**2)
    # Independent Friedmann density from the archived background constraint.
    constraint = (sp.Rational(33, 10)*h*h-3*p*p/2-(r**4+3*r*r*(u*u+v*v))/28
                  -r*r-rd*rd/2-rho-(u*u+ud*ud+v*v+vd*vd)/2
                  -(u*u+v*v)**3/480-(u*u+v*v)**2/24).subs(fixed)
    reduced = sp.Matrix([*flux2, jump_rate, constraint, r_diag3])
    columns = (a, u, r, vd, p)
    jac = reduced.jacobian(columns).subs(seed).applyfunc(sp.simplify)
    determinant = sp.simplify(jac.det())
    without_jump = jac.extract((0, 1, 3, 4), (0, 2, 3, 4))
    slope = -without_jump.inv()*jac.extract((0, 1, 3, 4), (1,))

    # Beyond the chosen root, no other positive u can solve the squared
    # elimination on the interval allowed by the radial flux condition.
    y = (2341/u-21*u**4-280*u*u-1680)/360
    poly = sp.Poly(sp.cancel(360**3*u**3*(y*(10*y+15*u*u+140)**2-165**2)), u)
    targets = load(RESULT)["details"]
    backend = {"u0": u, "r0": r, "psi_dot": p, "a": a}
    expected = [sp.sympify(value, locals=backend) for value in targets["original_flux_second"]]
    expected_slope = sp.sympify(targets["reservoir_injection_number_slope"], locals=backend)
    return {
        "independent_geometry_free_quadratic_fluxes_and_injection_slope": (
            all(sp.cancel(actual-target) == 0 for actual, target in zip(flux2, expected))
            and sp.cancel(jump_rate-expected_slope) == 0
            and sp.cancel(first[18].subs({v: 0, ud: 0})-5*rd/44) == 0
        ),
        "diagonal_reference_values_and_independent_positive_scale_dependence": (
            sp.simplify(r_diag3.subs(seed)) == -sp.Rational(458209, 46200)
            and sp.simplify(s_diag3.subs(seed)) == -sp.Rational(9343, 770)
            and sp.cancel(a**3*sp.diff(r_diag3, a)-32) == 0
        ),
        "exact_sturm_count_for_all_physical_condensate_magnitudes": (
            poly.eval(1) == 0 and poly.count_roots(0, sp.Rational(2341, 1680)) == 1
        ),
        "full_reduced_rank_and_missing_jump_slope_deformation": (
            determinant != 0 and without_jump.det() != 0
            and sp.simplify(slope[1]+1) == -sp.Rational(151, 48)
        ),
        "original_clock_value_absent_from_reduced_action_generator_and_flux": (
            all(not value.has(psi) for value in (*generator, *flux, *flow))
            and reduced.diff(psi) == sp.zeros(5, 1)
        ),
    }, {
        "remaining_five_slot_jacobian_determinant": str(determinant),
        "d_ur_d_u_without_jump_slope_in_minimal_subset": str(sp.simplify(slope[1]+1)),
        "allowed_interval_Sturm_count": int(poly.count_roots(0, sp.Rational(2341, 1680))),
        "scope": "INDEPENDENT_QUADRATIC_ROWS_WITH_GLOBAL_STURM_AUDIT",
    }


if __name__ == "__main__":
    record(calculate, SELF, RESULT, (
        "Analysis/MasterTests/test_01_r4c1_b1_propagator_v1.py", action.PARENT, action.DRIFT, action.INSTANT,
    ))
