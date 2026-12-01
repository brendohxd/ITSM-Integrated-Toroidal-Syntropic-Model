"""Independent periodic flattened operator and moving-rate control."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FLATTENED_RECIPROCAL_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_flattened_reciprocal_rate_v1_20261130/receipt.json"


def calculate():
    z,t = sp.symbols("z t",real=True)
    D = lambda value: sp.diff(value,z)
    phase = z+t*sp.sin(z)/6
    J = D(phase)
    scale = 2+t
    r,s = sp.exp(sp.sin(z)/5),sp.exp(-sp.sin(z)/5)
    V = scale**2/J**2
    C = sp.Matrix([[0,r],[-s,0]])
    R = sp.sqrt(J)*sp.diag(sp.sqrt(r),sp.sqrt(s))
    skew = sp.Matrix([[0,1],[-1,0]])
    one = -R.inv()*C*(D(V*J)*R+2*V*J*D(R))
    two = -R.inv()*C*V*J**2*R
    local = -R.inv()*C*D(V*D(R))
    moving_speed = sp.diff(phase,t)
    shift = sp.cos(z)/7
    field = sp.Matrix([sp.sin(phase),sp.cos(phase)])
    original = R*field
    moving_output = (
        R.inv()*(shift*D(original)-sp.diff(original,t))
        -(shift*J-moving_speed)*D(field)/J
        -R.inv()*(shift*D(R)-sp.diff(R,t))*field
    )
    points = ((0,0),(0,sp.Rational(1,3)),(sp.pi/2,sp.Rational(1,5)))

    def exact_at(expression):
        return all(
            expression.subs({z:point,t:time}).applyfunc(sp.simplify) == sp.zeros(*expression.shape)
            for point,time in points
        )

    rate_log = sp.diff(sp.log(V),t)
    rate_defect = sp.diff(J,t)-J*(sp.diff(scale,t)/scale-rate_log/2)
    diagonal_drift = R.inv()*(shift*D(R)-sp.diff(R,t))
    physical_drift = sp.diag(
        (shift*D(sp.log(r))-sp.diff(sp.log(r),t))/2,
        (shift*D(sp.log(s))-sp.diff(sp.log(s),t))/2,
    )-sp.eye(2)*D(shift)/2
    split_defect = diagonal_drift-sp.eye(2)*D(shift*J-moving_speed)/(2*J)-physical_drift
    return {
        "skew_transport_split_cancels_the_coordinate_jacobian_rate": exact_at(split_defect),
        "direct_two_rows_flatten_to_common_retained_time_dependent_speed": (
            exact_at(two+scale**2*skew) and sp.diff(scale**2,t) != 0
        ),
        "transformed_first_order_is_symmetric_with_its_exact_zero_order_partner": (
            exact_at(one-one.T) and exact_at(local+local.T-D(one)/J)
        ),
        "moving_advection_has_the_coordinate_rate_with_correct_sign": (
            exact_at(moving_output) and moving_speed.subs(z,sp.pi/2) != 0
        ),
        "degree_one_jacobian_rate_keeps_the_global_speed_term": (
            sp.simplify(rate_defect) == 0
            and sp.simplify(rate_defect+J*sp.diff(scale,t)/scale) != 0
        ),
    }, {"fixture":"DIRECT_FULL_PERIODIC_FLATTENED_WEIGHT_AND_ADVECTION"}


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
