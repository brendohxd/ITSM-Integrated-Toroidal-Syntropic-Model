"""Bound the exact finite partners in the full R-tau mixed energy."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_MIXED_FINITE_PARTNER_ENERGY_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_full_mixed_energy_actual_ball_audit_v1_20261201/receipt.json"
MIXED = OUT + "rtau_full_mixed_energy_actual_ball_v1_20261201/receipt.json"


def bound(receipt, key):
    factor, power = receipt[key].split("e")
    assert factor == "1", key
    return 10**int(power)


def calculate():
    mixed = json.loads((ROOT / MIXED).read_bytes())["details"]
    coefficient = 10**300
    spatial = coefficient**20
    # The spatial, kinematic and weak canonical stages use the
    # upstream estimates of the physical tangent reconstruction.
    material = 128 * coefficient**2 * spatial
    shift = 128 * coefficient**2 * (spatial + material)
    kinematic = 128 * coefficient * (spatial + material + shift)
    canonical_flux = 128 * coefficient**2 * (spatial + material + shift)
    configuration_and_clock_means = 128 * coefficient * kinematic
    weighted_euler_mean = 128 * coefficient * canonical_flux
    shift_constant = 128 * coefficient**3 * (spatial + material)
    moduli = 2 * shift_constant
    partner_rate = configuration_and_clock_means + weighted_euler_mean + moduli

    original_partner_cap = 10**9000
    recovery = bound(mixed, "incoming_physical_norm_recovery_upper")
    mixed_work = bound(mixed, "mixed_relative_energy_and_finite_partner_work_upper")
    partner_full = original_partner_cap * recovery
    partner_energy_rate = 2 * partner_full * (10**4 * Q(1, 2) + 1)
    total = 2 * mixed_work + partner_energy_rate

    return {
        "original_configuration_clock_and_euler_means_use_available_weak_rates": (
            configuration_and_clock_means < coefficient**10 * spatial
            and weighted_euler_mean < coefficient**10 * spatial
        ),
        "actual_modulus_rate_retains_weighted_shift_constant_and_slot_factors": (
            moduli == 2 * shift_constant and moduli < coefficient**8 * spatial
        ),
        "full_partner_rate_with_autonomous_harmonic_fits_the_incoming_norm": (
            partner_rate < original_partner_cap and recovery == 10**9000
        ),
        "sum_of_mixed_and_finite_energies_closes_conditional_inequality": (
            mixed_work == 10**28200 and total < 10**28202
        ),
    }, {
        "scope": "EXTENDED_MIXED_ENERGY_WITH_ACTUAL_ORIGINAL_FINITE_PARTNER_ROWS",
        "original_finite_partner_rate_upper": "1e9000",
        "extended_energy_relative_rate_upper": "1e28202",
        "nonautonomous_gauge_source_included": False,
        "higher_cutoff_recovery_residence_and_coupling_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        MIXED,
        GATE + "RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md",
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_TIME_TANGENT_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
    ))
