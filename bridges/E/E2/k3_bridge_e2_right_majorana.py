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
from pathlib import Path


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
    """
    Isolate ONLY the Right-edge Majorana zero mode psi_R (localized near x = Lx - 1),
    fix its U(1) gauge so Xi psi_R = +psi_R (gamma_R = gamma_R^+), and measure all
    independent diagnostics without forming any Left+Right Dirac combination.
    """
    H = bdg_hofstadter_cylinder(ky, phi=phi, mu=mu, Lx=Lx, delta=delta)
    tau_x = np.block([[np.zeros((Lx, Lx)), np.eye(Lx)], [np.eye(Lx), np.zeros((Lx, Lx))]])
    evals, evecs = np.linalg.eigh(H)

    # Zero-mode doublet subspace (indices Lx-1, Lx)
    sub = np.column_stack([evecs[:, Lx - 1], evecs[:, Lx]])
    half = Lx // 2
    P_R = np.zeros((2 * Lx, 2 * Lx))
    P_R[half:Lx, half:Lx] = np.eye(Lx - half)
    P_R[Lx + half:2 * Lx, Lx + half:2 * Lx] = np.eye(Lx - half)
    w_vals, w_vecs = np.linalg.eigh(sub.conj().T @ P_R @ sub)
    # Pick strictly the eigenvector supported on the Right half (largest eigenvalue of P_R)
    psi_R = sub @ w_vecs[:, 1]
    psi_R /= np.linalg.norm(psi_R)

    # Fix global phase so that Xi psi_R = tau_x psi_R^* = +psi_R (gamma_R = gamma_R^+)
    overlap = np.vdot(psi_R, tau_x @ psi_R.conj())
    phase = 0.5 * np.angle(overlap)
    psi_R = psi_R * np.exp(1j * phase)

    # 1. Self-adjointness checks for gamma_R independently
    xi_psi_R = tau_x @ psi_R.conj()
    self_adj_err = float(np.linalg.norm(xi_psi_R - psi_R))
    u_minus_vstar = float(np.linalg.norm(psi_R[:Lx] - psi_R[Lx:].conj()))
    anticomm_R = float(2.0 * np.vdot(psi_R, psi_R).real)  # {gamma_R, gamma_R^+} = 2

    # 2. Independent energy & Hamiltonian residual of psi_R
    E_R = float(np.vdot(psi_R, H @ psi_R).real)
    H_res_R = float(np.linalg.norm(H @ psi_R))

    # 3. Localization profile on the Right edge
    prob_x = np.abs(psi_R[:Lx]) ** 2 + np.abs(psi_R[Lx:]) ** 2
    edge_w = 8
    W_R_8 = float(np.sum(prob_x[-edge_w:]))
    W_R_half = float(np.sum(prob_x[half:]))
    W_L_leak = float(np.sum(prob_x[:half]))
    dist_from_right = np.arange(Lx - 1, -1, -1)
    com_dist = float(np.sum(dist_from_right * prob_x))

    # Exponential decay length xi_R fitted on sites d = 0..15 from right edge
    ds = np.arange(0, 16)
    p_near = prob_x[Lx - 1 - ds]
    mask = p_near > 1e-14
    slope, _ = np.polyfit(ds[mask], np.log(p_near[mask]), 1)
    xi_R = float(-1.0 / slope)

    # 4. Majorana-basis reality & Right-half Pfaffian trace
    I = np.eye(Lx, dtype=np.complex128)
    U_M = (1.0 / math.sqrt(2.0)) * np.block([[I, I], [1j * I, -1j * I]])
    r_R = U_M @ psi_R
    maj_imag_err = float(np.linalg.norm(r_R.imag))
    A_full = (-1j * (U_M @ H @ U_M.conj().T)).real
    A_full = 0.5 * (A_full - A_full.T)
    A_res_R = float(np.linalg.norm(A_full @ r_R.real))

    # Right-half restricted Majorana matrix A_R (purely on x in [half, Lx-1])
    idx_R = np.concatenate([np.arange(half, Lx), np.arange(Lx + half, 2 * Lx)])
    A_R = A_full[np.ix_(idx_R, idx_R)]
    svals_R = np.linalg.svd(A_R, compute_uv=False)
    sigma_min_R = float(svals_R[-1])
    sigma_next_R = float(svals_R[-3])  # first gapped pair above the Right-edge zero mode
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

    # Plot 2-panel figure for L_x = 80, k_y = 0 (and k_y = pi comparison)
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

    # Panel 2: Independent Self-Adjointness check u_R(x) vs v_R^*(x) near the Right edge
    x_near = np.arange(68, 80)
    axes[1].plot(x_near, r80_0["u_R"][68:].real, "o-", ms=6, lw=1.8, color="#1f77b4", label=r"$\mathrm{Re}\,u_R(x)$")
    axes[1].plot(x_near, r80_0["v_R"][68:].conj().real, "x--", ms=8, lw=1.6, color="#d62728", label=r"$\mathrm{Re}\,v_R^*(x)$ (exact match)")
    axes[1].plot(x_near, r80_0["u_R"][68:].imag, "s-", ms=5, lw=1.4, color="#2ca02c", label=r"$\mathrm{Im}\,u_R(x)$")
    axes[1].plot(x_near, r80_0["v_R"][68:].conj().imag, "+:", ms=8, lw=1.4, color="#ff7f0e", label=r"$\mathrm{Im}\,v_R^*(x)$ (exact match)")
    axes[1].set_title(r"Independent Self-Adjointness $\gamma_R = \gamma_R^\dagger$: $u_R(x) = v_R^*(x)$", fontsize=10.5, fontweight="bold")
    axes[1].set_xlabel("Right-edge sites $x \in [68, 79]$")
    axes[1].set_ylabel("Nambu spinor component")
    axes[1].grid(True, alpha=0.22)
    axes[1].legend(loc="upper left", fontsize=8.2)

    plt.tight_layout()
    out_png = Path(__file__).resolve().parent / "bridge_e2_right_majorana.png"
    plt.savefig(out_png, dpi=160)
    print(f"\nSaved Bridge E2 plot to {out_png}")


if __name__ == "__main__":
    main()
