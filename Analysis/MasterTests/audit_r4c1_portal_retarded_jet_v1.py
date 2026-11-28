"""Independent retarded series directly from the reduced original action."""

from pathlib import Path

import sympy as s

from r4c1_portal_retarded_jet_v1 import BASE, ROOT, SELF as MAIN, LIFT, clean, event, load, record


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
PARENT = BASE + "r4c1_portal_retarded_jet_v1_20261128/receipt.json"


def parse(matrix):
    return s.Matrix(matrix).applyfunc(s.sympify)


def calculate():
    parent,op,_,seed = event()
    old = parent.old
    checks = old.common.Checks()
    chart = op.chart(checks,(4,0,0))
    n = chart["dimension"]
    names = chart["names"]
    lift = load(LIFT)["details"]
    data = load(PARENT)["details"]

    def at(x):
        return clean(x.subs(seed))

    rawK = chart["K"]
    rawE0 = chart["symbolic"]["E0"]
    rawE1 = chart["symbolic"]["E1"]
    K,E0,E1 = map(at,(rawK,rawE0,rawE1))
    inv = K.inv()
    R0 = s.zeros(2,n)
    R0[0,names.index("du")] = R0[1,names.index("dr")] = 1
    R1,R2 = s.zeros(2,n),s.zeros(2,n)
    R1[0,names.index("dv")] = 1
    R2[0,names.index("du")] = -1
    R2[0,names.index("dv")] = op.dt(op.bg[5]).subs(seed)
    jump = clean(inv*R0.T)
    q2 = clean(inv*E1*jump/2)
    Kdot = at(op.dtm(rawK))
    E1dot = at(op.dtm(rawE1*jump))
    q3 = clean(inv*(E0*jump+2*E1*q2+E1dot-2*Kdot*q2)/6)
    series = [s.zeros(2),clean(R0*jump),clean(2*(R0*q2+R1*jump)),
              clean(6*(R0*q3+R1*q2+R2*jump/2))]
    cross = s.Matrix([[0,1],[1,0]])
    delta_E0_time = -s.Rational(3,28)*R0.T*cross*R0
    q4_difference = clean(inv*delta_E0_time*jump/12)
    derivative4 = clean(24*R0*q4_difference)
    physical_kick = parse(lift["reduced_acceleration_columns"])[:,:2]
    expected = [parse(row) for row in data["observation_time_retarded_jets_order_0_to_3"]]
    return {
        "same_reduced_basis_as_verified_lift":names==lift["reduced_coordinate_order"],
        "original_action_force_and_normalized_kinetic_jump":jump==physical_kick,
        "all_retarded_derivatives_from_direct_quadratic_Taylor_recurrence":
            all(clean(x-y)==s.zeros(2) for x,y in zip(series,expected)),
        "moving_radial_readout_is_material_to_the_actual_jet":(
            R1==parse(data["moving_radial_readout_gradient_at_event"])
            and clean(series[3]-parse(data["frozen_radial_map_third_derivative"]))!=s.zeros(2)),
        "constant_strength_difference_from_original_acceleration_equation":(
            derivative4==parse(data["candidate_minus_constant_control_derivative4"])
            and derivative4!=s.zeros(2)),
        "current_injection_and_comparator_matching_scope_retained":(
            data["initial_sourced_number_rate"]==[[ "0", "-5/4" ]]
            and data["initial_sourced_flux_rate"]==[[ "0", "0" ]]
            and data["continued_ledger_work_and_diagonal_matching"]=="OPEN"),
    },{
        "finite_time_kernel":"OPEN","control_scope":"INJECTION_EVENT_DERIVATIVES",
        "independent_action_jet_match":True,
    }


if __name__=="__main__":
    record(calculate,SELF,PARENT,(MAIN,LIFT,))
