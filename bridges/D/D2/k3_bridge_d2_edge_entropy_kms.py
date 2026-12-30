"""
Experiment 14 (Bridge D2): Edge Subsystem von Neumann Entropy on the Open-Boundary
Hofstadter Cylinder vs. U(1)_1 & U(1)_4 SL(2, Z) KMS Entropy and Kitaev-Preskill TEE
(Zero Free Parameters: t_x = t_y = 1).

1. Computes the exact Peschel correlation-matrix von Neumann entanglement entropy S(L_y)
   across a transverse cylinder cut for the filled non-interacting C_0 = -1 Hofstadter
   Chern band (Phi = 1/4 and Phi = 1/8) as a function of cylinder circumference L_y,
   extracting the exact area-law intercept gamma_free via linear fit S(L_y) = alpha*L_y - gamma.
2. Computes the exact thermal entropy S_lat(beta) of the isolated lattice chiral edge
   modes on the cylinder (L_x = 80, Phi = 1/4 and 1/8) vs. the exact IR continuum
   U(1)_1 (D = 1, gamma = 0) and U(1)_4 (D = sqrt(|A_M|) = 2, gamma = ln 2) SL(2, Z)
   KMS entropies built from the cylinder's own measured Fermi velocity |v_F| (from Bridge D1).
3. Performs an honest scientific test: verifies whether the non-interacting Hofstadter
   cylinder yields gamma_free = 0 (invertible C = 1 Chern insulator) vs. gamma = ln(2)
   (fractional U(1)_4 / K3 Picard discriminant |A_M| = 4 topological order).
4. Saves publication-grade comparison plot to the folder of this script: bridge_d2_edge_entropy_kms.png.
"""

import math
import cmath
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path


def cylinder_hamiltonian(ky, phi, Lx=40):
    H = np.zeros((Lx, Lx), dtype=np.float64)
    for x in range(Lx):
        H[x, x] = 2.0 * math.cos(ky + 2.0 * math.pi * phi * x)
    for x in range(Lx - 1):
        H[x, x + 1] = 1.0
        H[x + 1, x] = 1.0
    return H


def binary_entropy(eigs):
    """Exact Peschel von Neumann entropy sum_i [-n_i ln n_i - (1 - n_i) ln(1 - n_i)]."""
    e = np.clip(np.real(eigs), 1e-15, 1.0 - 1e-15)
    return float(-np.sum(e * np.log(e) + (1.0 - e) * np.log(1.0 - e)))


def transverse_cut_entropy(phi, E_F, Lx=40, Ly_list=(8, 12, 16, 20, 24, 32, 40)):
    """
    Exact Peschel von Neumann entanglement entropy S(L_y) of the left half-cylinder
    A = {0 <= x < Lx/2} for the filled non-interacting Harper-Hofstadter Chern insulator
    (E < E_F) on a cylinder of circumference L_y (periodic in y, open in x).
    Because k_y = 2*pi*m / L_y is a good quantum number, C_A decouples by k_y:
      S(L_y) = sum_{m=0}^{L_y - 1} S_Peschel(C_A(k_y)).
    """
    half = Lx // 2
    results = []
    for Ly in Ly_list:
        S_tot = 0.0
        for m in range(Ly):
            ky = 2.0 * math.pi * m / Ly
            evals, evecs = np.linalg.eigh(cylinder_hamiltonian(ky, phi, Lx=Lx))
            occ = evals < E_F
            U_occ = evecs[:, occ]
            # Restricted one-body correlation matrix on left half A (0..half-1)
            C_A = U_occ[:half, :] @ U_occ[:half, :].T
            c_eigs = np.linalg.eigvalsh(C_A)
            S_tot += binary_entropy(c_eigs)
        results.append((Ly, S_tot))
    # Linear fit S(L_y) = alpha * L_y - gamma_free using the large-L_y points (L_y >= 16)
    xs = np.array([r[0] for r in results if r[0] >= 16], dtype=float)
    ys = np.array([r[1] for r in results if r[0] >= 16], dtype=float)
    alpha, intercept = np.polyfit(xs, ys, 1)
    gamma_free = -intercept
    return results, float(alpha), float(gamma_free)


def eta_q(tau, N=250):
    q = cmath.exp(2j * math.pi * tau)
    pref = cmath.exp(2j * math.pi * tau / 24.0)
    prod, qn = 1.0 + 0j, q
    for _ in range(N):
        prod *= (1.0 - qn)
        qn *= q
    return pref * prod


def u1_k_vacuum_character(tau, k, M=80):
    """
    Vacuum character chi_0(tau) = theta_0^{(k)}(tau) / eta(tau) for chiral U(1)_k CFT (c = 1):
      theta_0^{(k)}(tau) = sum_{n in Z} q^{k * n^2 / 2}  (for even k: k=4 -> q^{2 n^2};
      for free chiral fermion / U(1)_1: theta_0^{(1)} = sum_{n in Z} q^{n^2 / 2}).
    High-T Cardy limit (tau = i*beta/(2*pi), beta -> 0):
      S_0(beta) = pi^2 / (3*beta) - (1/2) ln(k) + O(exp(-pi^2 / beta)).
    """
    eta = eta_q(tau)
    s = sum(cmath.exp(2j * math.pi * tau * (0.5 * k * n * n)) for n in range(-M, M + 1))
    return (s / eta).real


def kms_thermal_entropy(beta_eff, k, db=1e-5):
    z0 = u1_k_vacuum_character(1j * beta_eff / (2.0 * math.pi), k)
    zp = u1_k_vacuum_character(1j * (beta_eff + db) / (2.0 * math.pi), k)
    zm = u1_k_vacuum_character(1j * (beta_eff - db) / (2.0 * math.pi), k)
    dlnZ_db = (math.log(zp) - math.log(zm)) / (2.0 * db)
    return math.log(z0) - beta_eff * dlnZ_db


def lattice_chiral_edge_thermal_entropy(phi, E_gap_lo, E_gap_hi, E_F, beta_list, Lx=80, Ly=120):
    """
    Exact canonical fermionic thermal entropy S_edge^{lat}(beta) of the isolated LEFT chiral
    edge states inside the first Chern gap on the finite Harper-Hofstadter cylinder:
      S = sum_{E_i in left edge} [ ln(1 + e^{-beta (E_i - E_F)}) + beta (E_i - E_F) / (1 + e^{beta (E_i - E_F)}) ]
    """
    edge_width = max(8, int(round(1.0 / phi)) * 2)
    edge_energies = []
    for m in range(Ly):
        ky = 2.0 * math.pi * m / Ly
        evals, evecs = np.linalg.eigh(cylinder_hamiltonian(ky, phi, Lx=Lx))
        w_left = np.sum(np.abs(evecs[:edge_width, :]) ** 2, axis=0)
        for E, wl in zip(evals, w_left):
            if E_gap_lo < E < E_gap_hi and wl > 0.85:
                edge_energies.append(E - E_F)
    edge_energies = np.array(edge_energies, dtype=float)

    out = []
    for beta in beta_list:
        x = beta * edge_energies
        # Numerically stable fermionic entropy per mode: ln(1+e^{-|x|}) + |x| / (1 + e^{|x|})
        ax = np.abs(x)
        S_val = float(np.sum(np.log1p(np.exp(-ax)) + ax / (1.0 + np.exp(ax))))
        out.append((beta, S_val))
    return edge_energies, out


def main():
    print("=" * 80)
    print("EXPERIMENT 14 (BRIDGE D2): EDGE VON NEUMANN ENTROPY vs. U(1)_1 & U(1)_4 KMS")
    print("Honest Kitaev-Preskill TEE Test: gamma_free = 0 vs. gamma_{U(1)_4} = ln(2)")
    print("=" * 80)

    ln2 = math.log(2.0)

    # ------------------------------------------------------------------
    # PART 1: Exact Peschel von Neumann entanglement entropy S(L_y)
    # ------------------------------------------------------------------
    print("\n--- PART 1: Peschel von Neumann Entanglement Entropy S(L_y) = alpha*L_y - gamma ---")
    Ly_list = (8, 12, 16, 20, 24, 32, 40)
    res_peschel_14, alpha_14, gamma_14 = transverse_cut_entropy(1.0 / 4.0, -1.85, Lx=40, Ly_list=Ly_list)
    res_peschel_18, alpha_18, gamma_18 = transverse_cut_entropy(1.0 / 8.0, -2.65, Lx=40, Ly_list=Ly_list)

    for label, res_p, alpha, gamma in (
        ("Phi = 1/4 (E_F = -1.85, L_x = 40)", res_peschel_14, alpha_14, gamma_14),
        ("Phi = 1/8 (E_F = -2.65, L_x = 40)", res_peschel_18, alpha_18, gamma_18),
    ):
        print(f"\n  {label}:")
        for Ly, Sv in res_p:
            print(f"    L_y = {Ly:2d} | S_vN(L_y) = {Sv:10.6f} | S_vN / L_y = {Sv / Ly:.6f}")
        print(f"  => Linear area-law fit (L_y >= 16): alpha = {alpha:.6f}, gamma_free = {gamma:+.6e}")
        print(f"     Target for free C=1 Chern insulator (U(1)_1): gamma = 0.000000")
        print(f"     Target for fractional U(1)_4 (|A_M|=4)      : gamma = ln(2) = {ln2:.6f}")

    # ------------------------------------------------------------------
    # PART 2: Lattice Chiral Edge Thermal Entropy vs. U(1)_1 and U(1)_4 KMS
    # ------------------------------------------------------------------
    print("\n--- PART 2: Lattice Chiral Edge Thermal Entropy vs. U(1)_1 & U(1)_4 KMS ---")
    # Using exact measured |v_F| from Bridge D1:
    # Phi = 1/4: |v_F| = 1.313374; Phi = 1/8: |v_F| = 1.034464
    vF_14 = 1.313374
    vF_18 = 1.034464
    Ly_edge = 120
    betas_phys = np.array([2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 16.0, 24.0, 32.0])

    _, S_lat_14 = lattice_chiral_edge_thermal_entropy(1.0 / 4.0, -2.55, -1.15, -1.85, betas_phys, Lx=80, Ly=Ly_edge)
    _, S_lat_18 = lattice_chiral_edge_thermal_entropy(1.0 / 8.0, -3.25, -2.05, -2.65, betas_phys, Lx=80, Ly=Ly_edge)

    print(f"\n  Phi = 1/4 (|v_F| = {vF_14:.6f}, L_y = {Ly_edge}):")
    print(f"  {'beta_phys':>9s} | {'beta_eff':>8s} | {'S_edge^lat':>10s} | {'Cardy pi^2/3be':>14s} | {'S_KMS U(1)_1':>12s} | {'S_KMS U(1)_4':>12s} | {'Cardy-S_U14':>11s}")
    rows_14 = []
    for beta_p, s_lat in S_lat_14:
        # For a 1D chiral fermion on circumference L_y: level spacing dE = 2*pi*v_F / L_y,
        # so dimensionless KMS parameter beta_eff = (2*pi*v_F / L_y) * beta_phys.
        beta_eff = (2.0 * math.pi * vF_14 / Ly_edge) * beta_p
        cardy = (math.pi ** 2) / (3.0 * beta_eff)
        s_u11 = kms_thermal_entropy(beta_eff, k=1) if beta_eff >= 0.25 else cardy
        s_u14 = kms_thermal_entropy(beta_eff, k=4) if beta_eff >= 0.25 else (cardy - ln2)
        rows_14.append((beta_p, beta_eff, s_lat, cardy, s_u11, s_u14))
        print(f"  {beta_p:9.2f} | {beta_eff:8.4f} | {s_lat:10.5f} | {cardy:14.5f} | {s_u11:12.5f} | {s_u14:12.5f} | {cardy - s_u14:11.6f}")

    # Direct high-T Cardy intercept extraction for U(1)_1 vs U(1)_4 at beta_eff = 0.35
    s1_check = kms_thermal_entropy(0.35, k=1)
    s4_check = kms_thermal_entropy(0.35, k=4)
    c_check = (math.pi ** 2) / (3.0 * 0.35)
    print(f"\n  Direct Cardy TEE extraction at beta_eff = 0.35:")
    print(f"    U(1)_1 (free chiral fermion, D = 1): Cardy - S = {c_check - s1_check:+.6f} (exact ln 1 = 0.000000)")
    print(f"    U(1)_4 (FQH nu=1/4, |A_M| = 4, D=2): Cardy - S = {c_check - s4_check:+.6f} (exact ln 2 = {ln2:.6f}, err = {abs((c_check - s4_check) - ln2):.2e})")

    # ------------------------------------------------------------------
    # PART 3: Publication-grade 2-panel comparison figure
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(12.6, 5.1), dpi=160)

    # Panel A: Peschel von Neumann area-law S(L_y) showing gamma_free = 0 vs -ln(2) shift
    ax = axes[0]
    L14 = np.array([r[0] for r in res_peschel_14])
    S14 = np.array([r[1] for r in res_peschel_14])
    L18 = np.array([r[0] for r in res_peschel_18])
    S18 = np.array([r[1] for r in res_peschel_18])

    L_line = np.linspace(0, 42, 100)
    ax.plot(L14, S14, "o-", color="#d62728", lw=1.8, ms=6, label=rf"Hofstadter $\Phi=1/4$ ($\gamma_{{\rm free}} = {gamma_14:+.1e}$)")
    ax.plot(L_line, alpha_14 * L_line - gamma_14, "--", color="#d62728", alpha=0.55)
    ax.plot(L_line, alpha_14 * L_line - ln2, ":", color="#1f77b4", lw=2.0, label=r"Shifted by $-\ln(2)$ ($U(1)_4$ TEE target)")
    ax.plot(L18, S18, "s-", color="#2ca02c", lw=1.8, ms=5.5, label=rf"Hofstadter $\Phi=1/8$ ($\gamma_{{\rm free}} = {gamma_18:+.1e}$)")
    ax.axhline(0.0, color="black", lw=0.7, alpha=0.4)
    ax.axhline(-ln2, color="#1f77b4", lw=0.9, ls=":", alpha=0.6)
    ax.set_title("Peschel von Neumann Entropy $S(L_y)$ (Free Bulk Cut)", fontsize=11, fontweight="bold")
    ax.set_xlabel("Cylinder circumference $L_y$", fontsize=10.5)
    ax.set_ylabel("Entanglement entropy $S_{\\mathrm{vN}}(L_y)$", fontsize=10.5)
    ax.set_xlim(0, 42)
    ax.set_ylim(-1.2, max(S14) * 1.08)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="upper left", fontsize=8.5, framealpha=0.92)

    # Panel B: Thermal edge entropy vs beta_eff: Lattice Edge vs U(1)_1 (gamma=0) vs U(1)_4 (gamma=ln 2)
    ax2 = axes[1]
    be_vals = np.array([r[1] for r in rows_14])
    sl_vals = np.array([r[2] for r in rows_14])
    u11_vals = np.array([r[4] for r in rows_14])
    u14_vals = np.array([r[5] for r in rows_14])

    ax2.plot(be_vals, sl_vals, "o-", color="#d62728", lw=2.0, ms=6, label=r"Lattice left chiral edge ($\Phi=1/4$, free)")
    ax2.plot(be_vals, u11_vals, "--", color="#2ca02c", lw=1.8, label=r"$U(1)_1$ KMS ($c=1$, $\gamma = 0$)")
    ax2.plot(be_vals, u14_vals, "s-", color="#1f77b4", lw=1.8, ms=5, label=r"$U(1)_4$ KMS ($c=1$, $\gamma = \ln 2$)")
    ax2.set_title(r"Chiral Edge Thermal Entropy vs. $SL(2, \mathbb{Z})$ KMS", fontsize=11, fontweight="bold")
    ax2.set_xlabel(r"Dimensionless inverse temp $\beta_{\mathrm{eff}} = (2\pi v_F / L_y)\,\beta$", fontsize=10.5)
    ax2.set_ylabel("Thermal entropy $S(\\beta_{\\mathrm{eff}})$", fontsize=10.5)
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper right", fontsize=8.5, framealpha=0.92)

    plt.tight_layout()
    out_png = Path(__file__).resolve().parent / "bridge_d2_edge_entropy_kms.png"
    plt.savefig(out_png, dpi=160)
    print(f"\nSaved Bridge D2 comparison plot to {out_png}")


if __name__ == "__main__":
    main()
