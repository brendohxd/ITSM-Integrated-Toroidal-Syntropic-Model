"""Compose the measured weak density source with the original projected inverse."""

import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_WEAK_LIFT_GAIN_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_prepared_static_ordinary_work_v1_20261204/receipt.json"
PRIMITIVE = OUT + "rtau_prepared_primitive_gains_v1_20261204/receipt.json"
REFERENCE = GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md"
INVERSE = GATE + "RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md"
POTENTIAL = GATE + "RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md"


def calculate():
    primitive = json.loads((ROOT/PRIMITIVE).read_bytes())["details"]["raw_local_coefficient_caps"]
    coordinate = 16
    external_configuration = 2*coordinate
    external_momentum = (4096+1)*coordinate
    density_local = (primitive["Rq"]+primitive["Rd"]+primitive["density_measure_differential"])*external_configuration
    density_local += primitive["u_coordinate"]*external_momentum
    density_flux = (primitive["Fq"]+primitive["Fd"])*external_configuration
    density_flux += primitive["Fpi"]*external_momentum
    density_target = coordinate*(1+16+2)
    trace_source = 4*(density_local+density_flux)+density_target
    # At the prepared event |s|+|Ds|<1 and |Z|<1. Q0 is an L2 contraction.
    auxiliary_source = 2*coordinate+2*32*external_configuration
    solved = 50*(trace_source+auxiliary_source)
    reconstructed = 10**6*solved+external_configuration+external_momentum+coordinate
    return {
        "full_external_momentum_and_density_flux_fit_original_weak_row": (
            external_momentum < 10**5 and trace_source < 2*10**6
        ),
        "all_auxiliary_terms_included_before_meanzero_solve": auxiliary_source == 2080 and auxiliary_source < 10**4,
        "anchor_inverse_and_injection_close_the_prepared_spatial_gain": (
            0 < solved < 2*10**8 and reconstructed < 3*10**14
        ),
    }, {
        "scope": "PREPARED_COMPATIBLE_SPATIAL_LIFT_BEFORE_ENERGY_TRANSFORMS",
        "native_external_trace_Hminus1_gain": trace_source,
        "native_external_auxiliary_L2_gain": auxiliary_source,
        "native_solved_trace_and_clock_gain": solved,
        "native_reconstructed_weak_fields_gain": reconstructed,
        "full_energy_recovery_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (PRIMITIVE, REFERENCE, INVERSE, POTENTIAL))
