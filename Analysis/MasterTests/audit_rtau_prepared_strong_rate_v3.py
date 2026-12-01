"""Independent exact controls for the prepared gauge and density rate."""
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_PREPARED_STRONG_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_prepared_strong_rate_v1_20261130/receipt.json"


def calculate():
    z, t = sp.symbols("z t", real=True)
    beta = sp.Rational(2, 5)
    q, slope, n, nz = sp.symbols("q s N Nz", real=True)
    raw = n*q**2+nz*(slope+slope**2)+n*nz*q*slope+nz**2
    lapse = sp.exp(-beta*q)
    subs = {n: lapse, nz: -beta*lapse*slope}
    reduced = raw.subs(subs, simultaneous=True)
    local = (raw.diff(q)-beta*n*raw.diff(n)-beta*nz*raw.diff(nz)).subs(subs, simultaneous=True)
    flux = (raw.diff(slope)-beta*n*raw.diff(nz)).subs(subs, simultaneous=True)

    lam = sp.Function("lambda")(t, z)
    psi = sp.Function("psi")(t, z)
    z_aux = -sp.exp(-2*lam)*(psi.diff(z, 2)+lam.diff(z)*psi.diff(z))
    expected_aux = -2*lam.diff(t)*z_aux-sp.exp(-2*lam)*(
        psi.diff(z, 2, t)+lam.diff(z, t)*psi.diff(z)+lam.diff(z)*psi.diff(z, t))

    weight, drift = sp.Function("J")(t, z), sp.Function("w")(t, z)
    tensor, mom = sp.Function("a")(t, z), sp.Function("pi")(t, z)
    signature = []
    for power in (0, 1, -1, -2):
        def material(value):
            return value.diff(t)-drift*value.diff(z)
        jacobian_rate = {weight.diff(t): drift*weight.diff(z)+weight*drift.diff(z)}
        d_q = material(weight**power*tensor).subs(jacobian_rate)
        d_p = material(weight**(-1-power)*mom).subs(jacobian_rate)
        q_wanted = weight**power*(material(tensor)+power*drift.diff(z)*tensor)
        p_wanted = weight**(-1-power)*(material(mom)+(-1-power)*drift.diff(z)*mom)
        signature.append(sp.expand(d_q-q_wanted) == 0 and sp.expand(d_p-p_wanted) == 0)

    normal, ds, metric, vol = [sp.Function(n)(t) for n in ("p", "s", "a", "v")]
    p0, s0, a0 = sp.symbols("p0 s0 a0")
    force = (1+a0)*p0**2/2+p0*s0**2/3+a0**2*s0/5
    state = {p0: normal, s0: ds, a0: metric}
    f = force.subs(state)
    canonical = vol*force.diff(p0).subs(state)
    energy = normal*canonical/vol-f
    alpha = -(normal*force.diff(p0, s0).subs(state)+force.diff(s0).subs(state))
    energy_rate = (normal*(canonical.diff(t)-canonical*vol.diff(t)/vol)/vol
                   -force.diff(a0).subs(state)*metric.diff(t)-force.diff(s0).subs(state)*ds.diff(t))
    density = sp.Function("rho")(t)
    aux = sp.Function("Z")(t)
    b = sp.Rational(5, 11)
    sigma = density+energy+b*aux**2/2
    sigma_dot = density.diff(t)+energy_rate+b*aux*aux.diff(t)

    xi = sp.Rational(9, 5)+sp.sin(z)+sp.cos(3*z)
    primitive = -sp.cos(z)+sp.sin(3*z)/3
    data = json.loads((ROOT/PARENT).read_bytes())["details"]
    components = data["rate_norm_caps_numerators"]
    total = sum(components.values())+components["ordinary_q_rate_H3"]+2*components["ordinary_pi_rate_H2"]
    return {
        "raw_lapse_profile_chain_keeps_both_lapse_gradient_terms": (
            sp.expand(reduced.diff(q)-local) == 0
            and sp.expand(reduced.diff(slope)-flux) == 0
            and sp.expand(flux-raw.diff(slope).subs(subs, simultaneous=True)) != 0
        ),
        "time_derivative_of_original_auxiliary_laplacian": (
            sp.expand(z_aux.diff(t)-expected_aux) == 0
            and lam.diff(z, t)*psi.diff(z) != 0
        ),
        "gauge_velocity_advection_and_longitudinal_rate_have_opposite_slot_weights": all(signature),
        "legendre_density_rate_eliminates_proper_acceleration_and_keeps_regulator": (
            sp.expand(sigma.diff(t)-sigma_dot) == 0
            and sp.expand(sigma_dot-alpha*ds.diff(t)).coeff(ds.diff(t)) != 0
        ),
        "clock_momentum_primitive_keeps_the_supplied_mean": (
            primitive.diff(z) == xi-sp.Rational(9, 5)
            and sp.integrate(primitive, (z, 0, 2*sp.pi)) == 0
        ),
        "receipt_bound_counts_finite_partners": total == data["strong_reference_rate_cap_numerator"],
    }, {"scope": "INDEPENDENT_PREPARED_LAPSE_GAUGE_AND_DENSITY_IDENTITIES", "numerical_duration": "OPEN"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
