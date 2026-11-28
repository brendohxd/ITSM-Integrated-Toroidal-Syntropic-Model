"""Continuous conditional two-time portal response with original sourced ledger."""

import argparse
from fractions import Fraction as Q
import gzip
import json
from pathlib import Path

import numpy as np
import sympy as s

import test_01_r4c1_b1_propagator_v1 as bg
from r4c1_portal_retarded_jet_v1 import BASE, FINITE, ROOT, clean, event, load, snapshot, digest


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_R4C1_PORTAL_TWO_TIME_V1_SPEC_2026-11-28.md"
PARENT = BASE + "r4c1_portal_retarded_jet_audit_v1_20261128/receipt.json"
BACKGROUND = "Analysis/MasterTests/test_01_r4c1_b1_propagator_v1.py"
INPUTS = (BACKGROUND,bg.PARENT,bg.DRIFT,bg.INSTANT,bg.KERNEL,FINITE+"matrices.json")
IV,TM,Z,O,SCALE = bg.IV,bg.TM,bg.Z,bg.O,bg.SCALE
upper_product, norm = bg.mulup,bg.normup
T, TILES, DEG, DIM = Q(1,20),16,14,20
MODE = 4
J = s.Symbol("inverse_radius",positive=True)


def enc(obj):
    return (json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode("utf-8")


def matrix(values):
    return list(map(list,values))


def matmul(left,right):
    return [[sum((a*b for a,b in zip(row,col)),Z) for col in zip(*right)] for row in left]


def scalar_text(value):
    return bg.pack(value)


def positive_radius(env,u,v):
    return (env[u].square()+env[v].square()).sqrt()


def radius_inverse_tm(env,u,v):
    delta=env[u]*env[u]+env[v]*env[v]-1
    size=IV(delta.sup())
    assert size.hi<SCALE
    term=TM.constant(O,DEG)
    series=term
    for n in range(1,19):
        term=term*delta*IV.rational(1-2*n,2*n)
        series=series+term
    tail=(size.power(19)/(O-size)).hi
    return TM(series.coeff,series.radius+tail)


def setup():
    parent,op,_,_=event()
    variables,_,flow,initial,_,_,_=bg.symbolic_inputs()
    a,H,u,v,r,ud,vd,rd,p,_,rho=variables
    C=s.Symbol("C_background",positive=True)
    subst=dict(zip(op.bg,(a,H,u,ud,v,vd,r,rd,p,rho,C)))
    ell=s.Symbol("ell",positive=True)
    loc={**op.sy,"ell":ell,"I":s.I,"sqrt":s.sqrt}
    archived=load(FINITE+"matrices.json")

    def export(key):
        return parent.import_matrix(archived[key],loc).subs(ell,MODE).xreplace(subst).applyfunc(bg.clean)

    def along(mat):
        return sum((mat.diff(x)*rate for x,rate in zip(variables,flow)),s.zeros(*mat.shape))

    G,Qfull=export("full_generator"),export("full_field_reconstruction")
    ix=parent.old.IDX
    trace=sum((Qfull[ix[k],:] for k in ("Mxx","Myy","Mzz")),s.zeros(1,DIM))
    N=(C**4*Qfull[ix["Em"],:]/rho+trace/2+s.Rational(6,5)*Qfull[ix["Pi"],:]).applyfunc(bg.clean)
    F=(-Qfull[ix["Sx"],:]/a).applyfunc(bg.clean)
    con=op.constraint.xreplace(subst)
    continuity=(along(N)+N*G+s.I*MODE*F).applyfunc(bg.clean)
    continuity_zero=all(s.Poly(s.fraction(x)[0],H).rem(s.Poly(con,H)).is_zero
                        for x in continuity)

    # Relational Cartesian force covectors include the dust-clock row.
    # Normalize the radial source only after this exact full-action check.
    S=s.zeros(22,3)
    S[ix["du"],0]=S[ix["dv"],1]=S[ix["dr"],2]=1
    force=S.copy()
    force[ix["T"],:]=-s.Matrix([[ud,vd,rd]])/C
    kick=s.zeros(DIM,3)
    kick[16:19,:]=s.eye(3)
    old_to_new={**dict(zip(op.k,(MODE,0,0))),**subst}
    old_e0,old_e1,old_e2=[M.xreplace(old_to_new) for M in (op.EA,op.EB,op.ED)]
    extra=old_e1*Qfull*kick+old_e2*S+force
    correction=-extra[ix["nu"],:]/old_e0[ix["nu"],ix["LambdaU"]]
    sourced=(extra+old_e0[:,ix["LambdaU"]]*correction).applyfunc(bg.clean)
    source_zero=all(s.Poly(s.fraction(x)[0],H).rem(s.Poly(con,H)).is_zero for x in sourced)

    phase,bits=bg.phase_matrix(G)
    W=s.diag(*([MODE]*10+[1]*10))
    transform=W*phase.conjugate().T
    inverse=phase*W.inv()
    generator=(transform*G*inverse).applyfunc(bg.clean)
    R=s.zeros(2,DIM)
    R[0,6],R[0,7],R[1,8]=u*J,v*J,1
    B=s.zeros(DIM,2)
    B[16,0],B[17,0],B[18,1]=u*J,v*J,1
    dG=s.zeros(DIM)
    c=s.Rational(3,7)*(r-J)
    dG[16,8],dG[17,8],dG[18,6],dG[18,7]=c*u,c*v,c*u,c*v
    delta=(transform*dG*inverse).applyfunc(bg.clean)
    readout=(R*inverse).col_join(N*inverse).col_join(-s.I*F*inverse).applyfunc(bg.clean)
    drive=(transform*B).applyfunc(bg.clean)
    expected=s.Matrix([[-ud/rho,-vd/rho,-rd/rho]])
    defect=s.zeros(1,DIM)
    defect[0,6]=-rd*c*u/rho
    defect[0,7]=-rd*c*v/rho
    defect[0,8]=-(ud*u+vd*v)*c/rho
    initial0=dict(zip(variables,initial))
    reflected=dict(initial0)
    reflected[r]=reflected[rd]=s.S.Zero
    reflected[H]=s.sqrt(-con.subs({**reflected,H:0})/s.Rational(33,10))
    reflected0=(G.subs({r:0,rd:0})).applyfunc(bg.clean)
    reflected_flow=flow.subs({r:0,rd:0})
    odd=(8,18)
    even=tuple(i for i in range(DIM) if i not in odd)
    checks={
        "actual_source_satisfies_all_original_Euler_rows_along_constraint":source_zero,
        "actual_normalized_dust_continuity_along_background_constraint":continuity_zero,
        "Friedmann_constraint_preserved_by_background_flow":bg.clean(along(s.Matrix([[con]]))[0])==0,
        "moving_unit_forces_keep_original_number_and_flux_jump":(
            (N*kick).applyfunc(bg.clean)==expected and F*kick==s.zeros(1,3)),
        "raw_generator_and_current_rows_have_only_registered_background_variables":(
            (G.free_symbols|N.free_symbols|F.free_symbols)<=set(variables)),
        "real_phase_balanced_operators_and_readouts":all(
            bg.clean(s.im(x))==0 for x in list(generator)+list(readout)+list(drive)+list(delta)),
        "balance_and_physical_source_norms_exact":(
            bits[6:9]==bits[16:19]==[0,0,0] and transform*inverse==s.eye(DIM)),
        "constant_strength_control_bulk_current_defect_exact":(
            ((N*dG)-defect).applyfunc(bg.clean)==s.zeros(1,DIM) and defect!=s.zeros(1,DIM)),
        "reflected_branch_expanding_Friedmann_seed_and_invariant_subspace":(
            bg.clean(con.subs(reflected))==0 and reflected[H].is_positive
            and reflected_flow[4]==0 and reflected_flow[7]==0),
        "reflected_original_generator_cross_blocks_zero_both_directions":(
            reflected0.extract(odd,even)==s.zeros(2,18)
            and reflected0.extract(even,odd)==s.zeros(18,2)),
    }
    # The two force velocities have unit kinetic norm per proper volume.
    f=load(bg.DRIFT)["formulas"]
    rhs={str(x):x for x in variables}
    M=s.Matrix([[s.sympify(x,locals=rhs) for x in row] for row in f["M"]])
    checks["equal_unit_impulse_work_per_proper_volume"]=(
        M.extract((6,7,8),range(10))==a**3*s.eye(10).extract((6,7,8),range(10)))
    return variables,flow,initial,[reflected[v] for v in variables],generator,delta,readout,drive,checks


def interval_env(variables,box):
    env=dict(zip(variables,box))
    u,v=variables[2:4]
    env[J]=positive_radius(env,u,v).inverse()
    return env


def proof_lipschitz(C,variables,env):
    evaluator=bg.evaluator(env)
    u,v=variables[2:4]
    j_lip=(env[J].power(3)*IV(env[u].abs_upper()+env[v].abs_upper())).hi
    return sum(bg.matnorm(C.diff(q),evaluator) for q in variables)+upper_product(
        bg.matnorm(C.diff(J),evaluator),j_lip)


def continue_matrix(models,start,h):
    """Trial Taylor coefficients and full residual in scaled local time."""
    coeff=[start]
    rounding=0
    for n in range(DEG):
        accum=[[Z for _ in range(DIM)] for _ in range(DIM)]
        for i,j,model in models:
            for ell in range(n+1):
                a=model.coeff[ell]
                if not a.is_zero():
                    for col,b in enumerate(coeff[n-ell][j]):
                        if not b.is_zero():
                            accum[i][col]=accum[i][col]+a*b
        exact=[[v.scale(h.numerator,h.denominator*(n+1)) for v in row] for row in accum]
        trial=[[v.center() for v in row] for row in exact]
        rounding+=IV(norm((v-c).abs_upper() for r,t in zip(exact,trial)
                          for v,c in zip(r,t))).scale((n+1)*h.denominator,h.numerator).hi
        coeff.append(trial)
    a_cap=[norm(x.coeff[j].abs_upper() for _,_,x in models) for j in range(DEG+1)]
    p_cap=[norm(v.abs_upper() for row in step for v in row) for step in coeff]
    tail=sum(upper_product(a_cap[j],p_cap[k]) for j in range(DEG+1)
             for k in range(DEG+1) if j+k>=DEG)
    end=[[sum((step[i][j] for step in coeff),Z) for j in range(DIM)] for i in range(DIM)]
    centered=[[v.center() for v in row] for row in end]
    jump=norm((v-c).abs_upper() for row,cr in zip(end,centered) for v,c in zip(row,cr))
    return coeff,centered,rounding,tail,jump,sum(p_cap)


def propagate(C,variables,poly,big_box,bg_error,branch):
    C=(C).applyfunc(bg.clean)
    env=interval_env(variables,big_box)
    bb_rate=upper_product(proof_lipschitz(C,variables,env),bg_error)
    sym=(C+C.T)/2
    entries=[(i,j,x) for i in range(DIM) for j in range(DIM) if (x:=C[i,j])!=0]
    step=T/TILES
    start=[[O if i==j else Z for j in range(DIM)] for i in range(DIM)]
    polys,nodes,certs=[],[start],[]
    defect_total, jump_total, max_mu, max_minus=0,0,0,0
    for tile in range(TILES):
        local=[p.restrict(tile,TILES,DEG) for p in poly]
        p_env=dict(zip(variables,local))
        p_env[J]=radius_inverse_tm(p_env,*variables[2:4])
        ev=bg.evaluator(p_env,DEG)
        models=[(i,j,ev(c)) for i,j,c in entries]
        a_env=interval_env(variables,[p.range()+IV(-bg_error,bg_error) for p in local])
        ae=bg.evaluator(a_env)
        for sign in (-1,1):
            mu=max(0,max((ae(sym[i,i])*sign).hi+
                         sum(ae(sym[i,j]).abs_upper() for j in range(DIM) if i!=j)
                         for i in range(DIM)))
            if sign==1:
                max_mu=max(mu,max_mu)
            else:
                max_minus=max(mu,max_minus)
        coeff,start,low,tail,jump,p_cap=continue_matrix(models,start,step)
        model_error=upper_product(norm(m.radius for _,_,m in models),p_cap)
        uncertainty=upper_product(bb_rate,p_cap)
        defect_total+=IV(low+tail+model_error+uncertainty).scale(step.numerator,step.denominator).hi
        jump_total+=jump
        certs.append([scalar_text(v) for v in (low,tail,model_error,uncertainty,jump)])
        polys.append([[[str(v.lo) for v in row] for row in c] for c in coeff])
        nodes.append(start)
    multiplier=lambda rate:bg.expup(IV(rate).scale(T.numerator,T.denominator).hi)
    growth, inverse_growth=multiplier(max_mu),multiplier(max_minus)
    acc_error=upper_product(growth,defect_total+jump_total)
    ratio=upper_product(inverse_growth,acc_error)
    assert ratio<SCALE
    inverse_trial=(IV(inverse_growth)/(O-IV(ratio))).hi
    two_time_error=upper_product(upper_product(acc_error,inverse_trial),SCALE+growth)
    cert={
        "branch":branch,"taylor_tile_certificate_rows":certs,
        "coefficient_order":["rounding","tail","coefficient_remainder","background","interface"],
        "continuous_fundamental_error":scalar_text(acc_error),
        "uniform_transition_error":scalar_text(two_time_error),
        "growth":scalar_text(growth),"inverse_growth":scalar_text(inverse_growth),
        "approximate_inverse_norm_bound":scalar_text(inverse_trial),
    }
    return nodes,polys,cert,two_time_error,inverse_trial,growth


def evaluate_poly(poly,q):
    result=Z
    for c in reversed(poly.coeff):
        result=c+result*IV.fraction(q)
    return result


def instantaneous_maps(variables,poly,error,readout,drive):
    data=[]
    for k in range(TILES+1):
        var=[evaluate_poly(p,Q(k,TILES))+IV(-error,error) for p in poly]
        env=interval_env(variables,var)
        ev=bg.evaluator(env)
        out=bg.intervals(readout,ev)
        B=bg.intervals(drive,ev)
        # Actual gamma and normalized number-rate source coefficients.
        a,H,u,v,r,du,dv,dr,p,psi,rho=var
        sigma=positive_radius(env,*variables[2:4])
        gamma=sigma*r*IV.rational(3,7)
        tau_rad=-(u*du+v*dv)/(rho*sigma)
        tau_r=-dr/rho
        data.append((out,B,gamma,(tau_rad,tau_r)))
    return data


def midpoint_matrix(values):
    return np.array([[bg.display(v.center().lo) for v in row] for row in values])


def interval_response(fund,maps,inverse_bound,transition_error):
    rows=[]
    for j,(_,drive,_,_) in enumerate(maps):
        trial=np.linalg.solve(midpoint_matrix(fund[j]),midpoint_matrix(drive))
        trial=[[IV.fraction(Q(float(x))).center() for x in row] for row in trial]
        residual=norm((u-v).abs_upper() for row,target in zip(matmul(fund[j],trial),drive)
                      for u,v in zip(row,target))
        initial_error=upper_product(residual,inverse_bound)
        drive_cap=norm(v.abs_upper() for row in drive for v in row)
        for i in range(j,len(maps)):
            R=maps[i][0]
            drive_state=matmul(fund[i],trial)
            resp=matmul(R,drive_state)
            matrix_cap=norm(v.abs_upper() for row in fund[i] for v in row)
            absolute=upper_product(initial_error,matrix_cap)+upper_product(transition_error,drive_cap)
            result=[[v+IV(-cap,cap) for v in row]
                    for row,r in zip(resp,R) for cap in (upper_product(absolute,norm(x.abs_upper() for x in r)),)]
            rows.append((i,j,result))
    return rows


def continuous_output_error(variables,box,bg_error,readout,drive,transition_error,growth):
    env=interval_env(variables,box)
    ev=bg.evaluator(env)
    errors=[]
    B_lip=proof_lipschitz(drive,variables,env)
    # The drive embeds two unit orthogonal readouts into velocities.
    # The normalized readout pair has exact spectral norm 1/4.
    approx=transition_error+growth
    for index,output in enumerate((readout[:2,:],readout[2:3,:],readout[3:4,:])):
        upper=IV.rational(1,4).hi if index==0 else bg.matnorm(output,ev)
        L=proof_lipschitz(output,variables,env)
        error=upper_product(upper,transition_error)
        error+=upper_product(approx,upper_product(bg_error,upper_product(upper,B_lip)+L))
        errors.append(error)
    return errors


def calculate():
    variables,flow,initial,reflected,C,delta,readout,drive,checks=setup()
    def check(n,p,*_):
        checks[n]=bool(p)
    pol,box,err,cert=bg.background_certificate(variables,flow,initial,check)
    _,ref_box,ref_err,ref_cert=bg.background_certificate(
        variables,flow,reflected,lambda n,p,*val:check("reflected_"+n,p,*val))
    checks["reflected_constraint_pivots_stay_in_declared_nonzero_mode_domain"]=(
        ref_box[0].lo>0 and ref_box[2].lo>0 and ref_err>0)
    maps=instantaneous_maps(variables,pol,err,readout,drive)
    results,payload={},{"background":cert["polynomial"]}
    values={}
    for name,G in (("candidate",C),("constant_strength_control",C+delta)):
        nodes,poly,proof,uniform,inverse,growth=propagate(G,variables,pol,box,err,name)
        errors=continuous_output_error(variables,box,err,readout,drive,uniform,growth)
        checks[name+"_continuous_displacement_error_below_frozen_target"]=(
            errors[0]<IV.rational(1,10**10).lo)
        values[name]=interval_response(nodes,maps,inverse,uniform)
        results[name]={
            **proof,"continuous_output_error_bounds":list(map(scalar_text,errors)),
        }
        payload[name]=poly
        print("certified "+name+" transition",flush=True)
    cand,cont=map(dict_from_rows,(values["candidate"],values["constant_strength_control"]))
    comparison=[[x-y for x,y in zip(a,b)] for a,b in zip(cand[TILES,0],cont[TILES,0])]
    def bulk(i,j):
        _,_,gamma,src=maps[i]
        disp=cont[i,j]
        return [(gamma-IV.rational(3,7))*(src[1]*disp[0][k]+src[0]*disp[1][k]) for k in range(2)]
    mismatch=bulk(TILES,0)
    checks["full_conditional_candidate_cross_differs_from_constant_control_both_directions"]=(
        comparison[0][1].hi<0 and comparison[1][0].hi<0)
    checks["constant_control_fails_continued_original_number_ledger"]=mismatch[0].hi<0
    checks["zero_separation_displacement_with_outward_interval"]=all(
        v.contains(0) for table in (cand,cont) for i in range(TILES+1)
        for row in table[i,i][:2] for v in row)
    captured={
        "mode":MODE,"time_end":str(T),"tiles":TILES,"local_polynomial_degree":DEG,
        "integer_endpoint_scale":str(SCALE),"background":cert,"reflected_background":ref_cert,
        "candidate_minus_control_terminal_observable":encode_matrix(comparison),
        "control_number_ledger_bulk_terminal":list(map(IV.encode,mismatch)),
        "maps_by_time":[{"number_jump":list(map(IV.encode,src)),
                          "portal_strength":gamma.encode()} for _,_,gamma,src in maps],
        "branches":results,"reflected_cross_response":"EXACT_ZERO_BOTH_DIRECTIONS",
        "continued_original_ledger_matching":"FAIL_CONSTANT_STRENGTH_COMPARATOR",
        "impulse_work_per_proper_volume":"1/2 per unit impulse in both branches and directions",
        "triangular_samples":{name:[[i,j,encode_matrix(M)] for i,j,M in table]
                              for name,table in values.items()},
    }
    return checks,captured,payload


def dict_from_rows(rows):
    return {(i,j):value for i,j,value in rows}


def encode_matrix(A):
    return [[v.encode() for v in row] for row in A]


def main():
    parser=argparse.ArgumentParser()
    options=parser.add_mutually_exclusive_group(required=True)
    options.add_argument("--out",type=Path)
    options.add_argument("--replay",type=Path)
    args=parser.parse_args()
    pins=dict(load(PARENT)["source_pins"])
    for rel in (SELF,SPEC,PARENT,*INPUTS):
        v=digest(ROOT/rel)
        assert rel not in pins or pins[rel]==v,rel
        pins[rel]=v
    before=snapshot(pins)
    checks,details,poly=calculate()
    checks["all_pinned_files_and_sidecars_preserved"]=snapshot(pins)==before
    payload=gzip.compress(enc(poly),mtime=0)
    result={"kind":"R4C1_PORTAL_TWO_TIME_V1","checks":[{"name":k,"passed":bool(v)} for k,v in checks.items()],
            "details":details,"source_pins":pins,
            "polynomial_artifact_sha256":bg.SHA(payload),"scope":"CONDITIONAL_OLD_B1_ELL4_LINEAR_ONLY",
            "physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED"}
    raw=enc(result)
    files={"receipt.json":raw,"fundamental.json.gz":payload}
    if args.out:
        args.out.mkdir(parents=True,exist_ok=False)
        for name,body in files.items():
            p=args.out/name
            p.write_bytes(body)
            Path(str(p)+".sha256").write_text(digest(p)+"\n",encoding="ascii")
    else:
        for name,body in files.items():
            assert (args.replay/name).read_bytes()==body,name
    failed=[key for key,passed in checks.items() if not passed]
    print(json.dumps({"checks":len(checks),"failed":failed,"pins":len(pins),"replay":bool(args.replay)}))
    assert not failed,failed


if __name__=="__main__":
    main()
