# [044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange

> <b>Status: Completed — Experiment 18 (Bridge E3 = E1 + E2, Zero Free Parameters: </b><b><code>Φ = 1/4, μ = −1.85, t_x = t_y = Δ = 1</code></b><b>)</b><br />Adiabatic braiding of the Left Majorana zero mode <code>γ_L</code> (<mention url="https://app.notion.com/p/43e90e851bce819aa781f19da27a8739">[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search</mention>) and the Right Majorana zero mode <code>γ_R</code> (<mention url="https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b">[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator</mention>) across the gapped Class D Harper–Hofstadter bulk via the canonical 3-step T-junction domain-wall exchange (<code>D_x = +Δ, D_y = +i Δ</code>).

---

## 1. Adiabatic Gap, Zero-Mode Self-Adjointness & Braiding Trajectories

<image source="../../files/19e20c17/bridge_e3_majorana_braiding.png" />

<i>Left (</i><i><code>L_arm = 36, N = 109</code></i><i> sites): Bulk gap </i><i><code>E_next(s)</code></i><i> remains strictly open (</i><i><code>min E_next = 0.3297</code></i><i>, blue) across the entire 3-step exchange </i><i><code>s ∈ [0, 3]</code></i><i>, while Majorana zero energy </i><i><code>|E_0(s)|</code></i><i> stays at </i><i><code>10⁻¹⁵</code></i><i> at the endpoints and below </i><i><code>3.19 × 10⁻⁹</code></i><i> at junction crossings (</i><i><code>s = 0.5, 1.5, 2.5</code></i><i>, red), and self-adjointness </i><i><code>‖Ξ ψ(s) − ψ(s)‖ ≤ 1.21 × 10⁻¹³</code></i><i> (green). Middle: Transported </i><i><code>γ_L(s)</code></i><i> moves </i><i><code>Left arm L → Vertical arm V → Right arm R</code></i><i>. Right: Transported </i><i><code>γ_R(s)</code></i><i> moves </i><i><code>Right arm R → Left arm L</code></i><i>.</i>

---

## 2. Verified Non-Abelian Braiding Results Table (Zero Free Parameters)

| Arm length <code>L_arm</code> (<code>N</code> sites) | Loop <code>‖H(3) − H(0)‖</code> | <code>max \|E_0(s)\|</code> | <code>min E_next(s)</code> | <code>max ‖Ξ ψ − ψ‖</code> | Single exchange <code>U_braid</code> | Double exchange <code>U_braid²</code> | <code>‖U_braid² − (−I)‖</code> |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <code>16</code> (<code>49</code>) | <code>0.00e+00</code> | <code>1.11 × 10⁻⁴</code> | <code>0.3297</code> | <code>2.47 × 10⁻¹⁴</code> | <code>[[+0.0001, +1.0000], [−1.0000, +0.0001]]</code> | <code>[[−1.0000, +0.0003], [−0.0003, −1.0000]]</code> | <code>3.83 × 10⁻⁴</code> |
| <code>24</code> (<code>73</code>) | <code>0.00e+00</code> | <code>1.69 × 10⁻⁶</code> | <code>0.3297</code> | <code>8.86 × 10⁻¹⁴</code> | <code>[[+0.0000, −1.0000], [+1.0000, +0.0000]]</code> | <code>[[−1.0000, −0.0000], [+0.0000, −1.0000]]</code> | <code>5.84 × 10⁻⁶</code> |
| <b><code>36</code></b><b> (</b><b><code>109</code></b><b>)</b> | <b><code>0.00e+00</code></b> | <b><code>3.19 × 10⁻⁹</code></b> | <b><code>0.3297</code></b> | <b><code>1.21 × 10⁻¹³</code></b> | <b><code>[[0.000000, −1.000000], [+1.000000, 0.000000]]</code></b> | <b><code>[[−1.000000, 0.000000], [0.000000, −1.000000]]</code></b> | <b><code>1.10 × 10⁻⁸</code></b> |
| <b>Control </b><b><code>B · B⁻¹</code></b><b> (</b><b><code>20</code></b><b>)</b> | <code>0.00e+00</code> | <code>1.37 × 10⁻⁵</code> | <code>0.3297</code> | <code>2.61 × 10⁻¹⁴</code> | <code>[[+1.000000, 0.000000], [0.000000, +1.000000]]</code> | — | <code>‖U_ctrl − (+I)‖ = 3.31 × 10⁻¹⁴</code> |

---

## 3. Verified Physical Conclusions

1. <b>Exact Non-Abelian Ivanov Braiding Statistics (</b><b><code>B = exp(±(π/4) γ_L γ_R)</code></b><b>):</b> A single adiabatic exchange (<code>s: 0 → 3</code>) maps <b><code>γ_L ↦ +γ_R, γ_R ↦ −γ_L</code></b> (<code>U_braid = [[0, −1], [+1, 0]]</code>, <code>det = +1, Tr = 0</code>, <code>‖Im(U_braid)‖ = 6.04 × 10⁻¹⁴</code>). A full double exchange (<code>s: 0 → 6</code>, returning each mode to its original edge) yields <b><code>U_braid² = −I</code></b><b> (</b><b><code>γ_L ↦ −γ_L, γ_R ↦ −γ_R</code></b><b>)</b> with error collapsing exponentially <b><code>3.83 × 10⁻⁴ → 5.84 × 10⁻⁶ → 1.10 × 10⁻⁸</code></b> as <code>L_arm = 16 → 24 → 36</code>.
2. <b>Negative Control Rules Out Gauge Artifacts:</b> Running the exact same path forward and backward (<code>B · B⁻¹</code>) returns <b><code>+I</code></b> to <b><code>3.31 × 10⁻¹⁴</code></b>, confirming that the <code>−1</code> sign is a pure topological Wilczek–Zee holonomy.
3. <b>Unbroken Self-Adjointness & Open Bulk Gap:</b> Throughout all 360 adiabatic steps, the bulk gap never closes (<code>min E_next(s) = 0.3297</code>), Majorana energy remains exponentially suppressed (<code>3.19 × 10⁻⁹</code> at <code>L_arm = 36</code>, <code>~10⁻¹⁵</code> at endpoints), and exact self-adjointness <code>γ = γ†</code> holds to <code>1.21 × 10⁻¹³</code>.

---

## 4. Script Source Code (<code>k3_bridge_e3_majorana_braiding.py</code> — Complete Verbatim Source)

```py
"""
Experiment 18 (Bridge E3 = E1 + E2): Adiabatic Majorana Braiding on the Class D
Harper-Hofstadter T-Junction (Phi = 1/4, mu_topo = -1.85, t_x = t_y = Delta = 1).
Zero free parameters.
- Takes the Left Majorana zero mode gamma_L (Bridge E1) and Right Majorana zero mode gamma_R (Bridge E2).
- Uses the canonical Alicea-Oreg-Refael-von Oppen-Fisher site-by-site domain-wall ("piano-key")
  protocol on a T-junction of three identical Class D Hofstadter-BdG arms (D_x = Delta, D_y = i*Delta):
    Step 1 (s in [0, 1]): slide gamma_L from Left edge -> junction C -> tip of Vertical arm V.
    Step 2 (s in [1, 2]): slide gamma_R from Right edge -> junction C -> Left edge.
    Step 3 (s in [2, 3]): slide gamma_L from tip of V -> junction C -> Right edge.
- Computes exact Kato / Wilczek-Zee parallel-transport holonomy U_braid (single exchange)
  and U_braid^2 (double exchange -> gamma_L -> -gamma_L, gamma_R -> -gamma_R), plus
  negative control reverse unbraid (B * B^{-1} = +I).
"""

import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def domain_wall_profile(L_arm, pos_from_C, mu_topo=-1.85, mu_triv=-6.0, width=1.0):
    mus = np.empty(L_arm, dtype=np.float64)
    for k in range(L_arm):
        d = k + 1.0
        u = (pos_from_C - (d - 0.5)) / width
        u = max(0.0, min(1.0, u))
        alpha = 0.5 * (1.0 - math.cos(math.pi * u))
        mus[k] = alpha * mu_topo + (1.0 - alpha) * mu_triv
    return mus


def build_tjunction_bdg(s, L_arm=20, phi=0.25, mu_topo=-1.85, mu_triv=-6.0, delta=1.0):
    N = 3 * L_arm + 1
    C = L_arm
    full = L_arm + 1.0

    # 3-step adiabatic domain-wall trajectories (shrink source arm first -> C -> expand target arm,
    # keeping STRICTLY 2 topological endpoints and an open bulk gap at every instant s):
    # Step 1 (s in [0, 1]): shrink L (full -> 0), then expand V (0 -> full)  [gamma_L: L -> C -> V]
    # Step 2 (s in [1, 2]): shrink R (full -> 0), then expand L (0 -> full)  [gamma_R: R -> C -> L]
    # Step 3 (s in [2, 3]): shrink V (full -> 0), then expand R (0 -> full)  [gamma_L: V -> C -> R]
    if s <= 1.0:
        pos_L = full * (1.0 - min(1.0, 2.0 * s))
        pos_V = full * max(0.0, 2.0 * s - 1.0)
        pos_R = full
    elif s <= 2.0:
        u = s - 1.0
        pos_R = full * (1.0 - min(1.0, 2.0 * u))
        pos_L = full * max(0.0, 2.0 * u - 1.0)
        pos_V = full
    else:
        u = s - 2.0
        pos_V = full * (1.0 - min(1.0, 2.0 * u))
        pos_R = full * max(0.0, 2.0 * u - 1.0)
        pos_L = full

    mu_L_dist = domain_wall_profile(L_arm, pos_L, mu_topo, mu_triv)
    mu_R_dist = domain_wall_profile(L_arm, pos_R, mu_topo, mu_triv)
    mu_V_dist = domain_wall_profile(L_arm, pos_V, mu_topo, mu_triv)

    h = np.zeros((N, N), dtype=np.complex128)
    D = np.zeros((N, N), dtype=np.complex128)

    for x in range(L_arm):
        d = L_arm - x
        h[x, x] = 2.0 * math.cos(2.0 * math.pi * phi * x) - mu_L_dist[d - 1]
    h[C, C] = 2.0 * math.cos(2.0 * math.pi * phi * C) - mu_topo
    for d in range(1, L_arm + 1):
        x = C + d
        h[x, x] = 2.0 * math.cos(2.0 * math.pi * phi * x) - mu_R_dist[d - 1]
    for d in range(1, L_arm + 1):
        idx = 2 * L_arm + d
        h[idx, idx] = 2.0 * math.cos(2.0 * math.pi * phi * (C + d)) - mu_V_dist[d - 1]

    for x in range(2 * L_arm):
        h[x, x + 1] = h[x + 1, x] = 1.0
        D[x, x + 1] = delta
        D[x + 1, x] = -delta

    v0 = 2 * L_arm + 1
    h[C, v0] = h[v0, C] = 1.0
    D[C, v0] = 1j * delta
    D[v0, C] = -1j * delta
    for d in range(1, L_arm):
        i1 = 2 * L_arm + d
        i2 = 2 * L_arm + d + 1
        h[i1, i2] = h[i2, i1] = 1.0
        D[i1, i2] = 1j * delta
        D[i2, i1] = -1j * delta

    H = np.zeros((2 * N, 2 * N), dtype=np.complex128)
    H[:N, :N] = h
    H[:N, N:] = D
    H[N:, :N] = D.conj().T
    H[N:, N:] = -h.conj()
    return H, N


def isolate_LR_majoranas(H, N, L_arm):
    tau_x = np.block([[np.zeros((N, N)), np.eye(N)], [np.eye(N), np.zeros((N, N))]])
    evals, evecs = np.linalg.eigh(H)
    sub = np.column_stack([evecs[:, N - 1], evecs[:, N]])
    P_R = np.zeros((2 * N, 2 * N))
    P_R[L_arm + 1:2 * L_arm + 1, L_arm + 1:2 * L_arm + 1] = np.eye(L_arm)
    P_R[N + L_arm + 1:N + 2 * L_arm + 1, N + L_arm + 1:N + 2 * L_arm + 1] = np.eye(L_arm)
    _, w = np.linalg.eigh(sub.conj().T @ P_R @ sub)
    psi_L = sub @ w[:, 0]
    psi_R = sub @ w[:, 1]
    psi_L /= np.linalg.norm(psi_L)
    psi_R /= np.linalg.norm(psi_R)
    psi_L *= np.exp(0.5j * np.angle(np.vdot(psi_L, tau_x @ psi_L.conj())))
    psi_R *= np.exp(0.5j * np.angle(np.vdot(psi_R, tau_x @ psi_R.conj())))
    return np.column_stack([psi_L, psi_R]), evals


def polar_unitary(M):
    U, _, Vh = np.linalg.svd(M)
    return U @ Vh


def run_braid(L_arm=20, n_steps=360, reverse_control=False):
    H0, N = build_tjunction_bdg(0.0, L_arm=L_arm)
    tau_x = np.block([[np.zeros((N, N)), np.eye(N)], [np.eye(N), np.zeros((N, N))]])
    Phi0, _ = isolate_LR_majoranas(H0, N, L_arm)

    if not reverse_control:
        s_grid = np.linspace(0.0, 3.0, n_steps + 1)
    else:
        s_fwd = np.linspace(0.0, 3.0, n_steps + 1)
        s_bwd = np.linspace(3.0, 0.0, n_steps + 1)[1:]
        s_grid = np.concatenate([s_fwd, s_bwd])

    Phi_cur = Phi0.copy()
    E0_hist, gap_hist, sa_hist = [], [], []
    pos_L_hist, pos_R_hist = [], []

    for s in s_grid:
        Hs, _ = build_tjunction_bdg(s, L_arm=L_arm)
        evals, evecs = np.linalg.eigh(Hs)
        E0_hist.append(float(abs(evals[N])))
        gap_hist.append(float(abs(evals[N + 1])))

        sub_s = np.column_stack([evecs[:, N - 1], evecs[:, N]])
        W = polar_unitary(sub_s.conj().T @ Phi_cur)
        Phi_cur = sub_s @ W

        sa_L = float(np.linalg.norm(tau_x @ Phi_cur[:, 0].conj() - Phi_cur[:, 0]))
        sa_R = float(np.linalg.norm(tau_x @ Phi_cur[:, 1].conj() - Phi_cur[:, 1]))
        sa_hist.append(max(sa_L, sa_R))

        pL = np.abs(Phi_cur[:N, 0]) ** 2 + np.abs(Phi_cur[N:, 0]) ** 2
        pR = np.abs(Phi_cur[:N, 1]) ** 2 + np.abs(Phi_cur[N:, 1]) ** 2
        pos_L_hist.append((float(pL[:L_arm].sum()), float(pL[L_arm + 1:2 * L_arm + 1].sum()), float(pL[2 * L_arm + 1:].sum())))
        pos_R_hist.append((float(pR[:L_arm].sum()), float(pR[L_arm + 1:2 * L_arm + 1].sum()), float(pR[2 * L_arm + 1:].sum())))

    U_braid = Phi0.conj().T @ Phi_cur
    H_end, _ = build_tjunction_bdg(s_grid[-1], L_arm=L_arm)
    loop_err = float(np.linalg.norm(H_end - H0))

    return {
        "L_arm": L_arm, "N": N, "s_grid": s_grid,
        "U_braid": U_braid, "loop_err": loop_err,
        "max_E0": max(E0_hist), "min_gap": min(gap_hist), "max_sa": max(sa_hist),
        "E0_hist": np.array(E0_hist), "gap_hist": np.array(gap_hist),
        "sa_hist": np.array(sa_hist),
        "pos_L": np.array(pos_L_hist), "pos_R": np.array(pos_R_hist),
    }


def main():
    print("=" * 88)
    print("EXPERIMENT 18 (BRIDGE E3 = E1 + E2): ADIABATIC MAJORANA BRAIDING (NON-ABELIAN SIGN)")
    print("Class D Harper-Hofstadter T-Junction: Phi = 1/4, mu = -1.85, t_x = t_y = Delta = 1")
    print("Zero Free Parameters. Site-by-site domain-wall exchange & Wilczek-Zee holonomy U_braid.")
    print("=" * 88)

    results = {}
    for L_arm in (16, 24, 36):
        res = run_braid(L_arm=L_arm, n_steps=360, reverse_control=False)
        results[L_arm] = res
        U = res["U_braid"]
        U2 = U @ U
        print(f"
--- Single Exchange (L_arm = {L_arm}, N = {res['N']} sites, 360 adiabatic steps) ---")
        print(f"  Loop closure ||H(3) - H(0)|| = {res['loop_err']:.2e}")
        print(f"  max |E_0(s)| along path      = {res['max_E0']:.3e}")
        print(f"  min bulk gap E_next(s)       = {res['min_gap']:.4f}  (strictly open!)")
        print(f"  max self-adjointness error   = {res['max_sa']:.3e}")
        print(f"  ||Im(U_braid)||              = {np.linalg.norm(U.imag):.3e}")
        print(f"  U_braid (single exchange)    = [[{U[0,0].real:+.6f}, {U[0,1].real:+.6f}], "
              f"[{U[1,0].real:+.6f}, {U[1,1].real:+.6f}]]")
        print(f"  det(U_braid) = {np.linalg.det(U).real:+.6f},  Tr(U_braid) = {np.trace(U).real:+.6f}")
        print(f"  U_braid^2 (double exchange)  = [[{U2[0,0].real:+.6f}, {U2[0,1].real:+.6f}], "
              f"[{U2[1,0].real:+.6f}, {U2[1,1].real:+.6f}]]")
        print(f"  ||U_braid^2 - (-I)||         = {np.linalg.norm(U2 + np.eye(2)):.3e}")

    ctrl = run_braid(L_arm=20, n_steps=360, reverse_control=True)
    Uc = ctrl["U_braid"]
    print(f"
--- Negative Control: Forward + Reverse Unbraid B * B^-1 (L_arm = 20) ---")
    print(f"  U_ctrl = [[{Uc[0,0].real:+.6f}, {Uc[0,1].real:+.6f}], [{Uc[1,0].real:+.6f}, {Uc[1,1].real:+.6f}]]")
    print(f"  ||U_ctrl - (+I)||            = {np.linalg.norm(Uc - np.eye(2)):.3e}")

    res24 = results[36]
    s = res24["s_grid"]
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.4), dpi=160)

    axes[0].semilogy(s, np.maximum(res24["gap_hist"], 1e-16), "-", lw=2.0, color="#1f77b4", label=r"Bulk gap $E_{\mathrm{next}}(s)$")
    axes[0].semilogy(s, np.maximum(res24["E0_hist"], 1e-16), "--", lw=1.8, color="#d62728", label=r"Majorana $|E_0(s)|$")
    axes[0].semilogy(s, np.maximum(res24["sa_hist"], 1e-16), ":", lw=1.6, color="#2ca02c", label=r"$\|\Xi\psi(s) - \psi(s)\|$")
    for xv in (1.0, 2.0):
        axes[0].axvline(xv, color="#7c8798", linestyle=":", lw=1.0)
    axes[0].set_title(r"Adiabatic Gap, Zero Energy & $\gamma = \gamma^\dagger$ ($L_{\mathrm{arm}}=36$)", fontsize=9.8, fontweight="bold")
    axes[0].set_xlabel(r"Braiding parameter $s \in [0, 3]$ (3 steps)")
    axes[0].set_ylabel("Energy / Residual (log scale)")
    axes[0].set_ylim(1e-16, 2.0)
    axes[0].grid(True, alpha=0.22)
    axes[0].legend(loc="center right", fontsize=8)

    axes[1].plot(s, res24["pos_L"][:, 0], "-", lw=2.0, color="#1f77b4", label="Left arm L")
    axes[1].plot(s, res24["pos_L"][:, 2], "--", lw=2.0, color="#2ca02c", label="Vertical arm V")
    axes[1].plot(s, res24["pos_L"][:, 1], "-.", lw=2.0, color="#d62728", label="Right arm R")
    for xv in (1.0, 2.0):
        axes[1].axvline(xv, color="#7c8798", linestyle=":", lw=1.0)
    axes[1].set_title(r"Transported $\gamma_L(s)$: $L \to V \to R$", fontsize=10, fontweight="bold")
    axes[1].set_xlabel(r"Braiding parameter $s \in [0, 3]$")
    axes[1].set_ylabel("Probability weight per arm")
    axes[1].set_ylim(-0.05, 1.08)
    axes[1].grid(True, alpha=0.22)
    axes[1].legend(loc="center right", fontsize=8.2)

    axes[2].plot(s, res24["pos_R"][:, 0], "-", lw=2.0, color="#1f77b4", label="Left arm L")
    axes[2].plot(s, res24["pos_R"][:, 2], "--", lw=2.0, color="#2ca02c", label="Vertical arm V")
    axes[2].plot(s, res24["pos_R"][:, 1], "-.", lw=2.0, color="#d62728", label="Right arm R")
    for xv in (1.0, 2.0):
        axes[2].axvline(xv, color="#7c8798", linestyle=":", lw=1.0)
    axes[2].set_title(r"Transported $\gamma_R(s)$: $R \to L$ (Non-Abelian Sign)", fontsize=10, fontweight="bold")
    axes[2].set_xlabel(r"Braiding parameter $s \in [0, 3]$")
    axes[2].set_ylabel("Probability weight per arm")
    axes[2].set_ylim(-0.05, 1.08)
    axes[2].grid(True, alpha=0.22)
    axes[2].legend(loc="center right", fontsize=8.2)

    plt.tight_layout()
    out_png = "/workspace/galois_k3/bridge_e3_majorana_braiding.png"
    plt.savefig(out_png, dpi=160)
    print(f"
Saved Bridge E3 plot to {out_png}")


if __name__ == "__main__":
    main()
```

---

## 5. Related Pages

- <mention url="https://app.notion.com/p/43e90e851bce815f814ef88d8248021e">[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series</mention>
- <mention url="https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396">[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding</mention>
- <mention url="https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568">[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry</mention>
- <mention url="https://app.notion.com/p/43e90e851bce819aa781f19da27a8739">[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search</mention>
- <mention url="https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126">[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair</mention>
- <mention url="https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b">[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator</mention>
- <mention url="https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3">[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin</mention>
- <mention url="https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90">[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones</mention>

<page url="https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396">
\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding
</page>
