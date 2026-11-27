"""Weak periodic auxiliary flux inversion; explicit compatible-range conditions."""
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run,ROOT

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_WEAK_JOINT_RANGE_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_weak_joint_range_v1_20261125/receipt.json'
EXTRA=['Theory/Gates/RES-001/RES001_RTAU_PLANAR_FOLLOWTHROUGH_V1_FAILURES_2026-11-25.md','Theory/Gates/RES-001/RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md',
 'Theory/Gates/RES-001/RES001_RTAU_OTHER_PLANAR_OPERATOR_V1_SPEC_2026-11-25.md']


def calculate():
    x=s.symbols('x',nonzero=True);Q=s.Rational
    E=lambda a:s.expand(s.cancel(a))
    D=lambda a:E(s.I*x*s.diff(a,x))
    def terms(a):
        ts=list(s.Add.make_args(E(a)))
        assert all(s.simplify(t/x**t.as_powers_dict().get(x,0)).is_constant(x) for t in ts)
        return ts
    mean=lambda a:E(sum(t for t in terms(a) if t.as_powers_dict().get(x,0)==0))
    P=lambda a:E(sum(t/(s.I*t.as_powers_dict().get(x,0)) for t in terms(a) if t.as_powers_dict().get(x,0)!=0))
    cs=(x+x**-1)/2;sn=(x-x**-1)/(2*s.I)
    inva=2+cs/7;v=1/inva;a=v
    psi=-2*cs-(x*x+x**-2)/56
    b=sn;vlap=D(b)
    f=1+sn/3+(x*x+x**-2)/10
    g=E(vlap*f)
    r=E(-b*f+P(g))
    k=E(-mean(inva*r)/mean(inva))
    dchi=E(inva*(r+k));chi=P(dchi)
    checks={
      'metric_flux_from_actual_background_clock':E(a*D(psi)-b)==0,
      'nonzero_mean_trace_retained':mean(f)==1,
      'auxiliary_compatibility_for_fixture':mean(g)==0,
      'exact_flux_integration_constant':k==Q(1,6),
      'flux_derivative_periodic_mean':mean(dchi)==0,
      'weak_flux_solve_equation':E(D(a*D(chi))+D(b*f)-g)==0,
      'full_auxiliary_equation':E(D(a*D(chi))/v+D(b*f)/v-f*vlap/v)==0,
      'omitted_flux_constant_breaks_periodicity':mean(inva*r)!=0,
    }
    weight=1+cs/9;clock_mean=s.symbols('clock_mean')
    clock=E(chi-mean(weight*chi)+clock_mean)
    checks['clock_weight_normalized']=mean(weight)==1
    checks['clock_weighted_mean_is_retained']=E(mean(weight*clock)-clock_mean)==0
    checks['clock_mean_changes_no_auxiliary_equation']=E(D(clock)-D(chi))==0
    checks['clock_weighted_constant_is_nonzero']=mean(weight*chi)!=0
    badf=1+cs/3;badg=E(vlap*badf);badr=E(-b*badf+P(badg))
    badk=E(-mean(inva*badr)/mean(inva));badchi=P(inva*(badr+badk))
    residual=E(D(a*D(badchi))+D(b*badf)-badg)
    checks['incompatible_trace_not_admitted']=mean(badg)==Q(1,6)
    checks['projected_solve_retains_exact_range_defect']=residual==-Q(1,6)
    # Weighted variance identity: the same identity follows from a double integral.
    u=s.symbols('u0:3',positive=True);rvec=s.symbols('r0:3',real=True)
    left=sum(u[i]*rvec[i]**2 for i in range(3))*sum(u)-sum(u[i]*rvec[i] for i in range(3))**2
    right=sum(u[i]*u[j]*(rvec[i]-rvec[j])**2 for i in range(3) for j in range(i+1,3))
    checks['exact_positive_weighted_variance_identity']=s.expand(left-right)==0
    U=s.Matrix(u);T=s.diag(*u)-U*U.T/sum(u)
    checks['flux_normalizer_self_adjoint']=T==T.T
    checks['flux_normalizer_annihilates_constant']=(T*s.ones(3,1)).applyfunc(s.cancel)==s.zeros(3,1)
    checks['omitted_rank_does_not_annihilate_constant']=s.diag(*u)*s.ones(3,1)!=s.zeros(3,1)
    # Joint block elimination ordering, independent of physical coefficients.
    L=s.Matrix([[3,1],[0,2]]);S=s.Matrix([[1,2],[0,1]]);K=s.diag(-1,-Q(1,4));C=s.Matrix([[1,0],[1,1]])
    feedback=S*K*C
    checks['Neumann_factor_order']=L*(s.eye(2)-L.inv()*feedback)==L-feedback
    checks['wrong_factor_order_detected']=(s.eye(2)-L.inv()*feedback)*L!=L-feedback
    return checks,{
      'flux_constant':'1/6','incompatible_flux_residual':'-1/6',
      'clock_weighted_normalization_shift':str(-mean(weight*chi)),
      'operator_bound':'norm(T_a)_L2_to_L2 <= 1/a_min',
      'feedback_bound':'B_clock*(norm(b)_infty+norm(v*Delta_psi)_infty)/a_min',
      'generic_joint_inverse':'CONDITIONAL_CRITERION_ONLY',
      'physical_range':'AUXILIARY_MOMENTUM_AND_CHARGES_REQUIRED',
      'time_tube':'NOT_ESTABLISHED',
    }


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,EXTRA)
