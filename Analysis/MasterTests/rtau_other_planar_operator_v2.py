"""Unspecialized other-sector canonical coefficients and clock-column controls."""
from pathlib import Path
import importlib.util
import sympy as s
import mpmath as mp
from rtau_component_record_v1 import run,ROOT
from rtau_other_action_factory_v1 import build,coefficients

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_OTHER_PLANAR_OPERATOR_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_compensated_auxiliary_bridge_v2_20261125/receipt.json'
HELPER='Analysis/MasterTests/rtau_other_action_factory_v1.py'
FACTORY='Analysis/MasterTests/r4c1_canonical_density_factory_v1.py'
EXTRA=['Analysis/MasterTests/rtau_other_planar_operator_v1.py','Theory/Gates/RES-001/RES001_RTAU_PLANAR_FOLLOWTHROUGH_V1_FAILURES_2026-11-25.md',HELPER,FACTORY,'Theory/Gates/RES-001/RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md',
 'Theory/Gates/RES-001/RES001_RTAU_COMPENSATED_SOURCE_CHART_V1_REPORT_2026-11-03.md',
 'Theory/Gates/RES-001/RES001_RTAU_OTHER_SECTOR_LAPSE_IDENTITY_V1_REPORT_2026-11-03.md']


def load(rel):
    spec=importlib.util.spec_from_file_location('other_planar_canonical_environment',ROOT/rel)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod


def calculate():
    n,nz,p1,p2,u1,u2,b1,b2,K,G,Bz,V,F=s.symbols('N Nz p1 p2 u1 u2 b1 b2 K G Bz v F')
    rv1=n*u1-b1*nz;rv2=n*u2-b2*nz
    L=n*(F+G)-nz*K
    B=b1*p1+b2*p2-K
    current=L-p1*rv1-p2*rv2-(nz*B+n*Bz)
    canonical=F-p1*u1-p2*u2+G-Bz
    checks={'exact_canonical_lapse_gradient_cancellation':s.expand(current/n-canonical)==0,
            'exact_normalized_clock_independence':s.diff(canonical,n)==0 and s.diff(canonical,nz)==0,
            'omitting_improvement_changes_clock_column':s.diff(s.expand((L-p1*rv1-p2*rv2)/n),nz)!=0}
    mp.mp.dps=90;mp.iv.dps=55;iv=mp.iv
    lo=lambda a:mp.mpf(iv.mpf(a)._mpi_[0]);hi=lambda a:mp.mpf(iv.mpf(a)._mpi_[1]);ab=lambda a:max(abs(lo(a)),abs(hi(a)))
    fac=load(FACTORY);env=fac.prepare();J=env['J'];D=env['D'];hj=env['hj'];grad=env['gradient']
    original=env['env']['env']['action'].body.body
    evaluate,meta=build(env)
    checks['parent_engine_not_mutated']=original is env['env']['env']['action'].body.body and original is not meta['isolated_body']
    checks['other_sector_exact_removal_manifest']=set(meta['removed'])=={'gp','gz','Y','force','reg'}
    records=[];tol=mp.mpf('1e-27')
    for label,t0,t1,t2,m1,m2,c in [('A',iv.mpf(1)/10,iv.mpf(1)/31,-iv.mpf(1)/47,iv.mpf(1)/7,-iv.mpf(1)/9,iv.mpf(3)/2),('B',-iv.mpf(1)/8,iv.mpf(1)/37,iv.mpf(1)/53,-iv.mpf(1)/11,iv.mpf(1)/13,iv.mpf(5)/4)]:
        print('starting fixture '+label,flush=True)
        y,_=env['state'](J.variable(iv.mpf('.3')),False)
        t=J(coefficients=[t0,t1,t2])
        g00=2+3*t*t;g01=3*t;g11=J(3)
        h=[g00+m1*m1/c,g01+m1*m2/c,J(m1),g11+m2*m2/c,J(m2),J(c)]
        for i,val in enumerate(h):
            y[i]=val;y[28+i]=J(coefficients=[val.c[1],2*val.c[2],iv.mpf(0)])
        full=env['evaluate'](y);other=evaluate(y);raw=evaluate(y,True)
        cc=coefficients(env,y,other);pi=cc['pi'];M=cc['measure'].c[0]
        checks[label+'_ordinary_momenta_unchanged']=max(ab((pi[i]-grad(full,14+i)).c[0]) for i in range(12))<tol
        checks[label+'_exact_zero_clock_auxiliary_momenta']=all(not pi[i].g if hasattr(pi[i],'g') else all(a==0 for a in pi[i].c) for i in ()) if False else all(all(a==0 for a in pi[i].c) for i in (12,13))
        mat=[[hj(other,14+i,14+j).c[0] for j in range(12)] for i in range(12)]
        midpoint=mp.matrix([[(lo(a)+hi(a))/2 for a in row] for row in mat])
        inverse=mp.inverse(midpoint)
        pre=[[iv.mpf(mp.nstr(inverse[i,j],85)) for j in range(12)] for i in range(12)]
        gap=max(sum(ab(iv.mpf(int(i==j))-sum((pre[i][k]*mat[k][j] for k in range(12)),iv.mpf(0))) for j in range(12)) for i in range(12))
        checks[label+'_twelve_rate_temporal_inverse_validated']=gap<mp.mpf('.5')
        assert gap<mp.mpf('.5')
        inverse_bound=max(sum(ab(a) for a in row) for row in pre)/(1-gap)
        def solve(rhs):
            sol=mp.lu_solve(midpoint,mp.matrix([(lo(a)+hi(a))/2 for a in rhs]))
            candidate=[iv.mpf(mp.nstr(a,85)) for a in sol]
            error=inverse_bound*max(ab(rhs[i]-sum((mat[i][k]*candidate[k] for k in range(12)),iv.mpf(0))) for i in range(12))
            return [iv.mpf([lo(a)-error,hi(a)+error]) for a in candidate]
        nv,vol,gamma,Ki,flux=env['geometry'](y[:14],y[28:42])
        expected_flux=nv*gamma*sum((Ki[i][2]*pi[6+i] for i in range(3)),J(0))-nv*cc['MP2']*flux/2
        checks[label+'_raw_lapse_gradient_improvement']=max(ab((grad(raw,49)-expected_flux/nv).c[k]) for k in (0,1))<tol
        trace=[g00.c[0],g01.c[0],iv.mpf(0),g11.c[0],iv.mpf(0),iv.mpf(0)]+[iv.mpf(0)]*8
        qm=sum(Ki[i][j].c[0]*[m1,m2][i]*[m1,m2][j] for i in range(2) for j in range(2))/(c*c)
        principal=-cc['MP2']*(2/c+qm)/2
        checks[label+'_actual_general_Schur_trace_principal']=ab(sum(cc['C2'][i]*trace[i] for i in range(14))-principal)<tol
        clock_error=max(ab(cc[key][12]) for key in ('C0','C1','C2'))
        checks[label+'_actual_local_clock_column_zero']=clock_error<tol
        checks[label+'_auxiliary_column_absent']=max(ab(cc[key][13]) for key in ('C0','C1','C2'))<tol
        checks[label+'_metric_momentum_derivatives_absent']=all(ab(cc['D1'][i])==0 for i in (2,4,5))
        errors=[]
        for probe in ('clock','trace','all_ordinary'):
            print('checking '+label+' '+probe,flush=True)
            if probe=='clock':
                dq=[J(0) for _ in range(14)];dq[12]=J(coefficients=[iv.mpf(1)/17,-iv.mpf(1)/19,iv.mpf(1)/46])
            elif probe=='trace':dq=[J(coefficients=[iv.mpf(0),iv.mpf(0),a/2]) for a in trace]
            else:dq=[J(coefficients=[iv.mpf(i+1)/101,-iv.mpf(i+2)/103,iv.mpf(i+3)/214]) for i in range(12)]+[J(0),J(0)]
            dp=[J(0) for _ in range(14)]
            if probe=='all_ordinary':dp=[J(coefficients=[iv.mpf(i+1)/109,-iv.mpf(i+2)/113,iv.mpf(0)]) for i in range(12)]+[J(0),J(0)]
            dd=[J(coefficients=[a.c[1],2*a.c[2],iv.mpf(0)]) for a in dq]
            rhs=[dp[i]-sum((hj(other,14+i,k)*dq[k]+hj(other,14+i,28+k)*dd[k] for k in range(14)),J(0)) for i in range(12)]
            v0=solve([a.c[0] for a in rhs])
            v1=solve([rhs[i].c[1]-sum((hj(other,14+i,14+k).c[1]*v0[k] for k in range(12)),iv.mpf(0)) for i in range(12)])
            dv=[J(coefficients=[a,b,iv.mpf(0)]) for a,b in zip(v0,v1)]+[J(0),J(0)]
            dy=dq+dv+dd+[J(0)]*6
            dpc=[sum((hj(other,14+i,k)*dy[k] for k in range(48)),J(0)) for i in range(14)]
            checks[label+'_canonical_variation_'+probe]=max(ab((dpc[i]-dp[i]).c[k]) for i in range(14) for k in (0,1))<tol
            dn=-env['beta']*nv*dq[12]
            dnz=-env['beta']*(nv*dd[12]-env['beta']*nv*y[40]*dq[12])
            draw=dy+[dn,dnz]
            dFlux=dn*grad(raw,49)+nv*sum((hj(raw,49,k)*draw[k] for k in range(50)),J(0))
            dl=env['lie'](dq,dd,y[42:45],y[45:48])
            dI=sum((grad(other,k)*dy[k] for k in range(48)),J(0))-sum((dpc[i]*cc['normal_rates'][i]+pi[i]*(dv[i]-dl[i]) for i in range(12)),J(0))
            logvol=sum((Ki[i][j]*[[dq[0],dq[1],dq[2]],[dq[1],dq[3],dq[4]],[dq[2],dq[4],dq[5]]][i][j] for i in range(3) for j in range(3)),J(0))/2
            direct=(dI.c[0]-dFlux.c[1])/M-cc['Sigma']*(logvol.c[0]-iv.mpf(env['beta'])*dq[12].c[0])
            assembled=sum((cc['C0'][i]*dq[i].c[0]+cc['C1'][i]*dq[i].c[1]+cc['C2'][i]*2*dq[i].c[2]+cc['D0'][i]*dp[i].c[0]+cc['D1'][i]*dp[i].c[1] for i in range(14)),iv.mpf(0))
            error=ab(direct-assembled);errors.append(error)
            checks[label+'_direct_raw_normalized_operator_'+probe]=error<tol
        records.append({'fixture':label,'temporal_inverse_contraction_upper':mp.nstr(gap,30),'local_clock_column_defect_upper':mp.nstr(clock_error,30),'raw_comparison_defect_upper':mp.nstr(max(errors),30),'scope':'OFF_SHELL_NONCONFORMAL_MIXED_MODULUS_JETS'})
    return checks,{'controls':records,'local_clock_column':'EXACTLY_ZERO_UNDER_ORDINARY_LEGENDRE_RECONSTRUCTION','clock_momentum_constraint_feedback':'RETAINED','general_joint_inverse':'NOT_ESTABLISHED','physical_domain':'OPEN'}


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,EXTRA)
