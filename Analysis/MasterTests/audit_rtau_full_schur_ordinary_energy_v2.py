"""Independent upper energy projection and gain-of-one adjoint controls."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_full_schur_ordinary_energy_v2_20261130/receipt.json"


def calculate():
    S = sp.Matrix([[3, 1, 1], [1, 4, 2], [1, 2, 6]])
    D = sp.diag(1, 3, 5)*sp.I
    band = sp.eye(3)[:, :2]
    x = band*sp.Matrix([1, 2])
    F = sp.Matrix([3, -2, 5])
    v = band*(band.T*S*band).inv()*band.T*S*F
    e = v-F
    u = D**2*x
    commutator = S*D**2-D**2*S

    L = sp.Matrix([[1, 2, 3], [4, 5, 6], [0, -1, 1]])
    derivative_of_adjoint = -(D*L).H + D*L.H-L.H*D
    z, t = sp.symbols("z t")
    sigma, psi, pi = (sp.Function(k)(z, t) for k in ("sigma", "psi", "pi"))
    alpha = 2 + sp.sin(z)
    primitive = sp.Function("primitive")(z, t)
    w = sigma-primitive-alpha*psi.diff(z)
    shift = 1 + sp.cos(z)
    material = lambda g: g.diff(t)-shift*g.diff(z)
    density_tail = w.diff(t)-shift*w.diff(z)-material(sigma)
    retained = -material(primitive)-alpha*material(psi.diff(z))+shift*alpha.diff(z)*psi.diff(z)
    return {
        "order_two_metric_projection_identity_keeps_nonzero_commutator": (
            (D**4*x).dot(S*e) == 0 and u.dot(S*D**2*e) == u.dot(commutator*e)
            and u.dot(commutator*e) != 0
        ),
        "gain_of_one_adjoint_uses_derivative_commutator": (
            derivative_of_adjoint == D*L.H and D*L.H != -(D*L).H
        ),
        "fixed_density_coordinates_keep_primitive_and_clock_gradient_sources": (
            sp.expand(density_tail-retained) == 0 and sp.expand(retained) != 0
        ),
    }, {"fixture": "INDEPENDENT_WEIGHTED_ORDINARY_PROJECTION_ADJOINT_AND_DENSITY_TRANSPORT"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT) 
