"""Separate finite-Laurent primitive and density/Legendre chain-rule audit."""
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run, ROOT

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = 'Theory/Gates/RES-001/RES001_RTAU_DENSITY_CHART_BRIDGE_V1_SPEC_2026-11-25.md'
PARENT = 'Analysis/MasterTests/outputs/rtau_density_chart_bridge_v1_20261125/receipt.json'


def calculate():
    x = s.symbols('x',nonzero=True)
    expand = lambda a:s.expand(s.cancel(a))
    mean = lambda a:expand(a).coeff(x,0)
    derivative = lambda a:expand(s.I*x*s.diff(a,x))
    sn = (x-1/x)/(2*s.I)
    cs = (x+1/x)/2
    J = 1+sn/5
    y = sn-(x*x+x**-2)/4
    xi_old = expand(2+derivative(y))
    offset = mean(J*y)
    local_P = y-offset
    normalization = -mean(local_P)
    transported = expand(local_P+normalization)
    checks = {
        'Laurent_density_original_mean':mean(xi_old)==2,
        'Laurent_coordinate_mean_zero':mean(J*local_P)==0,
        'Laurent_weighted_constant_retained':normalization==s.Rational(1,10),
        'Laurent_weighted_primitive_mean_zero':mean(transported)==0,
        'Laurent_derivative_density_residual':expand(derivative(transported)-(xi_old-2))==0,
        'Laurent_wrong_residual_leaves_nonzero_defect':expand(2*(1-J))!=0,
        'Laurent_primitive_normalization_not_optional':mean(local_P)!=0,
    }
    # Independently differentiate the densitized force energy using d(pi)=d(mu F_p).
    mu,N,p,F,Fp,Fs,Fq,Fpp,Fps,Fpq=s.symbols('mu N p F Fp Fs Fq Fpp Fps Fpq')
    dm,dN,dp,ds,dq,xi=s.symbols('dm dN dp ds dq xi')
    e=p*Fp-F
    de=p*(Fpp*dp+Fps*ds+Fpq*dq)-Fs*ds-Fq*dq
    dMe=mu*e*dN+N*e*dm+N*mu*de
    dPi=Fp*dm+mu*(Fpp*dp+Fps*ds+Fpq*dq)
    canonical=N*mu*(e*dN/N-F*dm/mu-Fs*ds-Fq*dq)+N*p*dPi
    checks['independent_densitized_Legendre_cancellation']=s.expand(dMe-canonical)==0
    rho,b,Z,dZ,chi,beta,sigma,dSigma=s.symbols('rho b Z dZ chi beta sigma dSigma')
    dM= N*mu*(sigma-beta*chi)
    dI_chain=N*mu*dSigma+(rho+e+b*Z*Z/2)*dM-dMe-b*N*mu*Z*dZ-b*Z*Z*dM/2
    dI_chain=dI_chain.subs(dN,-beta*N*chi).subs(dm,mu*sigma)
    target=N*mu*(dSigma+(rho+p*Fp)*sigma-beta*rho*chi+Fq*dq+Fs*ds-p*dPi.subs(dm,mu*sigma)/mu-b*Z*dZ)
    checks['independent_total_compensated_density_chain']=s.expand(dI_chain-target)==0
    checks['separate_volume_deletion_rejected']=s.diff(s.expand(target),sigma)!=0
    checks['separate_auxiliary_deletion_rejected']=s.diff(target,dZ)==-b*N*mu*Z
    checks['separate_force_geometry_deletion_rejected']=s.diff(target,dq)!=0
    return checks,{
        'audit_scope':'FINITE_LAURENT_TRANSPORT_AND_DENSITIZED_LEGENDRE_ALGEBRA',
        'physical_background_admission':'NOT_ESTABLISHED',
        'generic_joint_inverse':'NOT_ESTABLISHED',
    }


if __name__ == '__main__':
    run(calculate,SELF,SPEC,PARENT)
