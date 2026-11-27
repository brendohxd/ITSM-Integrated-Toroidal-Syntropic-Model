"""V1 independent bounds/row audit plus a separate original-charge derivation."""
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run,ROOT
from audit_rtau_projected_joint_v1 import calculate as earlier,CERT,LIFT,WEAK

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_offrange_charge_v1_20261125/receipt.json'
EXTRA=[CERT,LIFT,WEAK,'Analysis/MasterTests/audit_rtau_projected_joint_v1.py']


def calculate():
    checks,details=earlier()
    b,M,Z,deltaZ,deltaLap=s.symbols('b M Z deltaZ deltaLap')
    other,total,e=s.symbols('other total e')
    # Differentiate I_reg=b M(Z^2/2+Z Lap) separately from the compensation.
    Lap=s.symbols('Lap')
    reg=b*M*(Z*Z/2+Z*Lap)
    dreg=s.diff(reg,Z)*deltaZ+s.diff(reg,Lap)*deltaLap
    dcomp=b*M*Z*deltaZ
    difference=s.expand((dreg+dcomp).subs(Lap,-Z))
    checks['independent_offrange_original_charge_identity']=s.expand(difference-b*M*Z*(deltaZ+deltaLap))==0
    checks['independent_compatible_charge_identity']=s.expand(difference.subs(deltaZ,-deltaLap))==0
    details['additional_scope']='SEPARATE_OFFRANGE_REGULATOR_AND_COMPENSATION_DIFFERENTIAL'
    return checks,details


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,EXTRA)
