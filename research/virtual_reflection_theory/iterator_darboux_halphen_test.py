# Test: the quasi-modular correction as the rate of convergence (page "Iterator").
# What is checked: whether the coefficient B of the next-order correction in the
# late-time asymptotics of the Darboux–Halphen flow Ω_i(T) ≈ A/T + B/T² + C/T³
# coincides with the anomalous term 3/(π Im τ) from Zagier: E2*(τ) = E2(τ) − 3/(π Im τ).
# Note: the source query used the Russian spelling of the name — correctly Darboux–Halphen.
# System (Petropoulos–Vanhove, arXiv:1206.0571, eqs. 3.14, 5.8, 5.13, 5.20):
#   dΩ1/dT = Ω2Ω3 − Ω1(Ω2+Ω3)  (and cyclically) — Ricci flow on S³ (Bianchi IX).
# Halphen solution: Ω_H(T) via E2, θ⁴ at q = exp(−2πT), i.e. τ = iT;
# general solution: Ω(T) = Ω_H(s)/(CT+D)² + C/(CT+D), s = (AT+B)/(CT+D).
# Important (established, eq. 5.20 of the paper): the E2 anomaly gives the leading term 1/T itself
# (A = 1 for all solutions). B = Ω_H(A/C)/C² − D/C depends on the initial data,
# so comparing B with 3/(π Im τ) is an ill-posed test; the script shows this
# numerically rather than fitting it.
# The ratio ≈ −0.998 at M=(2,1,1,1) is a coincidence (π/6−1 ≈ −3/(2π)); at
# M=(1,0,1,1) (τ∞=i, E2*(i)=0) the ratio = −0.5236. Dependencies: stdlib + numpy + scipy.
import math
from typing import Any, cast
import numpy as np
from numpy.typing import NDArray
from scipy.integrate import solve_ivp  # pyright: ignore[reportMissingTypeStubs, reportUnknownVariableType]

F = NDArray[np.float64]
M: tuple[float, float, float, float] = (2.0, 1.0, 1.0, 1.0)  # (A,B,C,D) ∈ SL(2,R)
TOL = 1e-6


def halphen(s: float) -> F:
    """Ω_H^{1,2,3}(s), eq. (5.8), q = exp(−2πs), τ = is."""
    p = np.arange(-40, 41, dtype=np.float64)
    q = math.exp(-2 * math.pi * s)
    th2 = float(np.sum(np.exp(-math.pi * s * (p + 0.5) ** 2)))
    th3 = float(np.sum(np.exp(-math.pi * s * p**2)))
    th4 = float(np.sum((-1.0) ** p * np.exp(-math.pi * s * p**2)))
    m = np.arange(1, 400, dtype=np.float64)
    e2 = 1 - 24 * float(np.sum(m * q**m / (1 - q**m)))
    k = math.pi / 6
    return np.array([k * (e2 - th2**4 - th3**4), k * (e2 + th3**4 + th4**4),
                     k * (e2 + th2**4 - th4**4)], dtype=np.float64)


def exact(t: float) -> F:
    """General solution (5.13) — analytic reference."""
    a, b, c, d = M
    w = c * t + d
    return halphen((a * t + b) / w) / w**2 + c / w


def rhs(_t: float, o: F) -> F:
    return np.array([o[1] * o[2] - o[0] * (o[1] + o[2]),
                     o[2] * o[0] - o[1] * (o[2] + o[0]),
                     o[0] * o[1] - o[2] * (o[0] + o[1])], dtype=np.float64)


def main() -> None:
    a, _, c, d = M
    t0, t1, t2 = 0.5, 1e3, 1e5
    tt: F = np.geomspace(t1, t2, 400)
    sol: Any = cast(Any, solve_ivp)(rhs, (t0, t2), exact(t0), method="DOP853",
                                    t_eval=tt, rtol=1e-12, atol=1e-18)
    om: F = np.asarray(sol.y, dtype=np.float64)
    ref: F = np.array([exact(float(x)) for x in tt]).T
    print(f"SL(2,R) = {M}, T0 = {t0}, Ω(T0) = {exact(t0)}")
    print(f"ODE vs analytic (5.13): max rel err = {np.max(np.abs(om / ref - 1)):.2e}")
    # Fit Ω_i(T) = A/T + B/T² + C/T³ (equivalently T·Ω = A + B/T + C/T²)
    u: F = 1.0 / tt
    x: F = np.vstack([np.ones_like(u), u, u**2]).T
    tau_inf = a / c  # Im τ as T→∞ (τ = i s(T))
    anom = 3.0 / (math.pi * tau_inf)
    b_pred: F = halphen(tau_inf) / c**2 - d / c
    print(f"τ∞ = {tau_inf:.6g}i,  3/(π Im τ∞) = {anom:.12f}")
    bs: list[float] = []
    for i in range(3):
        coef = cast(F, np.linalg.lstsq(x, tt * om[i], rcond=None)[0])
        A_, B_, C_ = (float(v) for v in coef)
        bs.append(B_)
        print(f"Ω{i+1}: A = {A_:.12f}  B = {B_:.10f}  C = {C_:.6f}  "
              f"B_analytic = {float(b_pred[i]):.10f}")
    bm = sum(bs) / 3
    ratio, diff = bm / anom, abs(bm - anom)
    print(f"⟨B⟩ = {bm:.10f};  ⟨B⟩/(3/(π Im τ∞)) = {ratio:.10f};  |difference| = {diff:.3e}")
    print(f"Control: A = 1 (the anomalous term of E2 gives 1/T), B_fit ≈ B_analytic: "
          f"max|ΔB| = {np.max(np.abs(np.array(bs) - b_pred)):.2e}")
    # Honest decomposition: ⟨B⟩ = (π/6C²)·[E2*(τ∞) + 3/(π Im τ∞)] − D/C
    e2 = float(np.mean(halphen(tau_inf))) * 6 / math.pi
    part = math.pi / (6 * c**2) * anom
    print(f"E2(τ∞) = {e2:.12f}, E2*(τ∞) = {e2 - anom:.12f}; share of the anomaly in ⟨B⟩ = "
          f"(π/6C²)·3/(π Im τ∞) = {part:.10f}; remainder (E2* and −D/C) = {bm - part:.10f}")
    verdict = "MATCH" if abs(ratio - 1) < TOL else "MISMATCH"
    print(f"VERDICT (tol |ratio−1| < {TOL:g}): {verdict}")
    print("Explanation: the anomaly 3/(π Im τ) already sits in the leading 1/T (A=1); B depends"
          " on the choice of (A,B,C,D) — the test in this formulation is ill-posed.")


if __name__ == "__main__":
    main()
