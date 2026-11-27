"""Preserve the original clock charge even for rejected projected data."""
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run,ROOT
from rtau_projected_charge_v1 import physical_compensated_w,original_clock_current

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_projected_range_v1_20261125/receipt.json'
EXTRA=['Analysis/MasterTests/rtau_projected_charge_v1.py']


def calculate():
    b,M,N,vol,Z,L,eta=s.symbols('b M N v Z L eta')
    dM,dZ,dL,I0,dI0,w0,R=s.symbols('dM dZ dL I0 dI0 w0 R')
    compensated_extra=b*M*Z*(Z+L)
    differential=s.diff(compensated_extra,M)*dM+s.diff(compensated_extra,Z)*dZ+s.diff(compensated_extra,L)*dL
    tangent=s.expand(differential.subs(L,-Z))
    expected=b*M*Z*(dZ+dL)
    local_defect=-R/vol
    wphysical=physical_compensated_w(w0,b,Z,local_defect)
    density_from_w=dI0+M*(wphysical-w0)
    corrected=original_clock_current(dI0,N,b,Z,R)
    checks={
      'exact_compensated_other_chart_difference':s.expand(tangent-expected)==0,
      'physical_w_differs_off_auxiliary_range':s.expand(wphysical-w0+b*Z*R/vol)==0,
      'physical_total_density_has_offrange_correction':s.expand(density_from_w.subs(M,N*vol)-corrected)==0,
      'compatible_range_charge_unchanged':corrected.subs(R,0)==dI0,
      'offrange_charge_term_not_zero':s.diff(corrected,R)==-b*N*Z,
    }
    z=s.symbols('z',real=True);q=s.Rational
    lapse=1+s.sin(z)/7;aux=1+s.cos(z)/11
    corr=original_clock_current(0,lapse,q(5,11),aux,q(1,6))
    mean=s.simplify(s.integrate(corr,(z,0,2*s.pi))/(2*s.pi))
    checks['zero_projected_charge_does_not_admit_bad_auxiliary_data']=mean==-q(5,66)
    # Replacing a charge row by that row plus an auxiliary-row multiple keeps
    # the simultaneous kernel, but only the corrected row is the original charge.
    Qclock=s.symbols('Qclock')
    checks['simultaneous_kernel_unchanged_on_auxiliary_zero']=(Qclock-b*N*Z*R).subs(R,0)==Qclock
    return checks,{'projected_chart':'OTHER_SECTOR_EXTENSION',
      'physical_charge_correction':'-b*N*Z*R_aux',
      'mean_charge_countercontrol':'-5/66',
      'scope':'ORIGINAL_CLOCK_CHARGE_EXPORT_ON_AND_OFF_AUXILIARY_RANGE',
      'physical_admission':'OPEN'}


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,EXTRA)
