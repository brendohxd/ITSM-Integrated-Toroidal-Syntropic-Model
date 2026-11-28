"""Independent Fourier relocation and graph comparison controls."""
from pathlib import Path

import numpy as np
import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_local_energy_and_background_v1_20261129/receipt.json"


def graph_check():
    count = 29
    z = 2*np.pi*np.arange(count)/count
    k = np.fft.fftfreq(count, 1/count)
    fft = np.fft.fft(np.eye(count), axis=0, norm="ortho")
    D = (fft.conj().T @ (1j*k[:, None]*fft)).real
    v = 1 + 0.12*np.sin(z)
    V = 1 + 0.15*np.cos(z)
    N = 1 + 0.08*np.cos(2*z)
    a = 1.2 + 0.06*np.sin(3*z)
    rates = [0.02*np.sin(3*z), 0.03*np.cos(z), 0.01*np.sin(2*z), 0.04*np.sin(z)]
    profiles = (v, V, N, a)
    tests = np.column_stack((np.ones(count), np.sin(z), np.cos(7*z), np.cos(8*z)+2*np.sin(z)))

    def values(t):
        mu, Delta, lapse, A = [f+t*rate for f,rate in zip(profiles,rates)]
        r = np.sqrt(lapse/mu)
        s = np.sqrt(A)
        P = -D @ (Delta[:, None]*D)
        B = r[:, None]*P*s
        return mu, lapse, A, r, s, P, B

    def graph_energies(t):
        mu, lapse, A, _, _, _, B = values(t)
        energies = []
        for Q, factor in ((B @ B.T, np.sqrt(lapse*mu)),
                          (B.T @ B, np.sqrt(A))):
            vals, basis = np.linalg.eigh(np.eye(count)+Q)
            projection = basis.T @ (factor[:, None]*tests)
            energies.append(np.sqrt(vals) @ (projection**2))
        return np.array(energies)

    _, _, _, r, s, P, _ = values(0)
    p = tests
    low = np.sum((p/s[:, None])**2, axis=0)
    high = low + np.sum((r[:, None]*(P @ p))**2, axis=0)
    delta = 1e-4
    def both_forms(t):
        _, _, _, rt, st, Pt, _ = values(t)
        low = np.sum((p/st[:, None])**2, axis=0)
        return low, low + np.sum((rt[:, None]*(Pt @ p))**2, axis=0)
    changed = both_forms(delta)
    return {
        "direct_physical_graph_energy_positive_and_clock_rate_nonzero": (
            np.all(graph_energies(0) > 0)
            and np.max(np.abs(graph_energies(delta)-graph_energies(-delta))) > 1e-8
        ),
        "moving_graph_comparison_in_fixed_potential_domain": all(
            np.max(np.abs(np.log(out / before))) < 2*delta
            for out,before in zip(changed,(low,high))
        ),
    }


def calculate():
    n = sp.Symbol("n", integer=True, positive=True)
    z = sp.Symbol("z", real=True)
    da = sp.I*sp.exp(sp.I*n*z)/n
    slow = sp.exp(sp.I*z)
    high_Z = sp.exp(-sp.I*(n+1)*z)/(n+1)
    D = lambda f: sp.diff(f,z)
    form = sp.simplify(D(high_Z)*D(-D(D(da*slow))))
    partial = -2*D(da)*D(slow)-da*D(D(slow))
    false_form = sp.simplify(D(high_Z)*D(partial))
    mass_rate_term = -n*sp.exp(sp.I*n*z)*D(high_Z)*D(slow)
    return {
        **graph_check(),
        "independent_nonzero_mode_local_generator_term_is_order_two": (
            sp.simplify(form - sp.I*(n+1)**3/n) == 0
            and sp.limit(form/n**2, n, sp.oo) == sp.I
        ),
        "dropping_zero_order_generator_term_changes_leading_order": (
            sp.limit(false_form/n**2, n, sp.oo) == 0
        ),
        "coefficient_only_gradient_pair_is_at_most_linear": (
            sp.simplify(mass_rate_term+n) == 0
        ),
    }, {"scope": "EXACT_FOURIER_ORDER_AND_MANUFACTURED_POSITIVE_GRAPH"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
