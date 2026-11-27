"""Explicit static reconstruction rows; never erase or repair input residuals."""
import sympy as s


def momentum(A,B,Omega,rho,g,known,eta,mean,primitive,expand):
    apply=lambda M,fn:M.applyfunc(fn)
    ez=s.Matrix([0,0,1])
    normalizer=apply(Omega*A,mean)
    v=apply(g,primitive)-ez*primitive(rho)*mean(g[2])-known
    constant=normalizer.inv()*(eta-apply(Omega*A*v,mean))
    e=apply(A*(v+constant),expand)
    means=apply(g,mean)
    defect=s.Matrix([-means[0],-means[1],-rho*means[2]])
    return dict(momentum=e,momentum_range=means,expected_local_defect=defect,
                mean_defect=apply(Omega*e,mean)-eta,normalizer=normalizer)


def clock_density(M,volume,rho,p,Fp,Fps,b,Z,beta,w,Txi,sigma,force_q_variation,chi,dchi,xi,zeta):
    return M*(w+Txi-p*Fps*dchi-(p/volume)*xi+(rho+p*Fp)*sigma
              +force_q_variation-beta*rho*chi-b*Z*zeta)


def phase_charge(u,v,pu,pv,du,dv,dpu,dpv):
    return u*dpv-v*dpu+pv*du-pu*dv


def residual_rows(auxiliary_g,momentum_g,clock_current,phase_current,mean,clock_target=0,phase_target=0):
    """All six rows must vanish for these original linear constraints/charges."""
    return dict(auxiliary=mean(auxiliary_g),momentum=[mean(x) for x in momentum_g],
                clock_charge=mean(clock_current)-clock_target,
                phase_charge=mean(phase_current)-phase_target)
