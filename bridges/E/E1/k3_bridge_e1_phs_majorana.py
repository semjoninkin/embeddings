"""
Experiment 16 (Bridge E1): Particle-Hole Symmetry (Class A -> Class D) on the
Open-Boundary Harper-Hofstadter Cylinder — Majorana Zero Mode Search,
Spectral Z2 Pfaffian Invariant, Finite-Size Scaling, and KMS Thermal Robustness
(Zero Free Parameters: t_x = t_y = 1, canonical p-wave Delta = 1; control Delta = 0).
"""

import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path


def hofstadter_normal(ky, phi, mu, Lx, periodic=False):
    """Normal-state Harper-Hofstadter Hamiltonian (t_x = t_y = 1) from Bridge D1."""
    h = np.zeros((Lx, Lx), dtype=np.complex128)
    for x in range(Lx):
        h[x, x] = 2.0 * math.cos(ky + 2.0 * math.pi * phi * x) - mu
    for x in range(Lx - 1):
        h[x, x + 1] = 1.0
        h[x + 1, x] = 1.0
    if periodic:
        h[Lx - 1, 0] = 1.0
        h[0, Lx - 1] = 1.0
    return h


def bdg_hofstadter_hamiltonian(ky, phi, mu, Lx, delta=1.0, periodic=False):
    """
    Parameter-free Class D BdG Hamiltonian on the Hofstadter cylinder:
      H_BdG(ky) = [[ h(ky),       Delta(ky)   ],
                   [ Delta(ky)^+, -h(-ky)^*   ]]
    with canonical spinless chiral p-wave pairing (Delta = 1, zero free parameters):
      Delta_{x,x}(ky)   = 2 i Delta sin(ky)
      Delta_{x,x+1}     = +Delta,  Delta_{x+1,x} = -Delta
    Satisfies exact PHS: Xi H_BdG(ky) Xi^-1 = -H_BdG(-ky), Xi = tau_x K, Xi^2 = +1.
    """
    h_pos = hofstadter_normal(ky, phi, mu, Lx, periodic=periodic)
    h_neg = hofstadter_normal(-ky, phi, mu, Lx, periodic=periodic)

    D = np.zeros((Lx, Lx), dtype=np.complex128)
    if delta != 0.0:
        for x in range(Lx):
            D[x, x] = 2j * delta * math.sin(ky)
        for x in range(Lx - 1):
            D[x, x + 1] = delta
            D[x + 1, x] = -delta
        if periodic:
            D[Lx - 1, 0] = delta
            D[0, Lx - 1] = -delta

    H = np.zeros((2 * Lx, 2 * Lx), dtype=np.complex128)
    H[:Lx, :Lx] = h_pos
    H[:Lx, Lx:] = D
    H[Lx:, :Lx] = D.conj().T
    H[Lx:, Lx:] = -h_neg.conj()
    return H


def verify_phs(phi, mu, Lx, delta):
    """Check exact particle-hole symmetry ||tau_x H(ky)^* tau_x + H(-ky)|| across k_y."""
    tau_x = np.block([[np.zeros((Lx, Lx)), np.eye(Lx)], [np.eye(Lx), np.zeros((Lx, Lx))]])
    max_err = 0.0
    for ky in (0.0, 0.37, 1.23, math.pi, 4.91):
        Hp = bdg_hofstadter_hamiltonian(ky, phi, mu, Lx, delta=delta, periodic=False)
        Hm = bdg_hofstadter_hamiltonian(-ky, phi, mu, Lx, delta=delta, periodic=False)
        err = np.linalg.norm(tau_x @ Hp.conj() @ tau_x + Hm)
        max_err = max(max_err, float(err))
    return max_err


def pfaffian_sign_skew(A):
    """
    Exact sign of the Pfaffian of a real skew-symmetric 2N x 2N matrix A
    via Parlett-Reid skew-symmetric Gaussian elimination with partial pivoting
    (computed strictly from the matrix entries, never hard-coded).
    """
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


def spectral_z2_pfaffian(phi, mu, delta, Lx_bulk=40):
    """
    Compute the 1D Kitaev Z2 Pfaffian invariant at PH-invariant momenta k_y = 0, pi
    normalized against the atomic trivial vacuum limit (mu_vac = -100):
      nu_1D(ky) = sgn(Pf(A(ky))) * sgn(Pf(A_vac))  in {+1 (trivial), -1 (topological)}
    where A(ky) = -i U_M H_BdG(ky) U_M^+ is real skew-symmetric in the Majorana basis.
    """
    I = np.eye(Lx_bulk, dtype=np.complex128)
    U_M = (1.0 / math.sqrt(2.0)) * np.block([[I, I], [1j * I, -1j * I]])

    def pf_at(ky, mu_val, d_val):
        H = bdg_hofstadter_hamiltonian(ky, phi, mu_val, Lx_bulk, delta=d_val, periodic=True)
        A_c = -1j * (U_M @ H @ U_M.conj().T)
        assert np.max(np.abs(A_c.imag)) < 1e-12
        A = 0.5 * (A_c.real - A_c.real.T)
        return pfaffian_sign_skew(A)

    pf_vac = pf_at(0.0, -100.0, 0.0)
    nu_0 = pf_at(0.0, mu, delta) * pf_vac
    nu_pi = pf_at(math.pi, mu, delta) * pf_vac
    return nu_0, nu_pi


def analyze_zero_modes(phi, mu, Lx, delta):
    """Search for E = 0 Majorana edge modes at PH-invariant momenta k_y = 0 and k_y = pi."""
    tau_x = np.block([[np.zeros((Lx, Lx)), np.eye(Lx)], [np.eye(Lx), np.zeros((Lx, Lx))]])
    edge_w = max(8, int(round(1.0 / phi)) * 2)
    results = {}

    for label, ky in (("0", 0.0), ("pi", math.pi)):
        H = bdg_hofstadter_hamiltonian(ky, phi, mu, Lx, delta=delta, periodic=False)
        evals, evecs = np.linalg.eigh(H)
        # Exact BdG particle-hole spectrum has 2*Lx eigenvalues symmetric around 0:
        # indices Lx-1 and Lx are the (-E0, +E0) lowest pair; Lx+1 is the first excited state.
        i0 = Lx
        E0 = abs(float(evals[i0]))
        E_next = abs(float(evals[i0 + 1]))

        v_p = evecs[:, i0]
        v_m = evecs[:, i0 - 1]
        sub = np.column_stack([v_p, v_m])
        P_L = np.zeros((2 * Lx, 2 * Lx))
        P_L[:edge_w, :edge_w] = np.eye(edge_w)
        P_L[Lx:Lx + edge_w, Lx:Lx + edge_w] = np.eye(edge_w)
        _, wL_vecs = np.linalg.eigh(sub.conj().T @ P_L @ sub)
        psi_L = sub @ wL_vecs[:, 1]
        psi_R = sub @ wL_vecs[:, 0]

        def edge_weights(psi):
            p = np.abs(psi[:Lx]) ** 2 + np.abs(psi[Lx:]) ** 2
            return float(np.sum(p[:edge_w])), float(np.sum(p[-edge_w:]))

        wL_L, _ = edge_weights(psi_L)
        _, wR_R = edge_weights(psi_R)
        maj_L = abs(np.vdot(psi_L, tau_x @ psi_L.conj()))
        maj_R = abs(np.vdot(psi_R, tau_x @ psi_R.conj()))

        results[label] = {
            "E0": E0,
            "E_next": E_next,
            "W_L_on_L": wL_L,
            "W_R_on_R": wR_R,
            "maj_L": float(maj_L),
            "maj_R": float(maj_R),
            "evals": evals,
        }
    return results


def thermal_kms_robustness(E0, E_next, betas=(0.5, 1.0, 2.0, 4.0, 8.0, 16.0)):
    """
    Evaluate KMS Fermi-Dirac thermal occupation at finite beta (including beta_c = 2.0):
      - Majorana zero mode occupation f_FD(E0, beta) (exact 0.5 at E0 = 0)
      - Lowest excited bulk/edge excitation occupation f_FD(E_next, beta)
      - Spectral isolation ratio = f_FD(E_next, beta) / f_FD(E0, beta)
      - Single-mode Majorana thermal entropy S_0(beta) (exact ln 2 at E0 = 0)
    """
    rows = []
    for beta in betas:
        f0 = 1.0 / (math.exp(min(beta * E0, 500.0)) + 1.0)
        f1 = 1.0 / (math.exp(min(beta * E_next, 500.0)) + 1.0)
        p = min(max(f0, 1e-15), 1.0 - 1e-15)
        S0 = -(p * math.log(p) + (1.0 - p) * math.log(1.0 - p))
        rows.append((beta, f0, f1, f1 / f0, S0))
    return rows


def main():
    print("=" * 84)
    print("EXPERIMENT 16 (BRIDGE E1): CLASS D PARTICLE-HOLE SYMMETRY ON HOFSTADTER CYLINDER")
    print("Majorana Zero Mode Search, Spectral Z2 Pfaffian, Finite-Size & KMS Thermal Tests")
    print("Zero Free Parameters: t_x = t_y = 1, canonical p-wave Delta = 1 (control Delta = 0)")
    print("=" * 84)

    configs = [
        ("Control (Delta=0, Phi=1/4, mu=-1.85)", 1.0 / 4.0, -1.85, 0.0),
        ("Class D (Delta=1, Phi=1/4, mu=-1.85)", 1.0 / 4.0, -1.85, 1.0),
        ("Class D (Delta=1, Phi=1/8, mu=-2.65)", 1.0 / 8.0, -2.65, 1.0),
    ]

    scaling_data = {}
    spec_data = {}

    for name, phi, mu, delta in configs:
        print(f"\n--- {name} ---")
        phs_err = verify_phs(phi, mu, 40, delta)
        print(f"  [a] Exact PHS error ||Xi H(ky) Xi^-1 + H(-ky)|| = {phs_err:.2e}")

        nu0, nupi = spectral_z2_pfaffian(phi, mu, delta, Lx_bulk=40)
        st0 = "TOPOLOGICAL" if nu0 == -1 else "TRIVIAL"
        stpi = "TOPOLOGICAL" if nupi == -1 else "TRIVIAL"
        print(f"  [c] Spectral 1D Z2 Pfaffian: nu_1D(0) = {nu0:+d} [{st0}], nu_1D(pi) = {nupi:+d} [{stpi}]")

        zm = analyze_zero_modes(phi, mu, Lx=80, delta=delta)
        for lbl in ("0", "pi"):
            r = zm[lbl]
            print(
                f"  [1] k_y = {lbl:>2s} (L_x=80): E0 = {r['E0']:.3e}, E_next = {r['E_next']:.4f}, "
                f"W_L = {r['W_L_on_L']:.6f}, W_R = {r['W_R_on_R']:.6f}, "
                f"|<psi_L|Xi|psi_L>| = {r['maj_L']:.6f}, |<psi_R|Xi|psi_R>| = {r['maj_R']:.6f}"
            )

        best_lbl = "0" if zm["0"]["E0"] <= zm["pi"]["E0"] else "pi"
        print(f"  [b] Finite-size scaling at k_y = {best_lbl} across L_x = 20, 40, 60, 80, 120:")
        L_list = [20, 40, 60, 80, 120]
        E0_list = []
        for Lx in L_list:
            rL = analyze_zero_modes(phi, mu, Lx=Lx, delta=delta)[best_lbl]
            E0_list.append(rL["E0"])
            print(
                f"      L_x = {Lx:3d}: E0 = {rL['E0']:.3e}, E_next = {rL['E_next']:.4f}, "
                f"W_L = {rL['W_L_on_L']:.6f}, W_R = {rL['W_R_on_R']:.6f}"
            )
        scaling_data[name] = (L_list, E0_list, best_lbl)

        E0_t, E_next_t = zm[best_lbl]["E0"], zm[best_lbl]["E_next"]
        t_rows = thermal_kms_robustness(E0_t, E_next_t)
        print(f"  [d] KMS Thermal Robustness at k_y = {best_lbl} (E0 = {E0_t:.3e}, E_next = {E_next_t:.4f}, beta_c = 2.0):")
        for beta, f0, f1, ratio, S0 in t_rows:
            tag = " <-- beta_c" if abs(beta - 2.0) < 1e-9 else ""
            print(
                f"      beta = {beta:4.1f}: f_FD(E0) = {f0:.6f}, f_FD(E_next) = {f1:.6f}, "
                f"ratio = {ratio:.4f}, S0 = {S0:.6f} (ln2={math.log(2):.6f}){tag}"
            )

        if delta == 1.0 and abs(phi - 0.25) < 1e-9:
            kys = np.linspace(-math.pi, math.pi, 161)
            Lx_p = 40
            edge_w = 8
            all_E = np.zeros((len(kys), 2 * Lx_p))
            w_edge = np.zeros((len(kys), 2 * Lx_p))
            for i, ky in enumerate(kys):
                H = bdg_hofstadter_hamiltonian(ky, phi, mu, Lx_p, delta=delta, periodic=False)
                ev, ec = np.linalg.eigh(H)
                all_E[i] = ev
                p = np.abs(ec[:Lx_p, :]) ** 2 + np.abs(ec[Lx_p:, :]) ** 2
                w_edge[i] = np.sum(p[:edge_w, :], axis=0) + np.sum(p[-edge_w:, :], axis=0)
            spec_data["main"] = (kys / math.pi, all_E, w_edge, t_rows)

    fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.8), dpi=160)

    kys_pi, all_E, w_edge, t_rows = spec_data["main"]
    K_grid = np.repeat(kys_pi[:, None], all_E.shape[1], axis=1)
    bulk_m = w_edge <= 0.70
    edge_m = w_edge > 0.70
    axes[0].scatter(K_grid[bulk_m], all_E[bulk_m], s=1.2, c="#7c8798", alpha=0.45, label="Bulk BdG bands", rasterized=True)
    axes[0].scatter(K_grid[edge_m], all_E[edge_m], s=6.5, c="#d62728", alpha=0.95, label="Majorana edge modes")
    axes[0].axhline(0.0, color="#2ca02c", linestyle="--", linewidth=1.1, label="E = 0 (Majorana zero mode)")
    axes[0].set_title(r"Class D Hofstadter-BdG ($\Phi = 1/4, \Delta = 1$)", fontsize=10.5, fontweight="bold")
    axes[0].set_xlabel(r"$k_y / \pi$")
    axes[0].set_ylabel("BdG Quasiparticle Energy $E$")
    axes[0].set_xlim(-1.0, 1.0)
    axes[0].set_ylim(-2.5, 2.5)
    axes[0].grid(True, alpha=0.22)
    axes[0].legend(loc="upper right", fontsize=8.0)

    for name, color, marker in (
        ("Class D (Delta=1, Phi=1/4, mu=-1.85)", "#d62728", "o"),
        ("Class D (Delta=1, Phi=1/8, mu=-2.65)", "#1f77b4", "s"),
        ("Control (Delta=0, Phi=1/4, mu=-1.85)", "#7c8798", "^"),
    ):
        Ls, E0s, _ = scaling_data[name]
        E0_plot = [max(e, 1e-16) for e in E0s]
        axes[1].semilogy(Ls, E0_plot, color=color, marker=marker, linewidth=1.8, label=name)
    axes[1].set_title("Finite-Size Stability of $|E_0(L_x)|$", fontsize=10.5, fontweight="bold")
    axes[1].set_xlabel("Cylinder width $L_x$")
    axes[1].set_ylabel("Lowest energy $|E_0|$ (log scale)")
    axes[1].grid(True, alpha=0.22)
    axes[1].legend(loc="best", fontsize=7.8)

    betas_p = [r[0] for r in t_rows]
    f0_p = [r[1] for r in t_rows]
    f1_p = [r[2] for r in t_rows]
    axes[2].plot(betas_p, f0_p, "o-", color="#d62728", linewidth=2.0, label=r"Majorana $f_{FD}(E_0, \beta) = 1/2$")
    axes[2].plot(betas_p, f1_p, "s-", color="#1f77b4", linewidth=2.0, label=r"Bulk gap edge $f_{FD}(E_{next}, \beta)$")
    axes[2].axvline(2.0, color="#2ca02c", linestyle="--", linewidth=1.3, label=r"$\beta_c = 2.0$")
    axes[2].set_title(r"KMS Thermal Occupation ($\Phi = 1/4, \Delta = 1$)", fontsize=10.5, fontweight="bold")
    axes[2].set_xlabel(r"Inverse temperature $\beta$")
    axes[2].set_ylabel(r"Thermal occupation $f_{FD}(E, \beta)$")
    axes[2].set_ylim(-0.02, 0.62)
    axes[2].grid(True, alpha=0.22)
    axes[2].legend(loc="upper right", fontsize=8.0)

    plt.tight_layout()
    out_png = Path(__file__).resolve().parent / "bridge_e1_phs_majorana.png"
    plt.savefig(out_png, dpi=160)
    print(f"\nSaved Bridge E1 plot to {out_png}")


if __name__ == "__main__":
    main()
