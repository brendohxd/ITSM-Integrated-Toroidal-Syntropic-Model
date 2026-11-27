"""Check that the compatible density witness is not a residual spatial orbit."""

from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_DENSITY_GAUGE_EXCLUSION_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_density_residual_matrix_audit_v1_20261127/receipt.json"
KERNEL = "Analysis/MasterTests/outputs/rtau_density_source_kernel_v1_20261127/receipt.json"
GAUGE = "Theory/Gates/RES-001/RES001_R4C1_RTAU_SPATIAL_GAUGE_V1_REPORT_2026-10-31.md"


def calculate():
    z,x,y = s.symbols("z x y",real=True)
    Dx = (x,y,z)
    a,X,Y,Z = [s.Function(name)(z) for name in ("a","X","Y","Z")]
    xi = (X,Y,Z)
    h = a**2*s.eye(3)
    lie = s.Matrix(3,3,lambda i,j:s.expand(sum(
        xi[k]*s.diff(h[i,j],Dx[k])+h[k,j]*s.diff(xi[k],Dx[i])+h[i,k]*s.diff(xi[k],Dx[j])
        for k in range(3))))
    c,phase = s.symbols("c phase",real=True)
    u = 1+s.cos(z)/17000
    v = s.cos(2*z)/19000
    du = Z*s.diff(u,z)-phase*v
    dv = Z*s.diff(v,z)+phase*u
    checked = json.loads((ROOT/KERNEL).read_bytes())
    checks = {
        "all_mixed_components_use_actual_conformal_metric":
            lie[0,2]==a**2*s.diff(X,z) and lie[1,2]==a**2*s.diff(Y,z),
        "longitudinal_primitive_keeps_nonzero_constant":
            s.simplify(lie[2,2]-2*a*s.diff(a*Z,z))==0
            and s.simplify(lie[2,2].subs(Z,c/a).doit())==0,
        "combined_global_phase_cannot_preserve_matter_on_slice":
            s.factor(dv.subs(z,0))==s.Rational(17001,17000)*phase,
        "remaining_longitudinal_spatial_shift_cannot_preserve_u":
            s.simplify(du.subs({phase:0,Z:c/a}).subs(z,s.pi/2)
                       +c/(17000*a.subs(z,s.pi/2)))==0,
        "transverse_translations_do_not_generate_the_trace":
            lie[0,0].subs(Z,0)==0 and lie[1,1].subs(Z,0)==0,
        "nonzero_compatible_trace_bound_inherited":
            checked["details"]["trace_H1_unit_L2_source_strict_lower"]=="189/1000"
            and all(c["passed"] for c in checked["checks"]),
    }
    return checks,{
        "scope":"RESIDUAL_PLANAR_SPATIAL_AND_CONSTANT_GLOBAL_U1_ONLY",
        "compatible_witness_is_pure_spatial_gauge":False,
        "physical_symplectic_normalization":"OPEN",
        "full_time_gauge_classification":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(KERNEL,GAUGE))
