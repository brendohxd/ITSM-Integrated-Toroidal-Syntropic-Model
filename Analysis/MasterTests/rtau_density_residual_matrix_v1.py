"""Collocation trials and continuum enclosures for four frozen R-tau sources."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from pathlib import Path
import json

import mpmath as mp
import numpy as np

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_auxiliary_oracle_v1 import cell_grid, endpoint, mean_enclosure, rational, upper_abs
from rtau_actual_trace_reconstruction_v1 import (
    first_differential_only, local_coefficients, primitive, radius, report,
)
from rtau_component_record_v1 import ROOT, run
from rtau_other_action_factory_v1 import build


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_DENSITY_RESIDUAL_MATRIX_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_density_source_kernel_v1_20261127/receipt.json"
SOLVE = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"
ROOT_RECEIPT = "Analysis/MasterTests/outputs/r4c1_rtau_periodic_inverse_v1_attempt_01/summary.json"
ROOT_OWNER = "Theory/Gates/RES-001/RES001_R4C1_RTAU_PERIODIC_INVERSE_V1_REPORT_2026-10-31.md"
TRACE = "Analysis/MasterTests/outputs/rtau_actual_trace_reconstruction_v1_20261127/receipt.json"
iv = mp.iv
COUNT = 64
SCALE = 10**12
BASIS = ((3,False),(3,True),(4,False),(4,True))


def raw_interval(pair):
    return iv.mpf([mp.mpf(tuple(pair[0])),mp.mpf(tuple(pair[1]))])


def coefficient_batch(indices):
    mp.mp.dps = 100
    iv.dps = 60
    env = prepare()
    other,_ = build(env)
    grid = list(cell_grid(COUNT))
    serial = []
    with first_differential_only(env["D"]):
        for index in indices:
            row = local_coefficients(env,other,grid[index])
            for key, value in row.items():
                row[key] = (tuple(x._mpi_ for x in value) if key=="rate" else value._mpi_)
            serial.append((index,row))
    return serial


def coefficient_table():
    chunks = [list(range(i,COUNT,8)) for i in range(8)]
    with ProcessPoolExecutor(max_workers=8) as pool:
        batches = list(pool.map(coefficient_batch,chunks))
    rows = sorted(item for batch in batches for item in batch)
    assert [i for i,_ in rows] == list(range(COUNT))
    return [{k:(tuple(map(raw_interval,v)) if k=="rate" else raw_interval(v))
             for k,v in row.items()} for _,row in rows]


def collocate(rows, order):
    def midpoint(x):
        return float((endpoint(x,0)+endpoint(x,1))/2)

    coefficients = {key:np.array([midpoint(row[key]) for row in rows])
                    for key in rows[0] if key!="rate"}
    rates = np.array([[midpoint(x) for x in row["rate"]] for row in rows]).T
    a,v,L = (coefficients[key] for key in ("a","v","lap"))
    theta = 2*np.pi*(np.arange(COUNT)+.5)/COUNT
    modes = np.fft.fftfreq(COUNT,1/COUNT)
    inverse_d = np.zeros(COUNT,dtype=complex)
    retained = (modes!=0) & (np.abs(modes)<COUNT/2)
    inverse_d[retained] = 1/(1j*modes[retained])

    def anti(y):
        return np.fft.ifft(np.fft.fft(y)*inverse_d).real

    def operator(f,fz,fzz):
        ra = anti(v*L*f)-coefficients["b_aux"]*f
        chi_z = (ra-np.mean(ra/a)/np.mean(1/a))/a
        h = coefficients["R"]*f+coefficients["pi_psi"]*chi_z/(2*a)
        pz = coefficients["P"]*f/2+anti(h)/a
        pz -= np.mean(pz)/np.mean(1/a)/a
        ps = [-coefficients[key]*f for key in ("p_x","p_y")]
        for i in range(2):
            ps[i] -= np.mean(ps[i])/np.mean(a**-2)*a**-2
        return (coefficients["leading"]*fzz+coefficients["slope"]*fz+
                coefficients["mass"]*f+np.sum(rates*np.array([*ps,pz]),axis=0)-
                coefficients["alpha"]*chi_z)

    labels = [(0,False), *((i,j) for i in range(1,order+1) for j in (False,True))]
    phi = np.array([(np.sin if odd else np.cos)(n*theta) for n,odd in labels]).T
    derivative = np.array([(np.cos if odd else lambda z:-np.sin(z))(n*theta)*n
                           for n,odd in labels]).T
    modes_sq = np.array([n*n for n,_ in labels])
    weights = np.diag([1]+[2]*(len(labels)-1))
    left = weights@phi.T/COUNT
    action = np.array([operator(phi[:,i],derivative[:,i],-modes_sq[i]*phi[:,i])
                       for i in range(len(labels))]).T
    matrix = left@action
    rhs = np.zeros((len(labels),len(BASIS)))
    for j,key in enumerate(BASIS):
        rhs[labels.index(key),j] = 1
    result = np.linalg.solve(matrix,rhs)
    residual = np.max(np.abs(matrix@result-rhs))
    assert np.isfinite(result).all()
    frozen = []
    for j,(_,odd) in enumerate(BASIS):
        # The symmetry proof is for the actual operator. Projecting the
        # nominal trial is optional and imposes no restriction on verification.
        frozen.append([(n,sine,int(round(float(result[i,j])*SCALE)))
                       for i,(n,sine) in enumerate(labels) if sine==odd])
    return frozen,float(residual),float(np.linalg.cond(matrix))


def trig(n, odd, z):
    return (iv.sin if odd else iv.cos)(n*z)


def supremum(values):
    return iv.mpf(max(endpoint(upper_abs(x),1) for x in values))


def enclose(rows, grid, polynomial, basis, gain):
    source = [trig(*basis,z) for z in grid]
    terms = [(n,odd,Fraction(coef,SCALE)) for n,odd,coef in polynomial]
    values = []
    moderef = Fraction(17,16)
    meanref = -Fraction(4951,8400)
    reference_error = {
        (n,odd): (n*n+moderef if n else meanref)*c-(1 if (n,odd)==basis else 0)
        for n,odd,c in terms
    }
    assert basis in reference_error
    mean_f = next((c for n,_,c in terms if not n),Fraction())

    def frac(y):
        return rational(y.numerator,y.denominator)

    for z in grid:
        f = df = ddf = ref = iv.mpf(0)
        for n,odd,coef in terms:
            trig_value = trig(n,odd,z)
            value = frac(coef)*trig_value
            f += value
            df += n*(1 if odd else -1)*frac(coef)*trig(n,not odd,z)
            ddf -= n*n*value
            ref += frac(reference_error[n,odd])*trig_value
        values.append((f,df,ddf,ref))
    F = [x[0] for x in values]
    aux_source = [r["v"]*r["lap"]*f for r,f in zip(rows,F)]
    aux_mean = mean_enclosure(aux_source)
    clock_p = primitive(aux_source,aux_mean)
    ra = [p-r["b_aux"]*f for r,p,f in zip(rows,clock_p,F)]
    inv_a = [1/r["a"] for r in rows]
    c_flux = -mean_enclosure([a*p for a,p in zip(inv_a,ra)])/mean_enclosure(inv_a)
    chi_z = [a*(p+c_flux) for a,p in zip(inv_a,ra)]
    clock_origin = primitive(chi_z,iv.mpf(0))
    chi_mean = mean_enclosure(clock_origin)
    chi = [p-chi_mean for p in clock_origin]
    h = [r["R"]*f+r["pi_psi"]*cp*a/2 for r,f,cp,a in zip(rows,F,chi_z,inv_a)]
    hmean = mean_enclosure(h)
    W = primitive(h,hmean)
    c_z = -mean_enclosure([r["P"]*f/2+a*p for r,f,p,a in zip(rows,F,W,inv_a)])/mean_enclosure(inv_a)
    weights = [a**2 for a in inv_a]
    mean_weight = mean_enclosure(weights)
    constants = [mean_enclosure([r[k]*f for r,f in zip(rows,F)])/mean_weight
                 for k in ("p_x","p_y")]

    defects = []
    I = []
    for r,(f,df,ddf,ref),w,a,wt,Wcell,cp,c in zip(rows,values,source,inv_a,weights,W,chi_z,chi):
        rx,ry,rz = r["rate"]
        local_mass = r["mass"]-rx*r["p_x"]-ry*r["p_y"]+rz*r["P"]/2
        computed = (ref+(r["leading"]+1)*ddf+r["slope"]*df+
                    (local_mass-frac(moderef))*f+frac((moderef-meanref)*mean_f)+
                    (rx*constants[0]+ry*constants[1])*wt+rz*a*(Wcell+c_z)-r["alpha"]*cp)
        defects.append(computed)
        # Each frozen source has exact coordinate mean zero, and the
        # polynomial mean is known exactly. Separate those cancellations.
        I.append((r["M"]-1)*w+(r["M"]*r["potential"]-rational(8,25))*f-
                 r["M"]*(r["pFps"]*cp+rational(2,5)*r["rho"]*c))
    residual = iv.sqrt(mean_enclosure([upper_abs(d)**2 for d in defects]))
    r = rational(1,13000)
    transfer = iv.exp(4*r)*(1+r)
    err = transfer*gain*residual
    vL = supremum([p["v"]*p["lap"] for p in rows])
    cp_error = (supremum([p["b_aux"] for p in rows])+vL)*iv.exp(r)*err
    aux = aux_mean+radius(vL*err)
    longitudinal = hmean+radius(supremum([p["R"] for p in rows])*err+
                                 supremum([p["pi_psi"]/(2*p["a"]) for p in rows])*cp_error)
    Ierr = supremum([p["M"]*p["potential"] for p in rows])*err+(
        supremum([p["M"]*p["pFps"] for p in rows])+
        supremum([rational(2,5)*p["M"]*p["rho"] for p in rows]))*cp_error
    nz = mean_enclosure([p["nz_integrand"] for p in rows])
    current = mean_enclosure(I)+frac(mean_f)*rational(8,25)+radius(Ierr)-rational(5,11)*nz*aux
    return err,residual,(aux,longitudinal,current)


def calculate():
    mp.mp.dps = 100
    iv.dps = 60
    rows = coefficient_table()
    grid = list(cell_grid(COUNT))
    candidates, nominal_residual, condition = collocate(rows,10)
    control, control_residual, _ = collocate(rows,8)
    gain = Fraction(json.loads((ROOT/SOLVE).read_bytes())["details"]["rational_constants"]["joint_green"])
    gain = rational(gain.numerator,gain.denominator)
    old_error = mp.mpf(json.loads((ROOT/TRACE).read_bytes())["details"]["trace_H1_error_upper"])
    old_root = json.loads((ROOT/ROOT_RECEIPT).read_bytes())
    shift = old_root["parity_center_coefficients"]
    checks = {
        "full_cells_and_positive_force_branch": len(rows)==COUNT and all(endpoint(r["Y"],0)>0 for r in rows),
        "certified_root_centre_has_exact_reflection_parity": all(
            c==0 for axis,row in enumerate(shift) for j,c in enumerate(row)
            if j%2==(1 if axis<2 else 0)),
        "nominal_two_resolutions_solved": max(nominal_residual,control_residual)<1e-9,
    }
    records = []
    for i,(basis,polynomial) in enumerate(zip(BASIS,candidates)):
        err,residual,three = enclose(rows,grid,polynomial,basis,gain)
        label = ("sin" if basis[1] else "cos")+str(basis[0])
        expected_zero = (0,2) if basis[1] else (1,)
        checks[f"raw_symmetry_zero_contained_{label}"] = all(
            endpoint(three[k],0)<=0<=endpoint(three[k],1) for k in expected_zero)
        checks[f"finite_full_domain_error_{label}"] = 0<endpoint(err,1)<mp.inf
        d8 = {(n,odd):coef for n,odd,coef in control[i]}
        difference = sum((1+n*n)*(coef-d8.get((n,odd),0))**2
                         for n,odd,coef in polynomial)
        refined = [iv.mpf(0) if k in expected_zero else value for k,value in enumerate(three)]
        records.append({
            "source":label,"trial_coefficients_scaled_by_1e12":polynomial,
            "finite_trial_difference_H1_upper":float(mp.sqrt(difference)/SCALE),
            "actual_residual_L2_upper":str(endpoint(residual,1)),
            "trace_H1_error_upper":str(endpoint(err,1)),
            "raw_rows":[report(x) for x in three],
            "parity_refined_rows":[report(x) for x in refined],
        })
        if not i:
            checks["first_source_prior_radius_comparison"] = endpoint(err,1)<old_error
    return checks,{
        "row_order":["auxiliary_mean","longitudinal_weighted_mean","I_mean"],
        "columns":records,"nominal_collocation_condition":condition,
        "coefficient_cells":COUNT,"candidate_degree":10,"control_degree":8,
        "three_other_original_rows_exactly_zero":True,
        "phase":"INITIAL_STATIC_ONLY",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOLVE,ROOT_RECEIPT,ROOT_OWNER,TRACE))
