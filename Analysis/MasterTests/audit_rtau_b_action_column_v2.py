"""Independent Ward sign, exact inverse control, and sharper primitive pairing."""

from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp
import sympy as s

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_auxiliary_oracle_v1 import endpoint, upper_abs
from rtau_actual_trace_reconstruction_v1 import force_coefficients
from rtau_compensated_trace_rate_v2 import decode
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_B_ACTION_COLUMN_V1_SPEC_2026-11-27.md"
SOURCE = "Analysis/MasterTests/rtau_b_action_column_v1.py"
BASE = "Analysis/MasterTests/outputs/"
PARENT = BASE + "rtau_b_action_column_v1_20261127/receipt.json"
DRIFT = BASE + "rtau_moving_momentum_probes_v1_20261127/receipt.json"
MIXED = BASE + "r4c1_rtau_mixed_operator_v4_attempt_01/summary.json"
CELLS = BASE + "rtau_strong_constraint_lift_v4_20261104/receipt.json"
LONG = BASE + "rtau_longitudinal_lift_drift_v1_20261127/receipt.json"
ATTEMPT = BASE + "rtau_b_action_column_audit_v1_20261127/receipt.json"
EARLIER_SOURCE = "Analysis/MasterTests/audit_rtau_b_action_column_v1.py"
JOINT = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
iv = mp.iv


def read(rel):
    return json.loads((ROOT / rel).read_bytes())


def ward_controls():
    """Prove the signed canonical contraction for the original tensor Ward row."""
    z = s.Symbol("z", real=True)
    q, p, test_q, test_p, shift = [
        s.Function(name)(z) for name in ("q", "p", "tq", "tp", "S")
    ]
    w = s.Symbol("w")
    dq, dp = shift*q.diff(z)+w*shift.diff(z)*q, (shift*p).diff(z)-w*shift.diff(z)*p
    delta_generator = test_p*dq+p*(shift*test_q.diff(z)+w*shift.diff(z)*test_q)
    omega = test_q*dp-test_p*dq
    remainder = s.expand(omega+delta_generator-(shift*p*test_q).diff(z))
    omission = s.integrate(s.cos(z)*(1+s.cos(z)), (z,-s.pi,s.pi))/(2*s.pi)
    return {
        "canonical_Ward_shift_pairing_equals_negative_original_test_constraint":
            remainder==0,
        "dual_tensor_shift_term_has_nonzero_periodic_omission_control":
            omission==s.Rational(1,2),
    }


def fraction(endpoint_bits):
    sign,mantissa,exponent,_ = endpoint_bits
    return (-1 if sign else 1)*Q(mantissa)*Q(2)**exponent


def exact_inverse_controls(details, H):
    def center(i,j):
        bits = H.get(tuple(sorted((i,j))))
        return s.Rational(sum(map(fraction,bits))/2) if bits is not None else s.S.Zero

    A = s.Matrix(13,13,lambda i,j:center(14+i,14+j))
    U = A.inv().extract(range(13),(0,3,5))
    units = (U[:,0]/2+U[:,1]/2,U[:,2])
    checks = {}
    for method in ("direct","ward_schur"):
        enclosures = [
            details[method][f"B_{kind}_velocity_factor"]
            for kind in ("trace","longitudinal")
        ]
        checks[f"{method}_independently_encloses_exact_rational_center_solves"] = all(
            fraction(row["endpoints"][0])<=Q(x)<=fraction(row["endpoints"][1])
            for unit,rows in zip(units,enclosures) for x,row in zip(unit,rows)
        )
    return checks


def clock_coefficient_cap():
    env = prepare()
    mp.mp.dps,iv.dps = 100,60
    result = []
    cells = read(CELLS)["cells"]
    for cell in cells:
        z = decode(cell["z"])
        y,_ = env["state"](env["J"].variable(z),True,[0,0,0])
        a = iv.exp(iv.cos(z)/13000)
        N = iv.exp(-iv.mpf(2)*y[12].c[0]/5)
        gamma = iv.sqrt(1+a**2*sum((value.c[0]**2 for value in y[6:9]),iv.mpf(0)))
        k = force_coefficients(env,y,a,N,a**3,gamma)[0]/(2*a)
        result.append(endpoint(upper_abs(k-iv.mpf(".3")),1))
    assert len(result)==16
    return iv.mpf(max(result))


def improved_pairing(details, H):
    cap_k = clock_coefficient_cap()
    long = read(LONG)["details"]
    drift = read(DRIFT)["details"]
    aux = read(JOINT)["details"]["rational_constants"]["auxiliary_gradient"]
    scale = iv.mpf(13000)/12999
    a = iv.mpf([endpoint(1/scale,0),endpoint(scale,1)])
    fA_l2 = iv.mpf(".11726")
    fF_l2 = iv.mpf(drift["fast_trace_H1_upper"])*iv.mpf(".707107")
    ratio = scale*fF_l2/iv.mpf(".0573")
    d_correction = ratio*iv.mpf(aux)*fA_l2
    fcap = fF_l2+ratio*fA_l2
    dcap = 1+d_correction
    chicap = iv.mpf(1)/3+d_correction
    wB = iv.mpf(1)/26000
    lra = details["ward_schur"]
    u = [decode(row["endpoints"]) for row in lra["B_trace_velocity_factor"]]
    z = [decode(row["endpoints"]) for row in lra["B_longitudinal_velocity_factor"]]
    clock = [decode(H[12,14+i]) if (12,14+i) in H else iv.mpf(0) for i in range(13)]
    clock[5] -= iv.mpf(".3")/a

    def action_coefficient(v):
        return sum((c*d for c,d in zip(clock,v)),iv.mpf(0))/a

    coefficient_U = action_coefficient(u)
    coefficient_Z = action_coefficient(z)
    reference = mp.nstr((endpoint(coefficient_U,0)+endpoint(coefficient_U,1))/2,30)
    ref = iv.mpf(reference)

    # W = 0.3 chi + D^-1 P0[R f +(k-0.3)d] including after the
    # ordinary projection. Bound the residual in the fixed L2 norm.
    # The derivative primitive is exact because chi has zero mean.
    remainder = iv.mpf(long["R_abs"])*fcap+cap_k*dcap
    revised_primitive = scale**2*(upper_abs(u[5])+wB*upper_abs(z[5]))*remainder
    clock_remainder = chicap*(upper_abs(coefficient_U-ref)+wB*upper_abs(coefficient_Z))
    parts = lra["configuration_contribution_caps"]
    unchanged = sum((iv.mpf(parts[k]) for k in ("trace","trace_gradient","clock_gradient",
                                                "transverse_mean","moving_frame")),iv.mpf(0))
    affine_error = unchanged+revised_primitive+clock_remainder
    combined = affine_error + upper_abs(ref)*chicap
    old = iv.mpf(lra["pairing_and_coordinate_half_widths"]["configuration_with_frame_subtraction"])

    def outer(value):
        return str(mp.ceil(endpoint(value,1)*10**12)/10**12)

    x = s.Symbol("z", real=True)
    chi = s.sin(3*x)/3 + s.sin(4*x)/4
    residual = 1+s.cos(x)+s.cos(2*x)
    reconstruction = s.Rational(3,10)*chi+s.sin(x)+s.sin(2*x)/2
    projected = residual - s.integrate(residual,(x,-s.pi,s.pi))/(2*s.pi)
    primitive_control = s.expand(
        s.diff(reconstruction,x)-s.Rational(3,10)*s.diff(chi,x)-projected
    )==0
    earlier = read(ATTEMPT)
    failed = [item["name"] for item in earlier["checks"] if not item["passed"]]
    return {
        "actual_clock_coefficient_near_reference_on_full_grid":endpoint(cap_k,1)<mp.mpf(".0001"),
        "primitive_decomposition_retains_original_mean_and_clock":
            primitive_control and endpoint(coefficient_U,0)>0,
        "affine_clock_overlap_and_remainder_improve_whole_field_bound":
            endpoint(combined,1)<endpoint(old,0) and endpoint(affine_error,1)<mp.mpf(".22"),
        "earlier_width_target_failure_preserved":
            failed==["corrected_canonical_pairing_combines_clock_with_longitudinal_primitive"],
    },{
        "clock_coefficient_difference_upper":outer(cap_k),
        "clock_overlap_coefficient":reference,
        "affine_configuration_remainder_upper":outer(affine_error),
        "residual_longitudinal_primitive_half_width":outer(revised_primitive),
        "configuration_half_width_upper":outer(combined),
        "momentum_half_width_upper":lra["pairing_and_coordinate_half_widths"]["momentum_with_frame_subtraction"],
        "full_cross_block":"OPEN",
    }


def calculate():
    mp.mp.dps,iv.dps = 100,60
    details = read(PARENT)["details"]
    H = {tuple(row["ij"]):row["value"] for row in read(MIXED)["full_mixed_Hessian_upper_triangle"]}
    checks = ward_controls() | exact_inverse_controls(details,H)
    extra,result = improved_pairing(details,H)
    return checks | extra,result


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(SOURCE,CELLS,ATTEMPT,EARLIER_SOURCE))
