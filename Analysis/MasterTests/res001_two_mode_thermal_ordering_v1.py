"""Bounded Gaussian thermal-ordering control, separate from the ITSM action."""

import argparse
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad_vec, solve_ivp
from scipy.linalg import expm, solve_continuous_lyapunov
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
SPEC = "Theory/Gates/RES-001/RES001_TWO_MODE_THERMAL_ORDERING_V1_SPEC_2026-11-27.md"
INPUTS = (
    Path(__file__).resolve().relative_to(ROOT).as_posix(), SPEC, "GEMINI.md",
    "Theory/Core/ITSM_CORE_IDENTITY_BRIEFING.md",
    "Theory/Core/ITSM_FOUNDING_SYNTROPY_MOTIVATION_2026-11-05.md",
    "Theory/Gates/RES-001/RES001_A16_VOLTERRA_EVOLUTION_V2_REPORT_2026-11-19.md",
    "papers/Syntropic-Thermodynamics/ITSM_Covariant_Entropy_Accounting_v0.7.1-conditional-draft.tex",
)
TIMES = (0, 1, 2, 5, 10)
TOL = 1e-9


@dataclass(frozen=True)
class Model:
    stiffness: float
    damping: float
    gyroscopic_strength: float
    hot: float
    cold: float

    @property
    def temperatures(self):
        return np.array([self.hot, self.cold])

    def initial_covariance(self):
        T = self.temperatures
        return np.diag(np.r_[T/self.stiffness, T])

    def system(self):
        identity = np.eye(2)
        J = np.array([[0., 1.], [-1., 0.]])
        zero = np.zeros((2,2))
        drift = np.block([[zero,identity],
                          [-self.stiffness*identity,
                           -self.damping*identity+self.gyroscopic_strength*J]])
        noise = np.zeros((4,4))
        noise[2:,2:] = 2*self.damping*np.diag(self.temperatures)
        return drift,noise

    def heat_rates(self, covariance):
        return self.damping*(self.temperatures-np.diag(covariance)[2:])


def stationary_formula(model):
    k,d,g = model.stiffness,model.damping,model.gyroscopic_strength
    delta = model.hot-model.cold
    mixing = g*g*delta/(2*(d*d+g*g))
    off = -g*d*delta/(2*(d*d+g*g))
    P = np.array([[model.hot-mixing,off],[off,model.cold+mixing]])
    zero = np.zeros((2,2))
    return np.block([[P/k,zero],[zero,P]])


def exact_checks():
    k,d = sp.symbols("k gamma",positive=True)
    g = sp.Symbol("g",real=True)
    th,tc = sp.symbols("T_h T_c",positive=True)
    I,Z = sp.eye(2),sp.zeros(2)
    J = sp.Matrix([[0,1],[-1,0]])
    T = sp.diag(th,tc)
    A = Z.row_join(I).col_join((-k*I).row_join(-d*I+g*J))
    Q = Z.row_join(Z).col_join(Z.row_join(2*d*T))
    mixing = g*g*(th-tc)/(2*(d*d+g*g))
    off = -g*d*(th-tc)/(2*(d*d+g*g))
    P = sp.Matrix([[th-mixing,off],[off,tc+mixing]])
    cov = sp.diag(P/k,P)
    U = -g*J/2
    # Canonical equations derived from the independent vector-potential
    # Hamiltonian in the contract, in order (q, canonical momentum).
    Ac = (-U).row_join(I).col_join((-k*I-(U.T-d*I)*U).row_join(U.T-d*I))
    transform = I.row_join(Z).col_join(U.row_join(I))
    metric = sp.diag(k,k,1,1)
    p = sp.Matrix(sp.symbols("p_1 p_2",real=True))
    hot = sp.simplify(d*(th-P[0,0]))
    cold = sp.simplify(d*(tc-P[1,1]))
    sigma = sp.factor(-hot/th-cold/tc)
    return {
        "exact_stationary_covariance":sp.simplify(A*cov+cov*A.T+Q)==sp.zeros(4),
        "exact_ordinary_canonical_drift_equivalence":sp.simplify(Ac*transform-transform*A)==sp.zeros(4),
        "exact_canonical_noise_equivalence":transform*Q*transform.T==Q,
        "deterministic_energy_identity":A.T*metric+metric*A==sp.diag(0,0,-2*d,-2*d),
        "gyroscopic_channel_has_zero_power":sp.expand((p.T*J*p)[0])==0,
        "trace_contraction_matches_two_baths":sp.trace(A)==-2*d,
        "exact_steady_energy_current_balance":sp.simplify(hot+cold)==0,
        "exact_steady_positive_entropy_formula":sp.simplify(
            sigma-d*g*g*(th-tc)**2/(2*(d*d+g*g)*th*tc))==0,
        "equal_temperature_stationary_Gibbs":sp.simplify(cov.subs(th,tc)-sp.diag(tc/k,tc/k,tc,tc))==sp.zeros(4),
    }


def exponential_history(model):
    drift,_ = model.system()
    stationary = stationary_formula(model)
    offset = model.initial_covariance()-stationary

    def covariance(t):
        propagator = expm(t*drift)
        return stationary+propagator@offset@propagator.T

    def heats(t):
        answer,_ = quad_vec(lambda s:model.heat_rates(covariance(s)),0,t,
                           epsabs=1e-12,epsrel=1e-12)
        return answer

    return covariance,heats


def ordinary_history(model):
    k,d,g = model.stiffness,model.damping,model.gyroscopic_strength
    I,Z = np.eye(2),np.zeros((2,2))
    U = -g*np.array([[0.,1.],[-1.,0.]])/2
    momentum = U.T-d*I
    drift = np.block([[-U,I],[-k*I-momentum@U,momentum]])
    forward = np.block([[I,Z],[U,I]])
    back = np.block([[I,Z],[-U,I]])
    diffusion = np.zeros((4,4))
    diffusion[2:,2:] = 2*d*np.diag(model.temperatures)

    def rhs(_,state):
        cov = state[:16].reshape(4,4)
        mechanical = back@cov@back.T
        derivative = drift@cov+cov@drift.T+diffusion
        return np.r_[derivative.ravel(), d*(model.temperatures-np.diag(mechanical)[2:])]

    initial = forward@model.initial_covariance()@forward.T
    result = solve_ivp(rhs,(0,TIMES[-1]),np.r_[initial.ravel(),0.,0.],
                       t_eval=TIMES,method="DOP853",rtol=2e-13,atol=2e-15)
    assert result.success and tuple(result.t)==TIMES
    return [(back@row[:16].reshape(4,4)@back.T,row[16:]) for row in result.y.T]


def rounded(x):
    return np.round(np.asarray(x),12).tolist()


def calculate():
    checks = exact_checks()
    primary = Model(4,1,1,2,1)
    off = Model(4,1,0,2,1)
    equilibrium = Model(4,1,1,1,1)
    report = {}
    for name,model in (("driven",primary),("channel_off",off),("equal_temperature",equilibrium)):
        A,D = model.system()
        stationary = stationary_formula(model)
        independent = solve_continuous_lyapunov(A,-D)
        checks[name+"_Hurwitz_and_positive_stationarity"] = (
            np.max(np.linalg.eigvals(A).real)<0 and np.min(np.linalg.eigvalsh(stationary))>0)
        checks[name+"_independent_steady_Lyapunov"] = np.max(np.abs(independent-stationary))<TOL
        transient,heat_integrals = exponential_history(model)
        ordinary = ordinary_history(model)
        metric = np.diag([model.stiffness]*2+[1,1])
        init = model.initial_covariance()
        T = model.temperatures
        states = []
        max_errors = np.zeros(5)
        wrong_entropy = None
        for i,t in enumerate(TIMES):
            C = transient(t)
            heat = heat_integrals(t)
            other,heat_other = ordinary[i]
            Cdot = A@C+C@A.T+D
            inverse = np.linalg.inv(C)
            e_delta = np.trace(metric@(C-init))/2
            e_dot = np.trace(metric@Cdot)/2
            heat_rates = model.heat_rates(C)
            ds = (np.linalg.slogdet(C)[1]-np.linalg.slogdet(init)[1])/2
            ds_dot = np.trace(inverse@Cdot)/2
            total_entropy = ds-np.sum(heat/T)
            sigma = ds_dot-np.sum(heat_rates/T)
            sigma_square = np.sum(model.damping/T*(np.diag(C)[2:]-2*T+T*T*np.diag(inverse)[2:]))
            errors = (np.max(np.abs(C-other)),np.max(np.abs(heat-heat_other)),
                      abs(e_delta-np.sum(heat)),abs(e_dot-np.sum(heat_rates)),abs(sigma-sigma_square))
            max_errors = np.maximum(max_errors,errors)
            states.append({
                "time":t,"target_phase_variance":rounded(C[0,0]),
                "phase_coherence":rounded(np.exp(-2*C[0,0])),
                "mean_system_energy":rounded(np.trace(metric@C)/2),
                "mechanical_work_in_registered_interval":0,
                "heat_rates_into_system":rounded(heat_rates),
                "cumulative_heat_into_system":rounded(heat),
                "system_entropy_change":rounded(ds),
                "bath_entropy_change":rounded(-np.sum(heat/T)),
                "total_entropy_change":rounded(total_entropy),
                "total_entropy_production_rate":rounded(sigma),
            })
            if t==TIMES[-1]:
                wrong_entropy = ds_dot+np.sum(heat_rates/T)
        checks[name+"_ordinary_and_ledger_crosschecks"] = np.max(max_errors)<TOL
        checks[name+"_sampled_entropy_nonnegative"] = all(
            row["total_entropy_production_rate"]>=-TOL and row["total_entropy_change"]>=-TOL
            for row in states)
        rates = model.heat_rates(stationary)
        report[name] = {
            "stationary_covariance":rounded(stationary),
            "stationary_phase_coherence":rounded(np.exp(-2*stationary[0,0])),
            "stationary_heat_rates_into_system":rounded(rates),
            "stationary_entropy_production_rate":rounded(-np.sum(rates/T)),
            "max_errors_covariance_heat_energy_energy_rate_entropy_rate":rounded(max_errors),
            "transients":states,
        }
        if name=="driven":
            checks["reversed_bath_entropy_sign_rejected"] = wrong_entropy<-.1

    bad_drift,equilibrium_noise = equilibrium.system()
    bad_noise = equilibrium_noise*.5
    checks["unmatched_bath_noise_rejected_by_equilibrium_Gibbs"] = np.max(np.abs(
        bad_drift@equilibrium.initial_covariance()+equilibrium.initial_covariance()@bad_drift.T+
        bad_noise))>0.1
    checks["steady_control_heats_and_entropy_exact"] = (
        report["driven"]["stationary_heat_rates_into_system"]==[.25,-.25] and
        report["driven"]["stationary_entropy_production_rate"]==.125 and
        all(report[name]["stationary_entropy_production_rate"]==0
            for name in ("channel_off","equal_temperature")))
    checks["driven_target_coherence_increases_over_channel_off"] = (
        report["driven"]["stationary_phase_coherence"]>report["channel_off"]["stationary_phase_coherence"])
    return checks,report


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    action = ap.add_mutually_exclusive_group(required=True)
    action.add_argument("--out",type=Path)
    action.add_argument("--replay",type=Path)
    args = ap.parse_args()
    sources = {name:digest(ROOT/name) for name in INPUTS}
    snapshot = {}
    for name,h in sources.items():
        file = ROOT/name
        side = Path(str(file)+".sha256")
        if side.exists():
            assert side.read_text().split()[0]==h,name
        for p in (file,side) if side.exists() else (file,):
            snapshot[p] = (digest(p),p.stat().st_mtime_ns)
    checks,details = calculate()
    checks["immutable_sources_and_sidecars"] = all(
        (digest(p),p.stat().st_mtime_ns)==state for p,state in snapshot.items())
    status = {
        "kind":"RES001_TWO_MODE_THERMAL_ORDERING_V1",
        "scope":"CLASSICAL_TWO_MODE_FIXED_BATHS_REFERENCE_ONLY",
        "source_pins":sources,"checks":[{"name":k,"passed":bool(v)} for k,v in checks.items()],
        "details":details,
        "ordinary_control_reproduces_candidate":all(
            checks[name+"_ordinary_and_ledger_crosschecks"]
            for name in ("driven","channel_off","equal_temperature")),
        "continuous_entropy_production":"NONNEGATIVE_BY_GAUSSIAN_DISSIPATIVE_SQUARE",
        "microscopic_exchange":"OPEN","review_status":"DEFERRED","Rule9_cleared":False,
        "physics_pass":False,"gate_effect":"NONE",
    }
    body = (json.dumps(status,sort_keys=True,indent=2,allow_nan=False)+"\n").encode()
    if args.out:
        args.out.mkdir(parents=True,exist_ok=False)
        p = args.out/"receipt.json"
        p.write_bytes(body)
        Path(str(p)+".sha256").write_bytes(digest(p).encode()+b"\n")
    else:
        assert body==(args.replay/"receipt.json").read_bytes(),"Replay differs"
    failed = [k for k,v in checks.items() if not v]
    print(json.dumps({"total":len(checks),"failed":failed,"replay":bool(args.replay),
                      "ordinary_control_reproduces_candidate":status["ordinary_control_reproduces_candidate"]}))
    assert not failed,failed


if __name__=="__main__":
    main()
