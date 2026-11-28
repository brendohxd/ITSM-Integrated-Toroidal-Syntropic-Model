"""Whole-root nonlinear Legendre branch and periodic H2 shift regularity."""

from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import sympy as s

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_trace_reconstruction_v1 import first_differential_only
from rtau_actual_auxiliary_oracle_v1 import endpoint, rational, upper_abs
from rtau_compensated_trace_rate_v2 import decode
from rtau_other_action_factory_v1 import build
from rtau_component_record_v1 import ROOT, run


SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE="Analysis/MasterTests/outputs/"
GATE="Theory/Gates/RES-001/"
SPEC=GATE+"RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_SPEC_2026-11-28.md"
PARENT=BASE+"rtau_h2_coefficient_energy_v2_20261128/receipt.json"
CELLS=BASE+"rtau_strong_constraint_lift_v4_20261104/receipt.json"
GAUGE=GATE+"RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md"
ACTION=GATE+"RES001_R4C1_RTAU_NONLINEAR_CONSTRAINTS_V1_REPORT_2026-10-31.md"
OTHER="Analysis/MasterTests/rtau_other_action_factory_v1.py"
iv=mp.iv
N=13


def read(path):
    return json.loads((ROOT/path).read_bytes())


def lo(x):
    return endpoint(x,0)


def hi(x):
    return endpoint(x,1)


def sup(x):
    return hi(upper_abs(x))


def max_row(matrix):
    return iv.mpf(max(hi(sum((upper_abs(t) for t in row),iv.mpf(0))) for row in matrix))


def frob(matrix):
    return iv.sqrt(sum((upper_abs(t)**2 for row in matrix for t in row),iv.mpf(0)))


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),a[0]*0)


def decimal_upper(v):
    return str(mp.ceil(hi(v)*10**12)/10**12)


def force_row(env,y,hmin,hmax):
    """Read the original force momentum using an equivalent rest metric norm."""
    J,D=env["J"],env["D"]
    q=[D.var(v,i) for i,v in enumerate(y[:14])]
    d=[D.var(v,i+28) for i,v in enumerate(y[28:42])]
    w=D.var(y[26],26)
    with first_differential_only(D):
        lapse,volume,gamma,inv,_=env["geometry"](q,d)
        h=[[q[0],q[1],q[2]],[q[1],q[3],q[4]],[q[2],q[4],q[5]]]
        V=q[6:9]
        p=w/lapse
        z=d[12]
        G=[p*V[i]+z*(inv[i][2]+V[i]*V[2]/(gamma+1)) for i in range(3)]
        hG=[dot(row,G) for row in h]
        Y=dot(G,hG)
        euclid_sq=sum((f.c.c[0]**2 for f in G),iv.mpf(0))
        # Intersect the direct norm with the SPD comparison to protect
        # positivity under component-wise interval expansion.
        value=Y.c.c[0]
        ymin=max(lo(value),lo(hmin*euclid_sq))
        ymax=min(hi(value),hi(hmax*euclid_sq))
        assert 0<ymin<=ymax,"Rest-gradient domain left the certified branch"
        Y=D(J(iv.mpf([ymin,ymax])),Y.g)
        constants=env["env"]["env"]["exact"]
        KQ=constants["K_Q"]
        cf=constants["A"]
        term=gamma*(gamma*p+V[2]*z)*J(rational(int(KQ.p),int(KQ.q)))
        term-=(Y**mp.mpf(".5"))*dot(V,hG)*J(rational(int(3*cf.p),int(cf.q)))
        pi=volume*term
    return [pi.g.get(i,J(0)).c[0] for i in range(42)],iv.mpf(ymin),lapse.c.c[0]


def cell_certificate(env,other,z):
    J=env["J"]
    y,_=env["state"](J.variable(z),True,[0,0,0])
    lie=env["lie"](y[:14],y[28:42],y[42:45],y[45:48])
    # The independent box is about the Lie-subtracted material velocity.
    radius_q,radius_d,radius_w=iv.mpf("1e-8"),iv.mpf("1e-8"),iv.mpf("1e-5")
    qpad=iv.mpf([-hi(radius_q),hi(radius_q)])
    dpad=iv.mpf([-hi(radius_d),hi(radius_d)])
    wpad=iv.mpf([-hi(radius_w),hi(radius_w)])
    q0=[y[i].c[0] for i in range(N)]
    d0=[y[28+i].c[0] for i in range(N)]
    w0=[(y[14+i]-lie[i]).c[0] for i in range(N)]
    q,d,w=[v+qpad for v in q0],[v+dpad for v in d0],[v+wpad for v in w0]
    jets=list(map(J,q))+[J(0)]+list(map(J,w))+[J(0)]+list(map(J,d))+[J(0)]+[J(0)]*6
    h=[[q[0],q[1],q[2]],[q[1],q[3],q[4]],[q[2],q[4],q[5]]]
    off=[sum((upper_abs(h[i][j]) for j in range(3) if i!=j),iv.mpf(0)) for i in range(3)]
    hmin=iv.mpf(min(lo(h[i][i]-x) for i,x in enumerate(off)))
    hmax=iv.mpf(max(hi(h[i][i]+x) for i,x in enumerate(off)))
    assert lo(hmin)>0
    H=other(jets)
    force,Ylower,lapse=force_row(env,jets,hmin,hmax)
    ih=env["hj"]
    M=[[ih(H,14+i,14+j).c[0] if i<12 else force[14+j] for j in range(N)]
       for i in range(N)]
    C=[[ih(H,14+i,j).c[0] if i<12 else force[j] for j in range(N)]
       for i in range(N)]
    D=[[ih(H,14+i,28+j).c[0] if i<12 else force[28+j] for j in range(N)]
       for i in range(N)]
    mid=lambda x:(lo(x)+hi(x))/2
    pinv=mp.inverse(mp.matrix([[mid(x) for x in row] for row in M]))
    P=[[iv.mpf(mp.nstr(pinv[i,j],88)) for j in range(N)] for i in range(N)]
    MMt=list(zip(*M))
    contraction=max_row([[iv.mpf(int(i==j))-dot(P[i],MMt[j]) for j in range(N)]
                         for i in range(N)])
    ip=max_row(P)
    slope_q,slope_d=max_row(C),max_row(D)
    # Center on the exact prepared material velocity for the chosen
    # root, not on its numerical interval midpoint.
    radius_p=iv.mpf("1e-8")
    displacement=ip*(radius_p+radius_q*slope_q+radius_d*slope_d)
    margin=(1-contraction)*radius_w-displacement
    return {
        "metric_min":hmin,"metric_max":hmax,"lapse_min":iv.mpf(lo(lapse)),
        "force_rest_norm_squared_min":Ylower,
        "clock_temporal_min":iv.mpf(lo(M[12][12])),
        "contraction":contraction,"pointwise_velocity_selfmap_margin":margin,
        "inverse_infinity_norm":ip/(1-contraction),
        "configuration_derivative_frobenius":frob(C),
        "gradient_derivative_frobenius":frob(D),
        "material_velocity_euclidean_cap":iv.sqrt(sum((upper_abs(v)**2 for v in w),iv.mpf(0))),
        "original_temporal_clock_other_block_zero":iv.mpf(int(all(
            M[i][12]==0 for i in range(12)) and all(M[12][j]==0 for j in range(12)))),
    }


def cell_batch(indices):
    mp.mp.dps,iv.dps=105,62
    env=prepare()
    other,_=build(env)
    mp.mp.dps,iv.dps=105,62
    cells=read(CELLS)["cells"]
    return [(i,{name:value._mpi_ for name,value in cell_certificate(
        env,other,decode(cells[i]["z"])).items()}) for i in indices]


def exact_controls():
    g,c,p,z,k,vs=s.symbols("gamma c p s k vz",real=True)
    Y_a=(p+z*vs/(g+1))**2*c+2*(p+z*vs/(g+1))*z*vs+z*z*k
    Y_b=(g*p+vs*z)**2-p*p+k*z*z
    rest=s.cancel((Y_a-Y_b).subs(c,g*g-1))==0
    A,K=s.symbols("A K",positive=True)
    Y=c*p*p+2*g*vs*p*z+(k+vs*vs)*z*z
    F=K*(g*p+vs*z)**2/2-A*Y**s.Rational(3,2)
    mom=K*g*(g*p+vs*z)-3*A*s.sqrt(Y)*(c*p+g*vs*z)
    # Nonconformal periodic coordinate control with nonzero modulus rates.
    x,y=s.symbols("x y",real=True)
    M=s.Matrix([[2+x/10,y/7,s.Rational(1,10)],[y/7,3+y/20,s.Rational(-1,13)],
                [s.Rational(1,10),s.Rational(-1,13),2]])
    W,R=s.diag(1,1,2),s.diag(1,1,s.Rational(1,2))
    shift_z=s.Matrix([y,-x,2*x*y])
    mod=s.Matrix([1,s.Rational(2,3),s.Rational(2,7)])
    b=W*(mod-M*shift_z)
    correct=(M.inv()*(mod-R*b)-shift_z).applyfunc(s.cancel)
    wrong=(b+W*M*shift_z).applyfunc(s.expand)
    # Exact rate chain rule for an independent nonlinear force example.
    Q=s.Function("q")(x)
    U=s.Function("u")(x)
    P=U**3+Q*U+Q.diff(x)
    chain=s.expand(P.diff(x)-((3*U*U+Q)*U.diff(x)+U*Q.diff(x)+Q.diff(x,2)))==0
    return {
        "exact_rest_space_norm_matches_original_projector":rest,
        "exact_force_momentum_matches_original_density_derivative":s.simplify(F.diff(p)-mom)==0,
        "nonconformal_periodic_shift_and_retained_moduli":correct==s.zeros(3,1) and wrong==W*mod,
        "freezing_moduli_or_shift_loses_actual_rate":wrong!=s.zeros(3,1) and b!=wrong,
        "nonlinear_spatial_canonical_chain_keeps_all_state_derivatives":chain,
    }


def calculate():
    mp.mp.dps,iv.dps=105,62
    parts=[list(range(i,16,4)) for i in range(4)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        data=sorted(record for batch in pool.map(cell_batch,parts) for record in batch)
    rows=[{name:decode(value) for name,value in row.items()} for _,row in data]
    keys=list(rows[0])
    lower={k:iv.mpf(min(lo(r[k]) for r in rows)) for k in keys}
    upper={k:iv.mpf(max(hi(r[k]) for r in rows)) for k in keys}
    checks=exact_controls()
    checks.update(
        all_actual_root_cells_covered=[i for i,_ in data]==list(range(16)),
        positive_actual_metric_lapse_and_clock_temporal_block=all(lo(lower[k])>0 for k in (
            "metric_min","lapse_min","force_rest_norm_squared_min","clock_temporal_min")),
        actual_temporal_other_clock_blocks_separate=lo(lower["original_temporal_clock_other_block_zero"])==1,
        whole_root_nonzero_velocity_box_contraction=hi(upper["contraction"])<1,
        strict_selfmap_margin_for_frozen_input_radii=lo(lower["pointwise_velocity_selfmap_margin"])>0,
    )
    ips=iv.sqrt(N)*upper["inverse_infinity_norm"]
    return checks,{
        "radii_infinity":{"configuration":"1e-8","gradient":"1e-8","momentum":"1e-8","velocity":"1e-5"},
        "lower":{k:str(lo(lower[k])) for k in (
            "metric_min","lapse_min","force_rest_norm_squared_min",
            "clock_temporal_min","pointwise_velocity_selfmap_margin")},
        "upper":{**{k:decimal_upper(upper[k]) for k in (
            "metric_max","contraction","inverse_infinity_norm","configuration_derivative_frobenius",
            "gradient_derivative_frobenius","material_velocity_euclidean_cap")},
                 "temporal_inverse_Euclidean_norm":decimal_upper(ips)},
        "first_spatial_derivative_rate":"w_z=K^-1*(p_z-C*q_z-D*q_zz)",
        "finite_time_domain":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(CELLS,GAUGE,ACTION,OTHER))
