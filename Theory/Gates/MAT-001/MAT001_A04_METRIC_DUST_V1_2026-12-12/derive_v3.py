"""Conserved comoving dust on the unchanged M4 P0-B quadratic action."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[4]
SOURCE = "Analysis/MAT/MAT-001/PKM1_METRIC_HOST/outputs/m4_actual_source_kernel_v3_20261105/receipt.json"


def calculate():
    pins = json.loads(Path(__file__).with_name("inputs_v3.json").read_bytes())
    for path, digest in pins.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    block = json.loads((ROOT / SOURCE).read_bytes())["nonzero_mode"]
    M, H, r, mu, q, CJ, a0 = s.symbols("M H rho mu q CJ a0", positive=True)
    v, V, Vr, Vrr, E, j, tau = s.symbols("rho_dot V V_rho V_rhorho delta_e j tau", real=True)
    names = {x.name: x for x in (M, H, r, mu, q, CJ, v, V, Vr, Vrr, E, j, tau)}
    x = s.Matrix(s.symbols("R delta_rho", real=True))
    w = s.Matrix(s.symbols("Rdot delta_rhodot", real=True))
    acc = s.Matrix(s.symbols("Rddot delta_rhoddot", real=True))

    def mat(key):
        return s.Matrix([[s.sympify(e, locals=names) for e in line] for line in block[key]]).subs(CJ, 2*M)

    K, D, F, C, Bv, Bx = [mat(key) for key in ("K", "D", "F", "C", "B_velocity", "B_field")]
    sv, sx = [mat(key).subs({j: 0, tau: 0}) for key in ("source_velocity", "source_field")]
    flow = {H: -(v*v+r*r*mu*mu)/(2*M), r: v, mu: -(3*H+2*v/r)*mu,
            q: -H*q, v: -3*H*v+r*mu*mu-Vr, V: Vr*v, Vr: Vrr*v, E: -3*H*E}
    event = {v: 0, Vr: r*mu**2, V: 3*M*H**2-r*r*mu*mu/2}

    def dot(expr, additional=None):
        return sum(s.diff(expr, u)*du for u, du in (flow | (additional or {})).items())

    def canon(expr):
        return s.factor(expr.subs(event))

    def at(mat):
        return mat.applyfunc(canon)

    def iszero(mat):
        return mat.applyfunc(s.factor) == s.zeros(*mat.shape)

    dressed = sx - sv.applyfunc(dot) - 3*H*sv
    force = at(dressed)
    mass = at(D.applyfunc(dot)+3*H*D-F)
    damp = at(K.applyfunc(dot)+3*H*K+D-D.T)
    kinetic = at(K)
    ds = (D+D.T)/2
    fe = at(F-ds.applyfunc(dot)-3*H*ds)
    constraint_source = s.Matrix([-E, 0])
    aux = -C.inv()*(Bv*w+Bx*x+constraint_source)
    alpha, shear = aux
    beta = shear/q**2
    phi = canon(alpha+dot(beta, dict(zip(x.col_join(w),w.col_join(acc)))))
    psi = canon(-x[0]-H*beta)
    zero_state = dict.fromkeys(x.col_join(w), s.S.Zero)
    eq_acc = (kinetic.inv()*(force-damp*w-mass*x)).applyfunc(s.factor)
    on_shell_phi = s.factor(phi.subs(dict(zip(acc,eq_acc)), simultaneous=True))
    zero_phi = s.factor(on_shell_phi.subs(zero_state))
    zero_psi = s.factor(psi.subs(zero_state))
    balanced_x = (mass.inv()*force).applyfunc(s.factor)
    balance_state = dict(zip(x, balanced_x)) | dict.fromkeys(w.col_join(acc), s.S.Zero)
    balance_phi = s.factor(phi.subs(balance_state, simultaneous=True))
    balance_psi = s.factor(psi.subs(balance_state, simultaneous=True))
    enhancement = s.factor((-2*M*q*q/E)*balance_phi-1)
    u = s.Symbol("u", nonnegative=True)  # u=sqrt(Y), one-sided expansion
    j_b = -2*a0**2*(u/a0-s.log(1+u/a0))
    coefficients = [s.simplify(s.diff(j_b,u,n).subs(u,0)/s.factorial(n)) for n in range(4)]
    zero_acc = eq_acc.subs(zero_state)
    # At x=w=0 the derivative of every state-dependent coefficient multiplies
    # zero. Only the derivative of the velocity survives in the excess metric.
    excess = s.factor(psi + E/(2*M*q*q))
    excess_rate = s.factor((s.Matrix([excess]).jacobian(w)*zero_acc)[0])
    expected_excess_rate = E*r*r*mu*mu/(4*H*M*M*q*q)
    determinant = s.factor(mass.det())
    fixture = {M: 1, H: s.Rational(2,3), r: 1, mu: 1, q: 4, Vrr: 2, E: 3}
    fixture_x = balanced_x.subs(fixture)
    fixture_aux = at(aux).subs(balance_state, simultaneous=True).subs(fixture)
    fixture_source = at(Bx).subs(fixture)*fixture_x+constraint_source.subs(fixture)
    checks = {
        "conserved_dust_energy_momentum_Ward": s.factor(flow[E]+3*H*E)==0,
        "finite_q_constraint_elimination": iszero(C*aux+Bv*w+Bx*x+constraint_source),
        "dust_contact_action_zero": s.factor((constraint_source.T*C.inv()*constraint_source)[0])==0,
        "time_differentiated_dust_source": iszero(force-s.Matrix([E*r*r*mu*mu/(2*M*H*H),0])),
        "omitted_velocity_source_derivative_rejected": not iszero(at(sx)-force),
        "exact_euler_jet_matches_traceless_metric_row": s.factor(on_shell_phi-psi)==0,
        "zero_state_direct_metric_is_newton": s.factor(zero_phi+E/(2*M*q*q))==0 and zero_phi==zero_psi,
        "event_balance_has_isotropic_metric": s.factor(balance_phi-balance_psi)==0,
        "event_balance_fixture_has_nonzero_determinant": mass.det().subs(fixture)!=0,
        "event_balance_fixture_original_constraint": iszero(at(C).subs(fixture)*fixture_aux+fixture_source),
        "event_balance_fixture_original_euler": iszero(mass.subs(fixture)*fixture_x-force.subs(fixture)),
        "exact_newton_event_balance": enhancement==0,
        "unique_balance_off_radial_degeneracy": s.factor(determinant-r*r*mu*mu*q*q*(Vrr-mu*mu+q*q)/H**2)==0,
        "evolving_state_initial_excess_rate": s.factor(excess_rate-expected_excess_rate)==0,
        "initial_excess_rate_requires_sourced_evolution": excess_rate!=0,
        "local_gr_coefficient_at_high_q": s.limit(enhancement,q,s.oo)==0,
        "same_quadratic_different_nonlinear_coefficient": coefficients==[0,0,-1,2/(3*a0)],
        "nonlinear_coefficient_has_inverse_acceleration_dimension": s.simplify(a0*coefficients[3])==s.Rational(2,3),
    }
    return {
        "checks": {name: bool(value) for name,value in checks.items()},
        "dust_source_event": list(map(str,force)),
        "static_jet_matrix": [[str(s.factor(mass[i,col])) for col in range(2)] for i in range(2)],
        "retained_symmetric_coordinate": [[str(fe[i,col]) for col in range(2)] for i in range(2)],
        "constraint_det": str(s.factor(C.det())),
        "zero_state_phi": str(zero_phi),
        "on_shell_phi": str(on_shell_phi),
        "on_shell_psi": str(psi),
        "balance": list(map(str,balanced_x)),
        "balance_phi": str(balance_phi),
        "balance_psi": str(balance_psi),
        "balance_fractional_newton_correction": str(enhancement),
        "hypothesis_extra_instantaneous_dust_force": "REJECTED_ON_REGISTERED_EVENT_BALANCE" if enhancement==0 else "NONZERO_IN_EVENT_BALANCE",
        "static_jet_determinant": str(determinant),
        "zero_initial_perturbation_acceleration": list(map(str,zero_acc)),
        "initial_evolving_Psi_excess_derivative": str(excess_rate),
        "initial_fractional_excess_derivative_relative_to_Psi_N": str(s.factor(-2*M*q*q*excess_rate/E)),
        "leading_large_q_correction_coefficient": str(s.factor(s.limit(q**4*enhancement,q,s.oo))),
        "large_q_curvature_balance": str(s.factor(s.limit(q*q*balanced_x[0]/E,q,s.oo))),
        "numeric_fixture_fractional_correction": str(enhancement.subs(fixture)),
        "J_coefficients_in_sqrt_Y": list(map(str,coefficients)),
        "physical_static_pole": "UNESTABLISHED_DOMAIN",
        "matching": "NOT_IDENTIFIED",
        "review_status": "DEFERRED",
        "physics_pass": False,
        "gate_effect": "NONE",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--out", type=Path)
    action.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = calculate()
    payload = (json.dumps(result, sort_keys=True, indent=2)+"\n").encode()
    if args.out:
        with args.out.open("xb") as f:
            f.write(payload)
    else:
        assert args.verify.read_bytes() == payload, "Receipt differs"
    failures = [name for name, value in result["checks"].items() if not value]
    print(json.dumps({"checks": len(result["checks"]), "failed": failures}))
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())

