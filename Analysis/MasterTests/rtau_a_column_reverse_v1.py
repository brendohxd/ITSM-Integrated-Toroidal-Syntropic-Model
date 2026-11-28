"""Full-action A column and compatible first-jet reverse pairing at the prepared event."""

from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp
import sympy as s

from rtau_actual_auxiliary_oracle_v1 import endpoint, rational, upper_abs
from rtau_actual_trace_reconstruction_v1 import radius, report
from rtau_compensated_trace_rate_v2 import decode, interval_inverse
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
SPEC = "Theory/Gates/RES-001/RES001_RTAU_A_COLUMN_REVERSE_V1_SPEC_2026-11-28.md"
PARENT = BASE + "rtau_quartic_cofactor_audit_v1_20261128/receipt.json"
QUARTIC = BASE + "rtau_quartic_cofactor_v1_20261128/receipt.json"
BACTION = BASE + "rtau_b_action_column_audit_v2_20261127/receipt.json"
MOVING = BASE + "rtau_moving_momentum_probes_v1_20261127/receipt.json"
MIXED = BASE + "r4c1_rtau_mixed_operator_v4_attempt_01/summary.json"
PMOM = BASE + "rtau_trace_momentum_drift_v2_20261109/receipt.json"
LONG = BASE + "rtau_longitudinal_lift_drift_v1_20261127/receipt.json"
CLOCK = BASE + "rtau_clock_joint_trace_rate_v1_20261127/receipt.json"
RATE = BASE + "rtau_compensated_trace_rate_v2_20261127/receipt.json"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
PAIR = BASE + "rtau_density_symplectic_pair_v2_20261127/receipt.json"
FAST = BASE + "rtau_constrained_fast_test_lift_v2_20261127/receipt.json"
INPUTS = (QUARTIC,BACTION,MOVING,MIXED,PMOM,LONG,CLOCK,RATE,SOLVE,PAIR,FAST)
iv = mp.iv
N = 13
KEEP = (0,3,5)
REST = tuple(i for i in range(N) if i not in KEEP)
ACTIVE = (0,3,12,28,31,40)


def read(name):
    return json.loads((ROOT/name).read_bytes())


def details(name):
    return read(name)["details"]


def box(x):
    return iv.mpf(x)


def frac(x):
    q = Q(x)
    return rational(q.numerator,q.denominator)


def top(v):
    return endpoint(v,1)


def display(v):
    return str(mp.ceil(top(v)*10**12)/10**12)


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),box(0))


def product(matrix,vector):
    return [dot(row,vector) for row in matrix]


def abs_matrix(matrix):
    return [[upper_abs(value) for value in row] for row in matrix]


def pick(matrix,rows,columns):
    return [[matrix[i][j] for j in columns] for i in rows]


def schur_inverse(A):
    """Keep the actual rest-sector source rather than specializing to pure momentum."""
    RR, RS, SR = (pick(A,REST,REST),pick(A,REST,KEEP),pick(A,KEEP,REST))
    solve_rr, rr_defect, _ = interval_inverse(RR)
    response = list(zip(*(solve_rr(list(col)) for col in zip(*RS))))
    kept = [[A[i][k]-dot(SR[j],col) for k,col in zip(KEEP,zip(*response))]
            for j,i in enumerate(KEEP)]
    solve_ss, kept_defect, _ = interval_inverse(kept)

    def solve(source):
        free_rest = solve_rr([source[j] for j in REST])
        kept_source = [source[j]-feedback for j,feedback in zip(KEEP,product(SR,free_rest))]
        kept_result = solve_ss(kept_source)
        rest_result = [r-u for r,u in zip(free_rest,product(response,kept_result))]
        data = dict(zip(KEEP,kept_result)) | dict(zip(REST,rest_result))
        return [data[i] for i in range(N)]

    return solve,rr_defect,kept_defect


def inverse_columns(solve):
    return list(zip(*(solve([box(int(k==j)) for k in range(N)]) for j in range(N))))


def action_blocks():
    mixed = read(MIXED)
    H = {tuple(item["ij"]):decode(item["value"]) for item in mixed["full_mixed_Hessian_upper_triangle"]}

    def get(i,j):
        return H.get(tuple(sorted((i,j))),box(0))

    kinetic = [[get(i+14,j+14) for j in range(N)] for i in range(N)]
    mixed_v = [[get(i+14,j) for j in ACTIVE] for i in range(N)]
    spatial = [[get(i,j) for j in ACTIVE] for i in ACTIVE]
    aux_absent = all(tuple(sorted((i+14,j))) not in H for i in range(N) for j in (13,41))
    assert mixed["passed"]==mixed["total"] and "entire 2pi circle" in mixed["enclosure_domain"]
    return kinetic,mixed_v,spatial,aux_absent


def field_caps():
    q = details(QUARTIC)
    long = details(LONG)
    moving = details(MOVING)
    clock = details(CLOCK)["upper"]
    rate = details(RATE)["outward_upper"]
    aux = frac(details(SOLVE)["rational_constants"]["auxiliary_gradient"])
    gain = frac(details(SOLVE)["rational_constants"]["normalized_projected_green"])
    kdev = box(details(BACTION)["clock_coefficient_difference_upper"])
    wt = rational(13000,12999)
    lam = rational(1,13000)
    lap_rate = wt**2*box(rate["principal"])/2
    wmin,wmax = map(box,details(PAIR)["symplectic_pairing_interval"])
    kmin,kmax = map(box,details(FAST)["ordinary_orthogonalized_pairing_interval"])
    f0,f1 = box(".11726"),box(".317")
    g0,g1 = box(q["actual_quartic_trace_L2_upper"]),box(q["actual_quartic_trace_H1_upper"])
    d_A = aux*f0
    m_over = wt*g0/wmin
    l_over = wt*d_A/(3*wmin)
    norm_F,deriv_F = g0+m_over*f0,g1+m_over*f1
    chi_F,d_F = rational(1,3)+m_over*d_A,1+m_over*d_A
    p = [box(max(top(upper_abs(decode(cell["p"][j]))) for cell in read(PMOM)["cell_enclosures"]))
         for j in range(3)]
    row_R = box(long["R_abs"])

    def config(f,df,chi,d):
        h = wt**2*f
        h_z = wt**2*(df+2*lam*f)
        return [h,h,chi,h_z,h_z,d]

    def momentum(f,chi,d):
        output = [box(0)]*N
        wt_mean = 1+wt**4
        output[2],output[4] = wt_mean*p[0]*f,wt_mean*p[1]*f
        primitive = rational(3,10)*chi+row_R*f+kdev*d
        output[5] = p[2]*f+wt*primitive
        return output

    GA = [box(0)]*N
    GA[0] = GA[3] = wt*l_over/2
    GA[12] = wt/3
    GA[5] = wt*((rational(1,29000)+rational(2,31000))/6+lam*l_over/2)
    q_A, p_A = config(f0,f1,d_A,d_A),momentum(f0,d_A,d_A)
    q_F,p_F = config(norm_F,deriv_F,chi_F,d_F),momentum(norm_F,chi_F,d_F)
    q_G = [box(0)]*len(q_A)

    # The A/G contraction checks both the physical clock and the A
    # repaired metric rate; the pure configuration probes' other
    # first-jet terms pair by exact support.
    adj_A = box(moving["A_corrected_trace_rate_H1_upper"])/iv.sqrt(2)
    d_A_rate = aux*adj_A+box(clock["auxiliary_feedback_rate_H1_L2"])*f1
    GA_moving = wt*d_A_rate/3+l_over*wt*(adj_A+2*lap_rate*f0)

    f_F_fixed_rate = gain*(box(rate["normalized_compensated_trace_operator_rate_H1_Hminus1"])*g1+
                           box(clock["clock_column_rate_L2_L2"])/iv.sqrt(2))
    ell_F_rate = (box(long["R_t_abs"])*g0+row_R*f_F_fixed_rate/iv.sqrt(2)+
                  box(long["pi_over_2a_t_about_constant_abs"]))
    positive_pivot = endpoint(decode(q["quartic_probe_columns"]["cos3"]["longitudinal_mean"]["endpoints"]),0)
    d_F_rate = ell_F_rate/(iv.sqrt(2)*box(positive_pivot))
    f_F_rate = f_F_fixed_rate+d_F_rate*g1

    caps = {
        "Gperp_A_moving_pair_abs":display(GA_moving),
        "F_fixed_clock_gradient_trace_H1_rate":display(f_F_fixed_rate),
        "F_mean_rate_before_cofactor_abs":display(ell_F_rate),
        "F_normalized_clock_gradient_L2_rate":display(d_F_rate),
        "F_corrected_trace_H1_rate":display(f_F_rate),
        "A_corrected_clock_gradient_L2_rate":display(d_A_rate),
        "Lambda_abs":display(lap_rate),
    }
    return (q_A,p_A),(q_F,p_F),(q_G,GA),caps,GA_moving,(wmin,wmax,kmin,kmax)


def direct_caps(Qa,Pa,tests,kinetic_inverse,V,T):
    # Weak Euler form: q_X paired with p_dot after periodic integration
    # by parts, and minus p_X times the Legendre velocity.
    Vabs,Tabs = abs_matrix(V),abs_matrix(T)
    source = [p+a for p,a in zip(Pa,product(Vabs,Qa))]
    vA = product(abs_matrix(kinetic_inverse),source)
    qt = product(Tabs,Qa)
    pt_weak = [u+v for u,v in zip(qt,product(list(zip(*Vabs)),vA))]
    return [dot(q,pt_weak)+dot(p,vA) for q,p in tests]


def reduced_caps(Qa,Pa,tests,kinetic_inverse,V,T):
    # Mixed Hessian of the partially transformed action. The signed
    # formula is Qx*T*Qa-rx'*inv(A)*rA. Enclose the condensed Qx-Qa
    # coefficient before taking magnitudes.
    Rv = [[dot(row,col) for col in zip(*V)] for row in kinetic_inverse]
    cov = list(zip(*V))
    block_Q = [[t-dot(row,col) for t,col in zip(Trow,zip(*Rv))]
               for Trow,row in zip(T,cov)]
    ia = abs_matrix(kinetic_inverse)
    coupling = abs_matrix(Rv)
    qp = [u+v for u,v in zip(product(abs_matrix(block_Q),Qa),
                             product(list(zip(*coupling)),Pa))]
    pp = [u+v for u,v in zip(product(ia,Pa),product(coupling,Qa))]
    return [dot(q,qp)+dot(p,pp) for q,p in tests]


def controls():
    block = s.Matrix([[2,s.Rational(1,3),s.Rational(1,7)],
                      [s.Rational(1,3),3,s.Rational(1,5)],
                      [s.Rational(1,7),s.Rational(1,5),5]])
    b = s.Matrix([2,3,-1])
    rs,sr = block[1:,:1],block[:1,1:]
    rr = block[1:,1:]
    ss = block[:1,:1]-sr*rr.inv()*rs
    v0 = ss.inv()*(b[:1,:]-sr*rr.inv()*b[1:,:])
    v = v0.col_join(rr.inv()*(b[1:,:]-rs*v0))
    H = s.Matrix([[1,2],[2,3]])
    T = s.Matrix([[1,0,3],[2,3,4]]).T
    qa,qx = s.Matrix([s.Rational(1,5),1]),s.Matrix([3,-1])
    pa,px = b+T*qa,s.Matrix([1,0,4])
    direct = (qx.T*(H*qa+T.T*v)-px.T*v)[0]
    reduced = (qx.T*H*qa-(px-T*qx).T*block.inv()*(pa-T*qa))[0]
    zz,lap,z_A,L_A = s.symbols("Z L z_A dL_A")
    M,M_a = s.symbols("M dM")
    varied_z_row = M_a*(zz+lap)+M*(z_A+L_A)
    return {
        "exact_Euler_and_reduced_A_control":direct==reduced,
        "nonzero_rest_source_omission_rejected": (block*v==b)
            and (rr.inv()*(-rs*v0))!=v[1:,:],
        "original_auxiliary_pair_cancels_for_compatible_A":varied_z_row.subs(
            {zz:-lap,L_A:-z_A}).expand()==0 and varied_z_row.subs({zz:-lap,z_A:0})!=0,
    }


def interval_matrix(matrix):
    return [[report(x) for x in row] for row in matrix]


def calculate():
    mp.mp.dps,iv.dps=100,60
    K,V,T,aux_zero = action_blocks()
    ds,d_defect,_ = interval_inverse(K)
    ss,s_defect,k_defect = schur_inverse(K)
    di,si = inverse_columns(ds),inverse_columns(ss)
    A,F,G,caps,moving,forms = field_caps()
    dr = direct_caps(*A,(F,G),di,V,T)
    sr = reduced_caps(*A,(F,G),si,V,T)
    both = [box(min(top(u),top(v))) for u,v in zip(dr,sr)]
    c_B = decode(details(PARENT)["B_config_signed_canonical_pairing"]["endpoints"])
    g_B = radius(box(details(BACTION)["momentum_half_width_upper"]))
    forward = [[radius(both[0]),c_B],[radius(both[1]+moving),g_B]]
    reverse = list(zip(*forward))
    w0,w1,k0,k1 = forms
    canonical = lambda low,high:iv.mpf([endpoint(low,0),top(high)])
    w,k = canonical(w0,w1),canonical(k0,k1)
    outF = [[-x/k for x in forward[1]],[x/k for x in forward[0]]]
    outO = [[-x/w for x in reverse[1]],[x/w for x in reverse[0]]]
    checks = controls()
    checks.update(
        original_temporal_auxiliary_columns_absent=aux_zero,
        independent_actual_inverse_boxes_overlap=all(
            max(endpoint(u,0),endpoint(v,0))<=min(top(u),top(v))
            for row,col in zip(di,si) for u,v in zip(row,col)),
        full_original_and_reduced_inverse_defects_contract=all(
            top(x)<1 for x in (d_defect,s_defect,k_defect)),
        finite_repaired_A_pairing_enclosures=all(
            mp.isfinite(top(x)) and top(x)>0 for x in both+[moving]),
        finite_quartic_cofactor_first_jet=float(caps["F_corrected_trace_H1_rate"])<1000,
        inherited_nonzero_B_coupling_survives_reverse_weighting=(
            endpoint(forward[0][1],0)>0 and endpoint(outF[1][1],0)>0 and top(outO[0][0])<0),
    )
    return checks,{
        "action_A_half_widths_direct":list(map(display,dr)),
        "action_A_half_widths_reduced":list(map(display,sr)),
        "first_jet_caps":caps,"A_to_Fperp_frame_pair":"EXACT_ZERO_BY_CANONICAL_SLOT_SUPPORT",
        "forward_pairing":interval_matrix(forward),"reverse_pairing":interval_matrix(reverse),
        "forward_projected_coordinates":interval_matrix(outF),
        "reverse_projected_coordinates":interval_matrix(outO),
        "reverse_identity":"C_OF=transpose(C_FO) after differentiated orthogonality",
        "scope":"PREPARED_SLICE_2_BY_2_PROJECTION_WITH_COARSE_A_INTERVALS",
        "off_plane_and_evolving_domain":"OPEN", "full_cross_block":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,INPUTS)
