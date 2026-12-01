"""Independent exact Fourier controls for the modified second change."""
from fractions import Fraction
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FREQUENCY_SPLIT_SECOND_CHANGE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_frequency_split_second_change_v1_20261130/receipt.json"


def product(coefficient, field, retain):
    output = {}
    for m,value in coefficient.items():
        for k,amplitude in field.items():
            if retain(m,k):
                output[m+k] = output.get(m+k,0)+value*amplitude
    return {mode:value for mode,value in output.items() if value != 0}


def integrate_twice(field):
    return {mode:-value/Fraction(mode**2) for mode,value in field.items() if mode != 0}


def retained(m,k):
    if k == 0:
        return False
    lower_band = abs(k).bit_length()-1
    return 8*abs(m) <= 2**((2*lower_band)//3)


def calculate():
    dangerous = []
    paired = []
    discarded_spatial = []
    for n in (64,128,256,1024):
        coefficient = {n:n,-n:-n}
        field = {1-n:1,n-1:-1}
        full_rate = integrate_twice(product(coefficient,field,lambda m,k: True))
        corrected_rate = integrate_twice(product(coefficient,field,retained))
        dangerous.append(abs(full_rate[1]) == n and corrected_rate == {})
        spatial_coefficient = {n:Fraction(1,n*n),-n:Fraction(1,n*n)}
        spatial_product = product(spatial_coefficient,field,lambda m,k: True)
        discarded_spatial.append(sum((1+k*k)*a*a for k,a in spatial_product.items()) < 1)

    for j in range(6,22):
        k = 2**j
        coefficient_cutoff = 2**((2*j)//3)//8
        field = {k:1,-k:1,0:2}
        coefficient = {
            coefficient_cutoff:2,-coefficient_cutoff:2,
            coefficient_cutoff+1:3,-coefficient_cutoff-1:3,
        }
        filtered = product(coefficient,field,retained)
        expected = {k+coefficient_cutoff:2,k-coefficient_cutoff:2,
                    -k+coefficient_cutoff:2,-k-coefficient_cutoff:2}
        correction = integrate_twice(filtered)
        reconstructed = {n:-n*n*a for n,a in correction.items()}
        paired.append(filtered == expected == reconstructed and 0 not in correction)

    return {
        "old_full_product_amplifies_low_mode_filtered_rate_excludes_it": all(dangerous),
        "omitted_spatial_product_keeps_the_high_pair_with_bounded_H1_norm": all(discarded_spatial),
        "exact_double_primitive_inverts_retained_bands_without_zero_modes": all(paired),
        "ordinary_mean_is_carried_in_the_product_remainder": (
            product({0:3,2:1},{0:2},retained) == {}
            and product({0:3,2:1},{0:2},lambda m,k: True) == {0:6,2:2}
        ),
    }, {"fixture":"EXACT_SIGNED_PERIODIC_FREQUENCY_PAIRS_AND_MEANS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
