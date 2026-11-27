"""Off-auxiliary correction from the projected other-sector chart to total I."""


def physical_compensated_w(w_other,b,Z,local_auxiliary_defect):
    return w_other+b*Z*local_auxiliary_defect


def original_clock_current(base_current,N,b,Z,auxiliary_mean_residual):
    # local auxiliary defect = -auxiliary_mean_residual / sqrt(det h).
    return base_current-b*N*Z*auxiliary_mean_residual
