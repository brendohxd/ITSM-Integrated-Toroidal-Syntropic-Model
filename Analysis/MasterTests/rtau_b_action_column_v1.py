"""Enclose the prepared B column by full Euler and reduced Legendre routes."""

from pathlib import Path
import json

import mpmath as mp
import sympy as s

from rtau_actual_auxiliary_oracle_v1 import endpoint, upper_abs
from rtau_actual_trace_reconstruction_v1 import report
from rtau_compensated_trace_rate_v2 import decode, interval_inverse
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_B_ACTION_COLUMN_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_moving_momentum_probes_audit_v1_20261127/receipt.json"
DRIFT = BASE + "rtau_moving_momentum_probes_v1_20261127/receipt.json"
MIXED = BASE + "r4c1_rtau_mixed_operator_v4_attempt_01/summary.json"
MOMENTUM = BASE + "rtau_trace_momentum_drift_v2_20261109/receipt.json"
LONG = BASE + "rtau_longitudinal_lift_drift_v1_20261127/receipt.json"
JOINT = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
PAIR = BASE + "rtau_density_symplectic_pair_v2_20261127/receipt.json"
FAST = BASE + "rtau_constrained_fast_test_lift_v2_20261127/receipt.json"
INPUTS = (DRIFT, MIXED, MOMENTUM, LONG, JOINT, PAIR, FAST)
N = 13
KEEP = (0, 3, 5)
REST = tuple(i for i in range(N) if i not in KEEP)
iv = mp.iv


def read(rel):
    return json.loads((ROOT / rel).read_bytes())


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), iv.mpf(0))


def maximum(values):
    return iv.mpf(max(endpoint(x, 1) for x in values))


def outside(value):
    """Upper decimal bound; do not use the midpoint of an interval."""
    return str(mp.ceil(endpoint(value * 10**16, 1)) / 10**16)


def source_weighted_bounds(A, E, V):
    """Independently derive the action velocity from the eliminated blocks."""
    def block(rows, cols):
        return [[A[i][j] for j in cols] for i in rows]

    rr, rs, sr = block(REST, REST), block(REST, KEEP), block(KEEP, REST)
    solve_rr, rest_defect, _ = interval_inverse(rr)
    propagated = [solve_rr(list(r)) for r in zip(*rs)]
    schur = [[A[i][j] - dot(sr[k], propagated[l]) for l, j in enumerate(KEEP)]
             for k, i in enumerate(KEEP)]
    solve_ss, kept_defect, _ = interval_inverse(schur)

    def solve(p):
        assert all(endpoint(p[i], 0) == endpoint(p[i], 1) == 0 for i in REST)
        selected = solve_ss([p[i] for i in KEEP])
        rest = [-dot(row, selected) for row in zip(*propagated)]
        columns = dict(zip(KEEP, selected)) | dict(zip(REST, rest))
        return [columns[i] for i in range(N)]

    return solve(E), solve(V), rest_defect, kept_defect


def data_blocks():
    mixed = read(MIXED)
    assert mixed["passed"] == mixed["total"] and "entire 2pi circle" in mixed["enclosure_domain"]
    H = {tuple(row["ij"]): decode(row["value"]) for row in mixed["full_mixed_Hessian_upper_triangle"]}

    def get(i, j):
        return H.get(tuple(sorted((i, j))), iv.mpf(0))

    A = [[get(14+i, 14+j) for j in range(N)] for i in range(N)]
    C = [[get(14+i, j) for j in range(14)] for i in range(N)]
    D = [[get(14+i, 28+j) for j in range(14)] for i in range(N)]
    aux_zero = all(tuple(sorted((i+14, j))) not in H for i in range(N) for j in (13, 41))
    clock_split = all(tuple(sorted((i+14, 26))) not in H for i in range(12))
    return A, C, D, aux_zero, clock_split


def weak_action_bounds(U, Z, C, D):
    """Bound both reconstructed test contractions, with the mean terms explicit."""
    main = read(DRIFT)["details"]
    drift = read(PARENT)["details"]
    long = read(LONG)["details"]
    joint = read(JOINT)["details"]["rational_constants"]
    pair = read(PAIR)["details"]["symplectic_pairing_interval"]
    fast = read(FAST)["details"]["ordinary_orthogonalized_pairing_interval"]
    cells = read(MOMENTUM)["cell_enclosures"]

    scale = iv.mpf(13000) / 12999
    a = iv.mpf([endpoint(1/scale, 0), endpoint(scale, 1)])
    a_z_log = iv.mpf([-1, 1])/13000
    cap_f_a = iv.mpf("0.11726")
    cap_f_f = iv.mpf(main["fast_trace_H1_upper"])
    p_a = iv.mpf(joint["auxiliary_gradient"])
    inv_pair = 1 / iv.mpf(pair[0])
    tol_sqrt = iv.mpf("0.707107")
    norm_f_f = cap_f_f * tol_sqrt
    m_over_omega = scale * norm_f_f * inv_pair
    l_over_omega = scale * p_a * cap_f_a * inv_pair / 3
    norm_f = norm_f_f + m_over_omega * cap_f_a
    norm_f_z = cap_f_f + m_over_omega * iv.mpf("0.317")
    norm_d = 1 + m_over_omega * p_a * cap_f_a
    norm_chi = iv.mpf(1)/3 + m_over_omega * p_a * cap_f_a
    norm_WB = iv.mpf(1)/26000
    norm_WG = (iv.mpf(1)/29000 + iv.mpf(2)/31000)/6
    norm_WX = iv.mpf(long["R_abs"])*norm_f + iv.mpf(long["pi_over_2a_abs"])*norm_d

    # Keep all three original metric-momentum local parts. The old cells
    # store respectively p_x, p_y, and (p_hxx+p_hyy)/2.
    local = [iv.mpf(0)] * N
    for j, sign, index in ((0, -1, 2), (1, -1, 4), (2, 1, 5)):
        bounds = [sign * decode(cell["p"][j]) for cell in cells]
        local[index] = iv.mpf([min(endpoint(x, 0) for x in bounds),
                               max(endpoint(x, 1) for x in bounds)])
    Ctrace = [r[0]+r[3] for r in C]
    Dtrace = [r[0]+r[3] for r in D]
    Cclock = [r[12] for r in C]
    Dclock = [r[12] for r in D]
    mean_sensitive = [v+2*a_z_log*w-p/a**2 for v,w,p in zip(Ctrace,Dtrace,local)]
    loc_U, loc_Z = dot(mean_sensitive, U), dot(mean_sensitive, Z)
    loc_reference = iv.mpf(str((endpoint(loc_U, 0)+endpoint(loc_U, 1))/2))
    F_tr = scale * norm_f * (upper_abs(loc_U-loc_reference)+norm_WB*upper_abs(loc_Z))
    F_dtr = scale * norm_f_z * (upper_abs(dot(Dtrace,U))+norm_WB*upper_abs(dot(Dtrace,Z)))
    F_qclock = scale * norm_chi * (upper_abs(dot(Cclock,U))+norm_WB*upper_abs(dot(Cclock,Z)))
    F_dclock = scale * norm_d * (upper_abs(dot(Dclock,U))+norm_WB*upper_abs(dot(Dclock,Z)))
    norm_v = [scale*(upper_abs(u)+norm_WB*upper_abs(z)) for u,z in zip(U,Z)]
    F_primitive = scale * norm_v[5] * norm_WX
    # Include both transverse original weighted mean normalizers.
    F_mean = scale**4*norm_f*sum((norm_v[i]*upper_abs(local[i]) for i in (2, 4)),iv.mpf(0))
    # The original longitudinal momentum mean is zero by odd parity.
    # Do not replace W by its unweighted free input and drop the primitive.
    F_action = F_tr+F_dtr+F_qclock+F_dclock+F_primitive+F_mean
    B_self = scale**2 * (
        upper_abs((U[0]+U[3])/2)
        + norm_WB * (upper_abs((Z[0]+Z[3])/2)+upper_abs(U[5]))
        + norm_WB**2 * upper_abs(Z[5]))
    G_action = norm_WG*scale*norm_v[5] + l_over_omega*B_self
    F_moving = iv.mpf(drift["B_to_Fperp_moving_pair_abs_upper"])
    F_total, G_total = F_action+F_moving, G_action
    caps = {
        "configuration_action": F_action, "momentum_action": G_action,
        "configuration_with_frame_subtraction": F_total,
        "momentum_with_frame_subtraction": G_total,
        "coordinate_F_with_frame_subtraction": G_total/iv.mpf(fast[0]),
        "coordinate_G_with_frame_subtraction": F_total/iv.mpf(fast[0]),
    }
    parts = {
        "trace": F_tr, "trace_gradient": F_dtr, "clock": F_qclock,
        "clock_gradient": F_dclock, "longitudinal_primitive": F_primitive,
        "transverse_mean": F_mean, "moving_frame": F_moving,
    }
    return caps,{key:outside(val) for key,val in parts.items()}


def identity_controls():
    """The independent reduced mixed Hessian has the Euler pairing's sign."""
    z = s.Symbol("z", real=True)
    A = s.Matrix([[2, s.sin(z)/3, s.Rational(1,5)], [s.sin(z)/3, 3, s.cos(z)/4],
                  [s.Rational(1,5), s.cos(z)/4, 4]])
    C = s.Matrix([[1,s.cos(z)], [0,2], [1,1]])
    D = s.Matrix([[0,1], [s.sin(z),0], [1,1]])
    q = s.Matrix([1+s.sin(z), 2+s.cos(z)])
    p = s.Matrix([1,s.cos(z),2])
    b = s.Matrix([1,0,0])
    v = A.inv()*b
    # First form varies the full Euler rates; retain the periodic divergence.
    euler = (q.T*(C.T*v-(D.T*v).diff(z))-p.T*v)[0]
    weak = ((C*q+D*q.diff(z)-p).T*v)[0]
    flux = (q.T*D.T*v)[0]
    selected = A[:1,:1] - A[:1,1:]*A[1:,1:].inv()*A[1:,:1]
    u = selected.inv()*b[:1,:]
    reduced_v = u.col_join(-A[1:,1:].inv()*A[1:,:1]*u)
    legendre = -((p-C*q-D*q.diff(z)).T*reduced_v)[0]
    point = {z: 0}
    return {
        "direct_euler_plus_periodic_flux_equals_mixed_legendre_form":
            s.trigsimp(s.cancel(euler+flux.diff(z)-weak)) == 0,
        "reduced_fixture_retains_mixed_velocity_and_nonzero_means":
            s.simplify((weak-legendre).subs(point)) == 0
            and (legendre-((C*q+D*q.diff(z)-p).T*u.col_join(s.zeros(2,1)))[0]).subs(point) != 0,
        "omitted_spatial_flux_rejected": flux.diff(z).subs(point) != 0,
    }


def calculate():
    mp.mp.dps, iv.dps = 100, 60
    A,C,D,aux_zero,clock_split = data_blocks()
    zero = iv.mpf(0)
    b = [iv.mpf(".5") if i in (0, 3) else zero for i in range(N)]
    zz = [iv.mpf(int(i==5)) for i in range(N)]
    solve, primal_defect, _ = interval_inverse(A)
    Ud, Zd = solve(b), solve(zz)
    Us, Zs, rest_defect, kept_defect = source_weighted_bounds(A,b,zz)
    solve_groups = {"direct": (Ud,Zd), "ward_schur": (Us,Zs)}
    checks = identity_controls()
    checks["auxiliary_has_no_temporal_mixed_columns_in_original_export"] = aux_zero
    checks["pure_metric_B_has_exact_zero_clock_velocity_at_fixed_shift"] = clock_split
    checks["both_actual_inverse_certificates_contract"] = all(
        endpoint(x,1)<1 for x in (primal_defect,rest_defect,kept_defect))
    checks["actual_named_velocity_columns_overlap_in_both_routes"] = all(
        max(endpoint(a,0),endpoint(b,0))<=min(endpoint(a,1),endpoint(b,1))
        for a,b in zip(Ud+Zd,Us+Zs))
    outputs = {}
    for key,(u,z) in solve_groups.items():
        u[12],z[12] = zero,zero
        caps,contributions = weak_action_bounds(u,z,C,D)
        outputs[key] = {
            "pairing_and_coordinate_half_widths":{name:outside(val) for name,val in caps.items()},
            "configuration_contribution_caps":contributions,
            "B_trace_velocity_factor":[report(x) for x in u],
            "B_longitudinal_velocity_factor":[report(x) for x in z],
        }
        checks[f"{key}_finite_registered_configuration_half_width"] = endpoint(
            caps["configuration_with_frame_subtraction"],1)<5
        checks[f"{key}_finite_registered_momentum_half_width"] = endpoint(
            caps["momentum_with_frame_subtraction"],1)<mp.mpf(".0001")
    return checks,{
        **outputs,
        "interval_inverse_defects": {
            "original":outside(primal_defect), "schur_rest":outside(rest_defect),
            "schur_kept":outside(kept_defect),
        },
        "entries": "SYMMETRIC_CERTIFIED_ENCLOSURES_BOTH_SIGNS_UNRESOLVED",
        "background_and_global_terms": "ORIGINAL_COEFFICIENTS_MEANS_CHARGES_AND_WARD_PAIRING",
        "comparison_complete":"B_COLUMN_PREPARED_EVENT_COARSE_ONLY",
        "full_cross_block":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, INPUTS)
