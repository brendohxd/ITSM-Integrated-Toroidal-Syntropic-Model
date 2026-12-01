"""Independent tensor and periodic checks of the differentiated geometry row."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = (
    "Theory/Gates/RES-001/"
    "RES001_RTAU_DIFFERENTIATED_GEOMETRY_REMAINDER_V1_SPEC_2026-11-29.md"
)
PARENT = (
    "Analysis/MasterTests/outputs/"
    "rtau_differentiated_geometry_remainder_v1_20261130/receipt.json"
)


def calculate():
    z, t = sp.symbols("z t", real=True)
    mode = sp.Symbol("k", positive=True, integer=True)
    sine, cosine = sp.sin(z), sp.cos(z)

    def D(value):
        return sp.diff(value, z)

    shear = sp.Matrix([[1, 0, sine/3], [0, 1, cosine/4], [0, 0, 1]])
    scales = [2+cosine, 1, 2+sine]
    h = shear.T*sp.diag(*(scale**2 for scale in scales))*shear
    inv_shear = shear.inv()
    inverse = inv_shear*sp.diag(*(scale**-2 for scale in scales))*inv_shear.T
    volume = sp.prod(scales)
    stiffness = volume*inverse[2, 2]
    slope = D(sine)
    background = -D(stiffness*slope)/volume
    shift = sp.Matrix([cosine/5, sine/7, sp.cos(mode*z)])
    jacobian = sp.zeros(3)
    jacobian[:, 2] = D(shift)
    lie = shift[2]*D(h)+jacobian.T*h+h*jacobian
    volume_rate = sp.expand(sp.trace(inverse*lie))/2
    inv_rate = -(inverse*lie*inverse)[2, 2]
    stiffness_rate = stiffness*volume_rate+volume*inv_rate
    metric_piece = -volume_rate*background-D(stiffness_rate*slope)/volume
    clock_piece = -D(stiffness*D(shift[2]*slope))/volume
    samples = (0, sp.pi/2, sp.pi)

    def at(value, point):
        return sp.simplify(value.subs(z, point))

    # A second fixture differentiates the perturbed operator before using
    # the logarithmic variations or the advection product rule.
    epsilon = sp.Symbol("epsilon", real=True)
    v = 2+t/3+sine/5
    V = 3+t/4+cosine/7
    delta_v = t*cosine/8+sine/6
    delta_V = t*sine/9+cosine/10
    psi, chi = (1+t)*sine, (2-t)*cosine
    advection, ordinary = sine/11+t/12, (1-t)*sine
    initial_z = -D(V*D(psi))/v
    total = -D((V+epsilon*delta_V)*D(psi+epsilon*chi))/(v+epsilon*delta_v)
    linear = sp.diff(total, epsilon).subs(epsilon, 0)
    H = linear+D(V*D(chi))/v

    def material(value):
        return sp.diff(value, t)-advection*D(value)

    direct = material(linear)+D(V*D(material(chi)-ordinary))/v
    # Subtract the previously treated clock advection commutator.
    clock_commutator = -D(V*D(advection*D(chi)))/v+advection*D(D(V*D(chi))/v)
    direct -= clock_commutator
    m = delta_v/v
    J = delta_V*D(psi)
    sigma_divergence = D(v*advection)/v
    flux = sp.diff(V,t)*D(chi)+material(J)+sigma_divergence*J+V*D(ordinary)
    local = (
        -sp.diff(v,t)*linear/v
        -(sp.diff(v,t)*m/v+material(m))*initial_z
        -m*material(initial_z)+D(sigma_divergence)*J/v
    )
    defect = direct-local+D(flux)/v
    observations = [(point, time) for point in samples for time in (0, sp.Rational(1,3))]
    return {
        "full_nonconformal_tensor_variations_match_planar_volume_and_stiffness": all(
            at(volume_rate-D(volume*shift[2])/volume, point) == 0
            and at(stiffness_rate-shift[2]*D(stiffness)+stiffness*D(shift[2]), point) == 0
            for point in samples
        ),
        "both_full_tensor_gauge_partners_give_scalar_transport": all(
            at(metric_piece+clock_piece-shift[2]*D(background), point) == 0
            for point in samples
        ),
        "omitted_shift_partner_creates_spurious_quadratic_high_mode": (
            sp.Poly(at(clock_piece, 0), mode).coeff_monomial(mode**2) == sp.Rational(1,4)
            and sp.Poly(at(metric_piece, 0), mode).coeff_monomial(mode**2) == -sp.Rational(1,4)
        ),
        "direct_perturbed_operator_has_the_registered_metric_variation": all(
            sp.simplify((H+m*initial_z+D(J)/v).subs({z: point, t: time})) == 0
            for point,time in observations
        ),
        "direct_perturbed_operator_time_rate_matches_complete_flux_and_local_split": all(
            sp.simplify(defect.subs({z: point, t: time})) == 0
            for point,time in observations
        ),
    }, {"fixture": "NONCONFORMAL_PERIODIC_TENSOR_AND_INDEPENDENT_TIME_VARIATION"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
