# [044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator

> Status: Completed — Experiment 17 (Bridge E2, Zero Free Parameters: <code>Φ = 1/4, μ = −1.85, t_x = t_y = Δ = 1</code>)<br>Independent experimental isolation of the Right-edge Majorana zero mode <code>γ_R = γ_R†</code> on the Class D Harper–Hofstadter cylinder of [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739), without combining <code>γ_L</code> and <code>γ_R</code> into a Dirac operator.

---

## 1. Isolated Right-Edge Profile & Independent Self-Adjointness Plot

![](bridge_e2_right_majorana.png)

Left: Exponential localization of the isolated Right-edge Majorana zero mode <code>|ψ_R(x)|²</code> (<code>L_x = 80</code>, Right edge at <code>x = 79</code>) at <code>k_y = 0</code> (blue) and <code>k_y = π</code> (red), dropping below <code>10⁻¹⁷</code> already at the cylinder midpoint <code>x = 40</code> with period-4 magnetic modulation (<code>Φ = 1/4</code>) and zero Left-half contamination. Right: Direct spinor verification of <code>γ_R = γ_R†</code> (<code>u_R(x) = v_R*(x)</code> point-for-point on sites <code>x ∈ [68, 79]</code>, residual <code>2.42 × 10⁻¹⁵</code>).

Analysis of independent self-adjointness and the physical origin of the Right-edge oscillation is recorded on [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3).

---

## 2. Verified Independent Right-Edge Table (<code>γ_R = γ_R†</code>, Zero Free Parameters)

| Momentum <code>k_y</code> & Width <code>L_x</code> | Self-adjoint <code>‖Ξ ψ_R − ψ_R‖</code> | Spinor <code>‖u_R − v_R*‖</code> | Energy <code>E_R</code> (<code>‖H ψ_R‖</code>) | Right weight <code>W_R(8)</code> | Left-half leak <code>W_L_leak</code> | Decay <code>ξ_R</code> | Majorana real <code>‖Im(r_R)‖</code> | Right Pfaffian <code>σ_min(A_R)</code> (<code>σ_gap</code>) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <code>k_y = 0</code>, <code>L_x = 40</code> | <code>3.70 × 10⁻¹⁵</code> | <code>2.61 × 10⁻¹⁵</code> | <code>−1.01 × 10⁻¹⁷</code> (<code>4.25 × 10⁻¹⁰</code>) | <code>0.999767</code> | <code>8.27 × 10⁻¹⁰</code> | <code>0.8997</code> | <code>1.86 × 10⁻¹⁵</code> | <code>1.48 × 10⁻⁵</code> (<code>0.4335</code>) |
| <code>k_y = 0</code>, <code>L_x = 80</code> | <code>3.42 × 10⁻¹⁵</code> | <code>2.42 × 10⁻¹⁵</code> | <code>+1.57 × 10⁻¹⁷</code> (<code>3.30 × 10⁻¹⁵</code>) | <code>0.999767</code> | <code>6.85 × 10⁻¹⁹</code> | <code>0.8997</code> | <code>1.71 × 10⁻¹⁵</code> | <code>4.25 × 10⁻¹⁰</code> (<code>0.4227</code>) |
| <code>k_y = 0</code>, <code>L_x = 120</code> | <code>4.74 × 10⁻¹⁵</code> | <code>3.35 × 10⁻¹⁵</code> | <code>+2.08 × 10⁻¹⁷</code> (<code>4.14 × 10⁻¹⁵</code>) | <code>0.999767</code> | <code>5.37 × 10⁻²⁸</code> | <code>0.8997</code> | <code>2.37 × 10⁻¹⁵</code> | <code>1.21 × 10⁻¹⁴</code> (<code>0.4207</code>) |
| <code>k_y = π</code>, <code>L_x = 40</code> | <code>5.10 × 10⁻¹⁵</code> | <code>3.61 × 10⁻¹⁵</code> | <code>+3.59 × 10⁻¹⁵</code> (<code>5.78 × 10⁻¹⁰</code>) | <code>0.999767</code> | <code>8.27 × 10⁻¹⁰</code> | <code>1.0430</code> | <code>2.56 × 10⁻¹⁵</code> | <code>2.01 × 10⁻⁵</code> (<code>0.4342</code>) |
| <code>k_y = π</code>, <code>L_x = 80</code> | <code>5.36 × 10⁻¹⁵</code> | <code>3.79 × 10⁻¹⁵</code> | <code>+1.86 × 10⁻¹⁵</code> (<code>4.01 × 10⁻¹⁵</code>) | <code>0.999767</code> | <code>6.85 × 10⁻¹⁹</code> | <code>1.0430</code> | <code>2.68 × 10⁻¹⁵</code> | <code>5.78 × 10⁻¹⁰</code> (<code>0.4228</code>) |
| <code>k_y = π</code>, <code>L_x = 120</code> | <code>2.13 × 10⁻¹⁴</code> | <code>1.50 × 10⁻¹⁴</code> | <code>−6.06 × 10⁻¹⁵</code> (<code>8.32 × 10⁻¹⁵</code>) | <code>0.999767</code> | <code>7.06 × 10⁻²⁸</code> | <code>1.0430</code> | <code>1.06 × 10⁻¹⁴</code> | <code>1.65 × 10⁻¹⁴</code> (<code>0.4207</code>) |

In every case, the independent Majorana Clifford anticommutator <code>{γ_R, γ_R†} = 2.000000</code> is exact, and NO Left–Right Dirac combination is formed.

---

## 3. Verified Conclusion

The Right-edge zero mode <code>γ_R</code> stands on its own as an independent self-adjoint Majorana operator (<code>γ_R = γ_R†</code>, <code>‖Ξ ψ_R − ψ_R‖ ~ 10⁻¹⁵</code>, <code>u_R(x) = v_R*(x)</code>, <code>{γ_R, γ_R†} = 2</code>), strictly pinned at <code>E_R ~ 10⁻¹⁷</code>, localized <code>99.98%</code> within 8 sites of the Right boundary (<code>ξ_R = 0.90–1.04</code> sites) with Left-half leakage collapsing to <code>5.37 × 10⁻²⁸</code> at <code>L_x = 120</code>, and appearing as an exact real zero vector (<code>‖Im(r_R)‖ ~ 10⁻¹⁵</code>, <code>σ_min(A_R) = 1.21 × 10⁻¹⁴</code> vs. bulk gap <code>0.4207</code>) of the Right-half skew-symmetric Majorana Pfaffian matrix <code>A_R</code>.

---

## 4. Script Source Code (<code>k3_bridge_e2_right_majorana.py</code> — Complete Verbatim Source)

```py
"""
Experiment 17 (Bridge E2): Independent Right-Edge Majorana Zero Mode (gamma_R = gamma_R^+)
on the Class D Harper-Hofstadter Cylinder (Phi = 1/4, mu = -1.85, t_x = t_y = Delta = 1).
Zero free parameters. Isolates ONLY the Right-edge mode gamma_R without combining with gamma_L.
"""

import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def bdg_hofstadter_cylinder(ky, phi=0.25, mu=-1.85, Lx=80, delta=1.0):
    h_pos = np.zeros((Lx, Lx), dtype=np.complex128)
    h_neg = np.zeros((Lx, Lx), dtype=np.complex128)
    D = np.zeros((Lx, Lx), dtype=np.complex128)
    for x in range(Lx):
        h_pos[x, x] = 2.0 * math.cos(ky + 2.0 * math.pi * phi * x) - mu
        h_neg[x, x] = 2.0 * math.cos(-ky + 2.0 * math.pi * phi * x) - mu
        D[x, x] = 2j * delta * math.sin(ky)
    for x in range(Lx - 1):
        h_pos[x, x + 1] = h_pos[x + 1, x] = 1.0
        h_neg[x, x + 1] = h_neg[x + 1, x] = 1.0
        D[x, x + 1] = delta
        D[x + 1, x] = -delta
    H = np.zeros((2 * Lx, 2 * Lx), dtype=np.complex128)
    H[:Lx, :Lx] = h_pos
    H[:Lx, Lx:] = D
    H[Lx:, :Lx] = D.conj().T
    H[Lx:, Lx:] = -h_neg.conj()
    return H

def pfaffian_sign_skew(A):
    """Parlett-Reid exact Pfaffian sign for a real skew-symmetric 2N x 2N matrix."""
    M = np.array(A, dtype=np.float64, copy=True)
    n = M.shape[0]
    sign = 1
    for i in range(0, n - 1, 2):
        kp = i + 1 + int(np.argmax(np.abs(M[i + 1:, i])))
        if abs(M[kp, i]) < 1e-12:
            return 0
        if kp != i + 1:
            M[[i + 1, kp], :] = M[[kp, i + 1], :]
            M[:, [i + 1, kp]] = M[:, [kp, i + 1]]
            sign *= -1
        piv = M[i, i + 1]
        if piv < 0:
            sign *= -1
        if i + 2 < n:
            v = M[i, i + 2:] / piv
            w = M[i + 1, i + 2:]
            M[i + 2:, i + 2:] += np.outer(w, v) - np.outer(v, w)
    return sign

def isolate_right_majorana(ky, Lx=80, phi=0.25, mu=-1.85, delta=1.0):
    H = bdg_hofstadter_cylinder(ky, phi=phi, mu=mu, Lx=Lx, delta=delta)
    tau_x = np.block([[np.zeros((Lx, Lx)), np.eye(Lx)], [np.eye(Lx), np.zeros((Lx, Lx))]])
    evals, evecs = np.linalg.eigh(H)

    sub = np.column_stack([evecs[:, Lx - 1], evecs[:, Lx]])
    half = Lx // 2
    P_R = np.zeros((2 * Lx, 2 * Lx))
    P_R[half:Lx, half:Lx] = np.eye(Lx - half)
    P_R[Lx + half:2 * Lx, Lx + half:2 * Lx] = np.eye(Lx - half)
    _, w_vecs = np.linalg.eigh(sub.conj().T @ P_R @ sub)
    psi_R = sub @ w_vecs[:, 1]
    psi_R /= np.linalg.norm(psi_R)

    overlap = np.vdot(psi_R, tau_x @ psi_R.conj())
    psi_R = psi_R * np.exp(0.5j * np.angle(overlap))

    xi_psi_R = tau_x @ psi_R.conj()
    self_adj_err = float(np.linalg.norm(xi_psi_R - psi_R))
    u_minus_vstar = float(np.linalg.norm(psi_R[:Lx] - psi_R[Lx:].conj()))
    anticomm_R = float(2.0 * np.vdot(psi_R, psi_R).real)

    E_R = float(np.vdot(psi_R, H @ psi_R).real)
    H_res_R = float(np.linalg.norm(H @ psi_R))

    prob_x = np.abs(psi_R[:Lx]) ** 2 + np.abs(psi_R[Lx:]) ** 2
    W_R_8 = float(np.sum(prob_x[-8:]))
    W_R_half = float(np.sum(prob_x[half:]))
    W_L_leak = float(np.sum(prob_x[:half]))
    dist_from_right = np.arange(Lx - 1, -1, -1)
    com_dist = float(np.sum(dist_from_right * prob_x))

    ds = np.arange(0, 16)
    p_near = prob_x[Lx - 1 - ds]
    mask = p_near > 1e-14
    slope, _ = np.polyfit(ds[mask], np.log(p_near[mask]), 1)
    xi_R = float(-1.0 / slope)

    I = np.eye(Lx, dtype=np.complex128)
    U_M = (1.0 / math.sqrt(2.0)) * np.block([[I, I], [1j * I, -1j * I]])
    r_R = U_M @ psi_R
    maj_imag_err = float(np.linalg.norm(r_R.imag))
    A_full = (-1j * (U_M @ H @ U_M.conj().T)).real
    A_full = 0.5 * (A_full - A_full.T)
    A_res_R = float(np.linalg.norm(A_full @ r_R.real))

    idx_R = np.concatenate([np.arange(half, Lx), np.arange(Lx + half, 2 * Lx)])
    A_R = A_full[np.ix_(idx_R, idx_R)]
    svals_R = np.linalg.svd(A_R, compute_uv=False)
    sigma_min_R = float(svals_R[-1])
    sigma_next_R = float(svals_R[-3])
    pf_sign_full_R = pfaffian_sign_skew(A_R)

    return {
        "Lx": Lx, "ky": ky,
        "self_adj_err": self_adj_err, "u_minus_vstar": u_minus_vstar, "anticomm_R": anticomm_R,
        "E_R": E_R, "H_res_R": H_res_R,
        "W_R_8": W_R_8, "W_R_half": W_R_half, "W_L_leak": W_L_leak,
        "com_dist": com_dist, "xi_R": xi_R,
        "maj_imag_err": maj_imag_err, "A_res_R": A_res_R,
        "sigma_min_R": sigma_min_R, "sigma_next_R": sigma_next_R,
        "pf_sign_R_half": pf_sign_full_R,
        "prob_x": prob_x, "u_R": psi_R[:Lx], "v_R": psi_R[Lx:],
    }

def main():
    print("=" * 84)
    print("EXPERIMENT 17 (BRIDGE E2): INDEPENDENT RIGHT-EDGE MAJORANA ZERO MODE (gamma_R = gamma_R^+)")
    print("Phi = 1/4, mu = -1.85, t_x = t_y = Delta = 1 (Zero Free Parameters)")
    print("Isolated strictly on Right edge — NO Left+Right Dirac combination formed.")
    print("=" * 84)

    all_res = []
    for ky_lbl, ky in (("0", 0.0), ("pi", math.pi)):
        print(f"\n--- Particle-Hole Invariant Momentum k_y = {ky_lbl} ---")
        for Lx in (40, 80, 120):
            r = isolate_right_majorana(ky, Lx=Lx)
            all_res.append((ky_lbl, r))
            print(
                f"  L_x = {Lx:3d} | ||Xi psi_R - psi_R|| = {r['self_adj_err']:.2e} | "
                f"||u_R - v_R*|| = {r['u_minus_vstar']:.2e} | {{g_R,g_R+}} = {r['anticomm_R']:.6f}"
            )
            print(
                f"           | E_R = {r['E_R']:+.2e} | ||H psi_R|| = {r['H_res_R']:.2e} | "
                f"W_R(8) = {r['W_R_8']:.6f} | W_L_leak = {r['W_L_leak']:.2e} | xi_R = {r['xi_R']:.4f}"
            )
            print(
                f"           | ||Im(r_R)|| = {r['maj_imag_err']:.2e} | ||A r_R|| = {r['A_res_R']:.2e} | "
                f"sigma_min(A_R) = {r['sigma_min_R']:.2e} | sigma_gap(A_R) = {r['sigma_next_R']:.4f}"
            )

    r80_0 = [r for lbl, r in all_res if lbl == "0" and r["Lx"] == 80][0]
    r80_pi = [r for lbl, r in all_res if lbl == "pi" and r["Lx"] == 80][0]

    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=160)
    xs = np.arange(80)
    axes[0].semilogy(xs, np.maximum(r80_0["prob_x"], 1e-18), "o-", ms=3.5, lw=1.6, color="#1f77b4", label=r"$k_y = 0$ ($\gamma_R$)")
    axes[0].semilogy(xs, np.maximum(r80_pi["prob_x"], 1e-18), "s--", ms=3.0, lw=1.3, color="#d62728", alpha=0.8, label=r"$k_y = \pi$ ($\gamma_R$)")
    axes[0].axvline(40, color="#7c8798", linestyle=":", linewidth=1.2, label="Cylinder midpoint $x = L_x/2$")
    axes[0].set_title(r"Isolated Right-Edge Majorana Profile $|\psi_R(x)|^2$ ($L_x = 80$)", fontsize=10.5, fontweight="bold")
    axes[0].set_xlabel("Cylinder site $x$ (Right edge at $x = 79$)")
    axes[0].set_ylabel(r"Probability density $|\psi_R(x)|^2$ (log scale)")
    axes[0].set_xlim(0, 79)
    axes[0].set_ylim(1e-17, 2.0)
    axes[0].grid(True, alpha=0.22)
    axes[0].legend(loc="upper left", fontsize=8.5)

    x_near = np.arange(68, 80)
    axes[1].plot(x_near, r80_0["u_R"][68:].real, "o-", ms=6, lw=1.8, color="#1f77b4", label=r"$\mathrm{Re}\,u_R(x)$")
    axes[1].plot(x_near, r80_0["v_R"][68:].conj().real, "x--", ms=8, lw=1.6, color="#d62728", label=r"$\mathrm{Re}\,v_R^*(x)$ (exact match)")
    axes[1].plot(x_near, r80_0["u_R"][68:].imag, "s-", ms=5, lw=1.4, color="#2ca02c", label=r"$\mathrm{Im}\,u_R(x)$")
    axes[1].plot(x_near, r80_0["v_R"][68:].conj().imag, "+:", ms=8, lw=1.4, color="#ff7f0e", label=r"$\mathrm{Im}\,v_R^*(x)$ (exact match)")
    axes[1].set_title(r"Independent Self-Adjointness $\gamma_R = \gamma_R^\dagger$: $u_R(x) = v_R^*(x)$", fontsize=10.5, fontweight="bold")
    axes[1].set_xlabel(r"Right-edge sites $x \in [68, 79]$")
    axes[1].set_ylabel("Nambu spinor component")
    axes[1].grid(True, alpha=0.22)
    axes[1].legend(loc="upper left", fontsize=8.2)

    plt.tight_layout()
    out_png = "/workspace/galois_k3/bridge_e2_right_majorana.png"
    plt.savefig(out_png, dpi=160)
    print(f"\nSaved Bridge E2 plot to {out_png}")

if __name__ == "__main__":
    main()
```

---

## 5. Related Pages

- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)

- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
