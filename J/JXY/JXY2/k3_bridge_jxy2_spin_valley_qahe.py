#!/usr/bin/env python3
"""
Bridge JXY2 (Zero Free Parameters, B_ext = 0):
Two-Valley Spin-Valley Polarization, Spontaneous Time-Reversal Breaking and Net Observable QAHE
in Realistic TBG / hBN via Screened Coulomb Hartree-Fock in the 8 Isolated Flat Bands.

Reused realistic model and fixed baseline from Bridge JX1 / Bridge JXY1 (zero parameter fitting):
  - Graphene lattice constant:    a_0 = 2.46 A
  - Dirac velocity parameter:     hbar * v_F = 5.944 eV * A
  - AB interlayer tunneling:      w_1 = 110 meV
  - Relaxed corrugation ratio:    kappa = w_0 / w_1 = 0.75
  - Realistic magic angle:        theta_1 = 1.07647 deg
  - hBN sublattice mass:          Delta_hBN = 15 meV (single-sided top-layer hBN, mode "top")
  - Plane-wave cutoff:            N_shell = 6
  - External magnetic field:      B_ext = 0 T
Dual-gate screened Coulomb interaction in hBN (standard literature form, no fitted scale):
  - V(q) = (e^2 / (2 eps_0 eps_r q)) * tanh(q d_g),  d_g = 40 nm (gate distance)
  - smooth q -> 0 limit:          V(0) = e^2 d_g / (2 eps_0 eps_r)
  - primary point eps_r = 10.0 (hBN), clean scan eps_r in [4.0, 15.0]

Implemented blocks:
  [1] Two-valley K + K' (4 flavors: spin up/down x valley K/K') non-interacting (V = 0) control.
      H_K'(k) = H_K(-k)* by exact time reversal T. Checks C_-(K) = -1, C_+(K) = +1,
      C_-(K') = +1, C_+(K') = -1, hence C_total = C(K) + C(K') = 0 and net sigma_xy = 0
      at equal valley occupation (Valley Hall Insulator, not net QAHE).
  [2] Self-consistent Hartree-Fock in the 8 isolated flat bands (2 valleys x 2 spins x 2 flat bands)
      at nu = +3 (7 of 8 states filled per moire cell) and nu = +1 (5 of 8 filled), on a
      Monkhorst-Pack moire BZ mesh. Exact plane-wave form factors with reciprocal-lattice
      (umklapp) folding; Hartree and Fock measured relative to the decoupled reference
      P_0 = (1/2) I (charge neutrality). Converged from (a) a valley-symmetric, T-preserving
      start and (b) a polarized start with a tiny 1e-4 meV valley seed removed after iteration 1.
      Reports Delta E_HF = E_pol - E_sym per moire cell (honest test of spontaneous T breaking).
  [3] Net observable QAHE at B_ext = 0 from the converged HF quasiparticles: E_gap^HF, valley
      exchange splitting, spin-valley polarization P_v, orbital-moment indicator, FHS Chern
      numbers of all occupied HF bands and C_total, Kubo sigma_xy(E_F) in units of e^2/h,
      and clean scans over eps_r and (eps_r, Delta_hBN).
  [4] Two 4-panel figures: bridge_jxy2_spin_valley_qahe.png and bridge_jxy2_rainbow.png.

Stand-alone folder: imports only local copies of k3_bridge_i1_defect_configuration,
k3_bridge_jx1_real_graphene and k3_bridge_jxy1_topological_insulator in this folder.
"""

import datetime
import io
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # local helper modules in this folder

from k3_bridge_i1_defect_configuration import B1, B2, build_lattice_sites
from k3_bridge_jx1_real_graphene import (
    A_GRAPHENE_ANG,
    HVF_EV_ANG,
    W1_EV,
    GAMMA_M,
    K_M,
    M_M,
    theta_deg_to_ktheta_and_alpha,
    moire_geometry,
)
from k3_bridge_jxy1_topological_insulator import (
    build_sites_cache,
    build_tbg_hbn_hamiltonian,
    build_reciprocal_shift_maps,
    apply_shift,
    compute_fhs_berry_and_chern,
)

# ======================================================================================
# FIXED BENCHMARK PARAMETERS FROM BRIDGE JX1 / JXY1 (ZERO FITTING, B_ext = 0)
# ======================================================================================
THETA_BENCH_DEG = 1.07647
KAPPA_BENCH = 0.75
DELTA_BENCH_MEV = 15.0
N_SHELL = 6
B_EXT_T = 0.0
HBN_MODE = "top"

# Dual-gate screened Coulomb interaction (hBN), fixed literature constants
EPS_R_BENCH = 10.0                      # primary dielectric constant (hBN)
EPS_R_SCAN = (4.0, 6.0, 8.0, 10.0, 12.0, 15.0)
D_GATE_ANG = 400.0                      # gate distance d_g = 40 nm
E2_OVER_4PI_EPS0_MEV_ANG = 14399.6448    # e^2 / (4 pi eps_0) in meV * A

# HF mesh and iteration controls (numerical settings, not physical fit parameters)
N_GRID_HF = 6                           # 6x6 Monkhorst-Pack moire BZ mesh (multiple of 3: hits K_m, K_m')
N_GRID_SCAN = 6
G_SHELL = 1                             # reciprocal vectors G = m B1 + n B2 with |m|,|n|,|m+n| <= 1 (7 vectors)
SEED_MEV = 1.0e-4                       # tiny valley seed, removed after iteration 1
MAX_ITER = 400
TOL_DENSITY = 1.0e-8
LINEAR_MIX = 0.3                        # 0.5 makes the constrained symmetric nu = +3 iteration oscillate
DIIS_SIZE = 6
FILLINGS = (+3, +1)

# Spin-valley flavor layout in the 8-dimensional flat-band space:
# orbital a = 4 * valley + 2 * spin + band, valley 0 = K, 1 = K'; spin 0 = up, 1 = down; band 0 = '-', 1 = '+'
N_ORB = 8
FLAVOR_NAMES = ["K up", "K down", "K' up", "K' down"]

OUT_DIR = os.path.dirname(os.path.abspath(__file__))  # outputs go next to this script
LOG_PATH = os.path.join(OUT_DIR, "bridge_jxy2_run.txt")
PNG_MAIN_PATH = os.path.join(OUT_DIR, "bridge_jxy2_spin_valley_qahe.png")
PNG_RAINBOW_PATH = os.path.join(OUT_DIR, "bridge_jxy2_rainbow.png")


def flavor_of(a):
    return a // 2


def valley_of(a):
    return a // 4


def band_of(a):
    return a % 2


VALLEY_OF_ORB = np.array([valley_of(a) for a in range(N_ORB)])
FLAVOR_OF_ORB = np.array([flavor_of(a) for a in range(N_ORB)])


# ======================================================================================
# GEOMETRY, COULOMB INTERACTION, RECIPROCAL SHIFTS
# ======================================================================================
def reciprocal_vectors_g_list(g_shell=G_SHELL):
    out = []
    for m in range(-g_shell, g_shell + 1):
        for n in range(-g_shell, g_shell + 1):
            if abs(m + n) <= g_shell:
                out.append((m, n))
    return out


def build_arbitrary_shift_map(sites, idx_map, dm, dn):
    """Embedding map for e^{i G r} with G = dm B1 + dn B2 on the 4N plane-wave basis."""
    N = len(sites)
    smap = np.full(4 * N, -1, dtype=int)
    for idx, (m, n, _) in enumerate(sites):
        j = idx_map.get((m + dm, n + dn))
        if j is not None:
            for blk in range(4):
                smap[blk * N + idx] = blk * N + j
    return smap


def shift_columns(U, smap):
    """(e^{i G r} U): component t of the result is U[s] where s is shifted to t, i.e. result[t] = U[s(t)]."""
    W = np.zeros_like(U)
    mask = smap >= 0
    W[mask] = U[smap[mask]]
    return W


def coulomb_v_mev_ang2(q_inv_ang, eps_r, d_g_ang=D_GATE_ANG):
    """
    Dual-gate screened 2D Coulomb V(q) = (e^2 / (2 eps_0 eps_r q)) tanh(q d_g)
    = 2 pi (e^2 / 4 pi eps_0) tanh(q d_g) / (eps_r q), in meV * A^2, with V(0) = e^2 d_g / (2 eps_0 eps_r).
    q_inv_ang may be an array (physical inverse Angstrom).
    """
    q = np.asarray(q_inv_ang, dtype=np.float64)
    pref = 2.0 * math.pi * E2_OVER_4PI_EPS0_MEV_ANG / eps_r
    out = np.empty_like(q)
    small = q * d_g_ang < 1.0e-8
    qs = q[small] * d_g_ang
    out[small] = pref * d_g_ang * (1.0 - qs ** 2 / 3.0)
    out[~small] = pref * np.tanh(q[~small] * d_g_ang) / q[~small]
    return out if out.ndim else float(out)


def geometry_constants(theta_deg=THETA_BENCH_DEG):
    k_theta, _, _ = theta_deg_to_ktheta_and_alpha(theta_deg)
    L_m_nm, A_m_nm2, _ = moire_geometry(theta_deg)
    A_m_ang2 = A_m_nm2 * 100.0
    return {"k_theta": k_theta, "A_m_ang2": A_m_ang2, "L_m_nm": L_m_nm}


# ======================================================================================
# NON-INTERACTING TWO-VALLEY FLAT-BAND DATA ON THE MONKHORST-PACK MESH
# ======================================================================================
def mp_mesh(n_grid):
    return [(i, j) for i in range(n_grid) for j in range(n_grid)]


def k_of(i, j, n_grid):
    return (i / n_grid) * B1 + (j / n_grid) * B2


def minus_index(i, j, n_grid):
    return ((-i) % n_grid, (-j) % n_grid)


def solve_valley_k(k_vec, delta_hbn_mev, cache):
    """Valley K: H_K(k) = H_BM(k) + Delta_hBN sigma_z (top layer). Returns (flat energies, flat vectors 4N x 2, all ev)."""
    N = len(cache[0])
    mid = 2 * N
    H = build_tbg_hbn_hamiltonian(k_vec, THETA_BENCH_DEG, KAPPA_BENCH, delta_hbn_mev, cache, mode=HBN_MODE)
    ev, evec = np.linalg.eigh(H)
    return ev[mid - 1 : mid + 1].copy(), evec[:, mid - 1 : mid + 1].copy(), ev


def solve_valley_kp(k_vec, delta_hbn_mev, cache):
    """
    Valley K' by exact time reversal: H_K'(k) = [H_K(-k)]*, evaluated at the unshifted momentum -k
    (no BZ folding), so the plane-wave coefficients stay in one consistent embedding for every mesh point.
    Returns (flat energies, flat vectors 4N x 2, all ev).
    """
    N = len(cache[0])
    mid = 2 * N
    H = build_tbg_hbn_hamiltonian(-np.asarray(k_vec, dtype=np.float64), THETA_BENCH_DEG, KAPPA_BENCH, delta_hbn_mev, cache, mode=HBN_MODE)
    ev, evec = np.linalg.eigh(np.conj(H))
    return ev[mid - 1 : mid + 1].copy(), evec[:, mid - 1 : mid + 1].copy(), ev


def build_noninteracting_data(delta_hbn_mev, cache, n_grid):
    """Diagonalize both valleys on the n_grid x n_grid mesh; valley K' from H_K'(k) = H_K(-k)*."""
    N = len(cache[0])
    dim = 4 * N
    e0 = np.zeros((n_grid, n_grid, N_ORB))
    U = np.zeros((n_grid, n_grid, N_ORB, dim), dtype=np.complex128)  # plane-wave components per flat orbital
    remote = {"lo_K": np.zeros((n_grid, n_grid)), "hi_K": np.zeros((n_grid, n_grid))}
    mid = 2 * N
    for (i, j) in mp_mesh(n_grid):
        kv = k_of(i, j, n_grid)
        efK, vfK, evK = solve_valley_k(kv, delta_hbn_mev, cache)
        efP, vfP, _ = solve_valley_kp(kv, delta_hbn_mev, cache)
        remote["lo_K"][i, j] = evK[mid - 2]
        remote["hi_K"][i, j] = evK[mid + 1]
        for s in range(2):
            for b in range(2):
                aK = 2 * s + b
                aP = 4 + 2 * s + b
                e0[i, j, aK] = efK[b]
                e0[i, j, aP] = efP[b]
                U[i, j, aK] = vfK[:, b]
                U[i, j, aP] = vfP[:, b]
    return {"e0": e0, "U": U, "remote": remote, "n_grid": n_grid, "delta_hbn_mev": delta_hbn_mev}


def chern_of_states(states_grid, shift_b1, shift_b2):
    om, c = compute_fhs_berry_and_chern(states_grid, shift_b1, shift_b2)
    return om, c


def folded_kp_states(delta_hbn_mev, cache, n_grid):
    """
    Valley K' states in the folded periodic convention used by the JXY1 FHS routine:
    u_K'(k) = [u_K(-k)]* with -k represented by its folded mesh representative (-k + G).
    The re-indexing k -> -k is inversion, det = +1 in 2D (orientation preserving); complex conjugation
    flips the Chern sign, so C(K') = -C(K). Used only for the non-interacting K' Chern control.
    """
    N = len(cache[0])
    st = np.zeros((n_grid, n_grid, 2, 4 * N), dtype=np.complex128)
    for (i, j) in mp_mesh(n_grid):
        im, jm = minus_index(i, j, n_grid)
        _, vf, _ = solve_valley_k(k_of(im, jm, n_grid), delta_hbn_mev, cache)
        for b in range(2):
            st[i, j, b] = vf[:, b].conj()
    return st


def noninteracting_valley_cherns(data, cache):
    sites, idx_map, _ = cache
    n = data["n_grid"]
    sb1, sb2 = build_reciprocal_shift_maps(sites, idx_map)
    kp = folded_kp_states(data["delta_hbn_mev"], cache, n)
    out = {}
    for b, bname in ((0, "minus"), (1, "plus")):
        om, c = chern_of_states(data["U"][:, :, b, :], sb1, sb2)
        out[f"C_{bname}_K"] = c
        out[f"omega_{bname}_K"] = om
        om, c = chern_of_states(kp[:, :, b, :], sb1, sb2)
        out[f"C_{bname}_Kp"] = c
        out[f"omega_{bname}_Kp"] = om
    return out


# ======================================================================================
# FORM FACTORS
# ======================================================================================
def build_form_factors(data, cache, g_list):
    """
    Lambda[p, G][a, b] = <u_a(k_p) | e^{i G_tot r} | u_b(k_q)> for the density transfer,
    stored for Hartree (same k, G != 0) and Fock (all pairs p, q, all G in g_list).
    Only intra-valley elements are non-zero (valley-U(1) conserving Coulomb, large-|K-K'| scattering neglected).
    Returns dict with 'hartree' (nG, nk, nk, 8, 8) and 'fock' (npair ...).
    """
    sites, idx_map, _ = cache
    n = data["n_grid"]
    U = data["U"]
    smaps = {G: build_arbitrary_shift_map(sites, idx_map, G[0], G[1]) for G in g_list}

    hartree = np.zeros((len(g_list), n, n, N_ORB, N_ORB), dtype=np.complex128)
    for ig, G in enumerate(g_list):
        if G == (0, 0):
            continue
        for (i, j) in mp_mesh(n):
            Uk = U[i, j].T  # dim x 8
            W = shift_columns(Uk, smaps[G])
            lam = Uk.conj().T @ W  # <a| e^{iGr} |b>
            hartree[ig, i, j] = mask_valley(lam)

    # Fock: for pair (p, q) the exchange transfer is Q = k_p - k_q + G.
    # Plane-wave matching: <k_p| e^{-i Q r} |k_q> shifts components of k_q by -(k_p - k_q + G) in reciprocal units,
    # and k_p - k_q is a mesh vector, so we fold: write k_p - k_q = mesh part; the integer part is zero because both
    # mesh points are in [0, 1). The operator e^{-iQ r} moves coefficient of site s to site s - G_int.
    npair = n * n
    fock_lam = np.zeros((npair, npair, len(g_list), N_ORB, N_ORB), dtype=np.complex128)
    fock_q = np.zeros((npair, npair, len(g_list), 2))
    mesh = mp_mesh(n)
    # shift maps for -G (moving by -G): build lazily
    neg_maps = {}

    def get_neg_map(dm, dn):
        key = (dm, dn)
        if key not in neg_maps:
            neg_maps[key] = build_arbitrary_shift_map(sites, idx_map, -dm, -dn)
        return neg_maps[key]

    for ip, (i, j) in enumerate(mesh):
        Up = U[i, j].T
        for iq, (ii, jj) in enumerate(mesh):
            Uq = U[ii, jj].T
            for ig, G in enumerate(g_list):
                # integer reciprocal shift: none beyond G, since fractional difference is encoded in the states themselves
                smap = get_neg_map(G[0], G[1])
                W = shift_columns(Uq, smap)
                lam = Up.conj().T @ W
                fock_lam[ip, iq, ig] = mask_valley(lam)
                frac = np.array([(i - ii) / n, (j - jj) / n])
                fock_q[ip, iq, ig] = frac + np.array([G[0], G[1]], dtype=np.float64)
    return {"hartree": hartree, "fock_lam": fock_lam, "fock_q": fock_q, "g_list": g_list, "smaps": smaps}


SPIN_OF_ORB = np.array([(a // 2) % 2 for a in range(N_ORB)])


def mask_valley(lam):
    """
    Keep only intra-valley AND intra-spin form factors. The Coulomb density operator is diagonal in spin
    (no spin flips) and, within the flat-band subspace, the two spins of one valley carry identical
    plane-wave Bloch states, so the plane-wave overlap alone would give spurious <up| e^{iGr} |down> = O(1)
    matrix elements; those are forbidden by spin orthogonality and must be masked out.
    """
    m = (VALLEY_OF_ORB[:, None] == VALLEY_OF_ORB[None, :]) & (SPIN_OF_ORB[:, None] == SPIN_OF_ORB[None, :])
    return lam * m


def physical_q_inv_ang(frac_vec, k_theta):
    v = frac_vec[0] * B1 + frac_vec[1] * B2
    return float(np.linalg.norm(v)) * k_theta


# ======================================================================================
# HARTREE-FOCK MEAN FIELD
# ======================================================================================
def interaction_tensors(ff, geom, eps_r):
    """Precompute V values (in meV) divided by A_m for Hartree G != 0 and for all Fock transfers."""
    A_m = geom["A_m_ang2"]
    kth = geom["k_theta"]
    g_list = ff["g_list"]
    v_h = np.zeros(len(g_list))
    for ig, G in enumerate(g_list):
        if G == (0, 0):
            continue
        q = physical_q_inv_ang(np.array(G, dtype=float), kth)
        v_h[ig] = float(coulomb_v_mev_ang2(q, eps_r)) / A_m
    fq = ff["fock_q"]
    shp = fq.shape[:-1]
    qabs = np.zeros(shp)
    flat = fq.reshape(-1, 2)
    for idx in range(flat.shape[0]):
        qabs.reshape(-1)[idx] = physical_q_inv_ang(flat[idx], kth)
    v_f = coulomb_v_mev_ang2(qabs, eps_r) / A_m
    return v_h, v_f


def mean_field(P, ff, v_h, v_f):
    """
    Hartree + Fock self-energy Sigma[P] (nk, nk, 8, 8) from delta P = P - P_0, P_0 = (1/2) I.
    Returns (Sigma, E_int_per_cell) with E_int = (1 / 2 Nk) sum_k Tr[deltaP Sigma].
    """
    n = P.shape[0]
    Nk = n * n
    dP = P - 0.5 * np.eye(N_ORB)[None, None]
    g_list = ff["g_list"]
    hart = ff["hartree"]

    # Hartree densities rho_G = (1/Nk) sum_k Tr[Lambda_G(k) deltaP(k)]
    rho = np.zeros(len(g_list), dtype=np.complex128)
    for ig, G in enumerate(g_list):
        if G == (0, 0):
            continue
        rho[ig] = np.einsum("ijab,ijba->", hart[ig], dP) / Nk
    g_index = {G: ig for ig, G in enumerate(g_list)}
    SigH = np.zeros_like(P)
    for ig, G in enumerate(g_list):
        if G == (0, 0):
            continue
        mG = (-G[0], -G[1])
        if mG not in g_index:
            continue
        SigH += v_h[ig] * rho[g_index[mG]] * hart[ig]

    # Fock
    mesh = mp_mesh(n)
    SigF = np.zeros_like(P)
    flam = ff["fock_lam"]
    for ip, (i, j) in enumerate(mesh):
        acc = np.zeros((N_ORB, N_ORB), dtype=np.complex128)
        for iq, (ii, jj) in enumerate(mesh):
            dq = dP[ii, jj]
            for ig in range(len(g_list)):
                L = flam[ip, iq, ig]
                acc += v_f[ip, iq, ig] * (L @ dq @ L.conj().T)
        SigF[i, j] = -acc / Nk

    Sig = SigH + SigF
    Sig = 0.5 * (Sig + np.conj(np.transpose(Sig, (0, 1, 3, 2))))
    E_int = 0.5 * float(np.real(np.einsum("ijab,ijba->", dP, Sig))) / Nk
    return Sig, E_int


def total_energy(P, e0, E_int):
    n = P.shape[0]
    Nk = n * n
    dP = P - 0.5 * np.eye(N_ORB)[None, None]
    E_band = float(np.real(np.einsum("ija,ija->", e0, np.diagonal(dP, axis1=2, axis2=3)))) / Nk
    return E_band + E_int, E_band


def occupy_polarized(evals, evecs, n_fill_total):
    """Global Aufbau with integer occupations: fill the lowest n_fill_total quasiparticle states."""
    n = evals.shape[0]
    flat = evals.reshape(-1)
    order = np.argsort(flat, kind="stable")
    occ = np.zeros_like(flat)
    occ[order[:n_fill_total]] = 1.0
    occ = occ.reshape(evals.shape)
    P = np.einsum("ijam,ijm,ijbm->ijab", evecs, occ, evecs.conj())
    return P, occ


def occupy_symmetric(evals, evecs, n_fill_total, deg_tol=1.0e-7):
    """Global Aufbau with equal fractional occupation of exactly degenerate manifolds cut by the Fermi level."""
    flat = evals.reshape(-1)
    order = np.argsort(flat, kind="stable")
    occ_sorted = np.zeros_like(flat)
    filled = 0
    s = 0
    M = len(flat)
    while s < M and filled < n_fill_total:
        t = s + 1
        while t < M and abs(flat[order[t]] - flat[order[s]]) < deg_tol:
            t += 1
        grp = t - s
        take = min(grp, n_fill_total - filled)
        occ_sorted[s:t] = take / grp
        filled += take
        s = t
    occ = np.zeros_like(flat)
    occ[order] = occ_sorted
    occ = occ.reshape(evals.shape)
    P = np.einsum("ijam,ijm,ijbm->ijab", evecs, occ, evecs.conj())
    return P, occ


def symmetrize_tr(X, n):
    """Project an 8x8 k-dependent matrix onto the time-reversal invariant subspace: T swaps K <-> K', k -> -k, conj."""
    Y = np.zeros_like(X)
    for (i, j) in mp_mesh(n):
        im, jm = minus_index(i, j, n)
        M = X[i, j]
        Mt = np.zeros_like(M)
        # T: orbital a -> partner with valley flipped, same spin and band, complex conjugation
        perm = np.array([(a + 4) % 8 for a in range(N_ORB)])
        Mt = M.conj()[np.ix_(perm, perm)]
        # evaluated for the partner momentum: average X(k) with T X(-k) T^-1
        Mm = X[im, jm].conj()[np.ix_(perm, perm)]
        Y[i, j] = 0.5 * (M + Mm)
    # also spin-symmetrize (no spin-orbit coupling): average spin up/down
    Z = np.zeros_like(Y)
    spin_perm = []
    for a in range(N_ORB):
        v, s, b = a // 4, (a // 2) % 2, a % 2
        spin_perm.append(4 * v + 2 * (1 - s) + b)
    spin_perm = np.array(spin_perm)
    for (i, j) in mp_mesh(n):
        Z[i, j] = 0.5 * (Y[i, j] + Y[i, j][np.ix_(spin_perm, spin_perm)])
    return Z


class DIIS:
    def __init__(self, size=DIIS_SIZE):
        self.size = size
        self.P = []
        self.R = []

    def push(self, P, R):
        self.P.append(P.copy())
        self.R.append(R.copy())
        if len(self.P) > self.size:
            self.P.pop(0)
            self.R.pop(0)

    def extrapolate(self):
        m = len(self.P)
        if m < 2:
            return None
        B = np.zeros((m + 1, m + 1))
        for a in range(m):
            for b in range(m):
                B[a, b] = float(np.real(np.vdot(self.R[a], self.R[b])))
        B[:m, m] = -1.0
        B[m, :m] = -1.0
        rhs = np.zeros(m + 1)
        rhs[m] = -1.0
        try:
            c = np.linalg.solve(B + 1e-14 * np.eye(m + 1), rhs)[:m]
        except np.linalg.LinAlgError:
            return None
        out = np.zeros_like(self.P[0])
        for a in range(m):
            out += c[a] * self.P[a]
        return out


def run_hf(data, ff, v_h, v_f, nu, mode, seed_mev=SEED_MEV, max_iter=MAX_ITER, tol=TOL_DENSITY, log=None):
    """
    Self-consistent HF.
      mode = 'sym': T-preserving (valley- and spin-symmetric) constrained solution
      mode = 'pol': unrestricted solution started with a 1e-4 meV valley seed removed after iteration 1
      mode = 'svp': unrestricted solution started from spin-valley-polarized projected Slater determinants
                    (see run_hf_svp); the lowest-energy converged candidate is returned
    """
    n = data["n_grid"]
    Nk = n * n
    e0 = data["e0"]
    n_fill_per_cell = 4 + nu  # nu = +3 -> 7, nu = +1 -> 5 states of 8 per moire cell
    n_fill_total = n_fill_per_cell * Nk
    h0 = np.zeros((n, n, N_ORB, N_ORB), dtype=np.complex128)
    for a in range(N_ORB):
        h0[:, :, a, a] = e0[:, :, a]

    seed = np.zeros(N_ORB)
    if mode == "pol":
        # tiny valley seed: favors K over K'
        for a in range(N_ORB):
            seed[a] = -seed_mev if valley_of(a) == 0 else +seed_mev

    # initial density from non-interacting (plus seed for polarized start)
    ev0 = np.zeros((n, n, N_ORB))
    evec0 = np.zeros((n, n, N_ORB, N_ORB), dtype=np.complex128)
    for (i, j) in mp_mesh(n):
        h = h0[i, j].copy()
        if mode in ("pol", "svp"):
            h[np.arange(N_ORB), np.arange(N_ORB)] += seed
        w, v = np.linalg.eigh(h)
        ev0[i, j] = w
        evec0[i, j] = v
    if mode == "sym":
        P, _ = occupy_symmetric(ev0, evec0, n_fill_total)
    else:
        P, _ = occupy_polarized(ev0, evec0, n_fill_total)

    diis = DIIS()
    hist = []
    converged = False
    it_done = 0
    for it in range(1, max_iter + 1):
        Sig, E_int = mean_field(P, ff, v_h, v_f)
        H = h0 + Sig
        if mode in ("pol", "svp") and it == 1:
            for a in range(N_ORB):
                H[:, :, a, a] += seed[a]
        if mode == "sym":
            H = symmetrize_tr(H, n)
        evals = np.zeros((n, n, N_ORB))
        evecs = np.zeros((n, n, N_ORB, N_ORB), dtype=np.complex128)
        for (i, j) in mp_mesh(n):
            w, v = np.linalg.eigh(0.5 * (H[i, j] + H[i, j].conj().T))
            evals[i, j] = w
            evecs[i, j] = v
        if mode == "sym":
            P_out, occ = occupy_symmetric(evals, evecs, n_fill_total)
            P_out = symmetrize_tr(P_out, n)
        else:
            P_out, occ = occupy_polarized(evals, evecs, n_fill_total)
        R = P_out - P
        err = float(np.max(np.abs(R)))
        E_tot, E_band = total_energy(P_out, e0, E_int)
        hist.append({"iter": it, "err": err, "E": E_tot})
        it_done = it
        if err < tol:
            P = P_out
            converged = True
            break
        diis.push(P_out, R)
        P_next = diis.extrapolate() if it >= 3 else None
        if P_next is None:
            P_next = (1.0 - LINEAR_MIX) * P + LINEAR_MIX * P_out
        if mode == "sym":
            P_next = symmetrize_tr(P_next, n)
        P = P_next

    # final consistent quasiparticle spectrum from the converged density
    Sig, E_int = mean_field(P, ff, v_h, v_f)
    H = h0 + Sig
    if mode == "sym":
        H = symmetrize_tr(H, n)
    evals = np.zeros((n, n, N_ORB))
    evecs = np.zeros((n, n, N_ORB, N_ORB), dtype=np.complex128)
    for (i, j) in mp_mesh(n):
        w, v = np.linalg.eigh(0.5 * (H[i, j] + H[i, j].conj().T))
        evals[i, j] = w
        evecs[i, j] = v
    if mode == "sym":
        P_f, occ = occupy_symmetric(evals, evecs, n_fill_total)
    else:
        P_f, occ = occupy_polarized(evals, evecs, n_fill_total)
    E_tot, E_band = total_energy(P, e0, E_int)
    return {
        "mode": mode,
        "nu": nu,
        "P": P,
        "Sigma": Sig,
        "H": H,
        "evals": evals,
        "evecs": evecs,
        "occ": occ,
        "E_tot": E_tot,
        "E_band": E_band,
        "E_int": E_int,
        "converged": converged,
        "iterations": it_done,
        "history": hist,
        "n_fill_per_cell": n_fill_per_cell,
    }


# ======================================================================================
# BLOCK 1: NON-INTERACTING TWO-VALLEY CONTROL
# ======================================================================================
def block1_two_valley_control(cache, n_grid=N_GRID_HF):
    data = build_noninteracting_data(DELTA_BENCH_MEV, cache, n_grid)
    ch = noninteracting_valley_cherns(data, cache)
    n = n_grid
    # TR check: spectrum of K' at k equals spectrum of K at -k
    tr_err = 0.0
    for (i, j) in mp_mesh(n):
        efK_minus, _, _ = solve_valley_k(-k_of(i, j, n), DELTA_BENCH_MEV, cache)
        tr_err = max(tr_err, float(np.max(np.abs(data["e0"][i, j, 4:6] - efK_minus))))
    # net Kubo sigma_xy for equal valley occupation (4 flavors), relative to remote baseline
    e_list, om_list = [], []
    for v, vname in ((0, "K"), (1, "Kp")):
        for b, bname in ((0, "minus"), (1, "plus")):
            for s in range(2):
                e_list.append(data["e0"][:, :, 4 * v + 2 * s + b])
                om_list.append(ch[f"omega_{bname}_{vname}"])
    ef_grid = np.linspace(-40.0, 40.0, 801)
    sigma = kubo_sigma_from_lists(e_list, om_list, ef_grid, occ_weights=None)
    C_K = ch["C_minus_K"] + ch["C_plus_K"]
    C_Kp = ch["C_minus_Kp"] + ch["C_plus_Kp"]
    return {
        "data": data,
        "chern": ch,
        "tr_err": tr_err,
        "ef_grid": ef_grid,
        "sigma_v0": sigma,
        "C_total_lower": 2.0 * (ch["C_minus_K"] + ch["C_minus_Kp"]),
        "C_K_pair": C_K,
        "C_Kp_pair": C_Kp,
    }


def kubo_sigma_from_lists(e_list, om_list, ef_grid, occ_weights=None):
    """sigma_xy(E_F)/(e^2/h) = (1/2pi) sum bands sum_k Omega * Theta(E_F - E) (states below E_F)."""
    sigma = np.zeros(len(ef_grid))
    for ib, (e, om) in enumerate(zip(e_list, om_list)):
        ef_ = e.ravel()
        of_ = om.ravel()
        w = 1.0 if occ_weights is None else occ_weights[ib]
        for idx, ef in enumerate(ef_grid):
            sigma[idx] += w * np.sum(of_[ef_ <= ef])
    return sigma / (2.0 * math.pi)


# ======================================================================================
# BLOCK 3: OBSERVABLES OF CONVERGED HF SOLUTIONS
# ======================================================================================
def hf_plane_wave_states(sol, data):
    """
    Valley-resolved plane-wave representation of HF quasiparticle states in the direct-sum valley space:
    out[i, j, m, v, :] = sum_{a in valley v} u_a(k) c_{a m}(k). Shape (n, n, 8, 2, dim).
    """
    n = data["n_grid"]
    dim = data["U"].shape[-1]
    out = np.zeros((n, n, N_ORB, 2, dim), dtype=np.complex128)
    for (i, j) in mp_mesh(n):
        for v in range(2):
            Ub = data["U"][i, j, 4 * v : 4 * v + 4, :].T  # dim x 4
            out[i, j, :, v, :] = (Ub @ sol["evecs"][i, j][4 * v : 4 * v + 4, :]).T
    return out


def inverse_shift_map(smap):
    inv = np.full_like(smap, -1)
    for t in range(len(smap)):
        if smap[t] >= 0:
            inv[smap[t]] = t
    return inv


def compute_fhs_berry_and_chern_two_valley(states_grid, shift_b1, shift_b2):
    """
    FHS Berry curvature and Chern number for states in the valley direct sum.
    Valley K lives at momentum k: boundary crossing k -> k + B is embedded with the +B shift (as in JXY1).
    Valley K' lives at momentum -k (unfolded): the same boundary crossing means -k -> -k - B, embedded with the -B shift.
    states_grid shape (n, n, 2, dim).
    """
    n_grid = states_grid.shape[0]
    inv_b1 = inverse_shift_map(shift_b1)
    inv_b2 = inverse_shift_map(shift_b2)

    def get_state(i, j):
        v = states_grid[i % n_grid, j % n_grid].copy()
        if i >= n_grid:
            v[0] = apply_shift(v[0], shift_b1)
            v[1] = apply_shift(v[1], inv_b1)
        if j >= n_grid:
            v[0] = apply_shift(v[0], shift_b2)
            v[1] = apply_shift(v[1], inv_b2)
        return v.ravel()

    omegas = np.zeros((n_grid, n_grid), dtype=np.float64)
    for i in range(n_grid):
        for j in range(n_grid):
            u00 = get_state(i, j)
            u10 = get_state(i + 1, j)
            u11 = get_state(i + 1, j + 1)
            u01 = get_state(i, j + 1)
            ov = np.vdot(u00, u10) * np.vdot(u10, u11) * np.vdot(u11, u01) * np.vdot(u01, u00)
            omegas[i, j] = float(np.angle(ov))
    return omegas, float(np.sum(omegas) / (2.0 * math.pi))


def quasiparticle_gap(sol):
    ev = sol["evals"]
    occ = sol["occ"]
    occ_mask = occ > 0.5
    if not np.any(occ_mask) or np.all(occ_mask):
        return float("nan"), float("nan")
    e_occ_max = float(np.max(ev[occ_mask]))
    e_un_min = float(np.min(ev[~occ_mask]))
    glob = e_un_min - e_occ_max
    direct = float("nan")
    return glob, e_occ_max


def flavor_topology(sol, data, cache):
    """
    Flavor-resolved topology of a converged HF solution.
    The HF Hamiltonian is block diagonal in the 4 spin-valley flavors (valley-U(1) and spin-U(1) conserving
    Coulomb), so each flavor f has two quasiparticle bands whose eigenvectors live in the 2-dimensional
    non-interacting flat-band subspace of that flavor. Spatial states are built from ONE spin copy of the
    plane-wave Bloch states (the two spins of a valley share identical plane-wave states, so adding both
    spin copies would cancel for spin-antisymmetric combinations).
    Returns flavor band energies/occupations, non-abelian FHS Chern numbers of the occupied flavor bands,
    the occupied Berry curvature, a flavor-resolved Kubo sigma_xy(E_F), occupation per k, and gap diagnostics.
    """
    sites, idx_map, _ = cache
    n = data["n_grid"]
    Nk = n * n
    dim = data["U"].shape[-1]
    sb1, sb2 = build_reciprocal_shift_maps(sites, idx_map)
    ib1, ib2 = inverse_shift_map(sb1), inverse_shift_map(sb2)
    H = sol["H"]
    P = sol["P"]
    U = data["U"]
    f_en = np.zeros((4, 2, n, n))
    f_occ = np.zeros((4, 2, n, n))
    f_states = np.zeros((4, 2, n, n, dim), dtype=np.complex128)
    offdiag = 0.0
    for f in range(4):
        idx = [2 * f, 2 * f + 1]
        for (i, j) in mp_mesh(n):
            Hf = 0.5 * (H[i, j][np.ix_(idx, idx)] + H[i, j][np.ix_(idx, idx)].conj().T)
            w, v = np.linalg.eigh(Hf)
            Pf = P[i, j][np.ix_(idx, idx)]
            Ub = U[i, j, idx, :].T  # dim x 2
            for b in range(2):
                f_en[f, b, i, j] = w[b]
                f_occ[f, b, i, j] = float(np.real(v[:, b].conj() @ Pf @ v[:, b]))
                f_states[f, b, i, j] = Ub @ v[:, b]
        # block-diagonality check
    for a in range(N_ORB):
        for b in range(N_ORB):
            if flavor_of(a) != flavor_of(b):
                offdiag = max(offdiag, float(np.max(np.abs(H[:, :, a, b]))))

    def shifted(vec, valley, i, j):
        w = vec
        if i >= n:
            w = apply_shift(w, sb1 if valley == 0 else ib1)
        if j >= n:
            w = apply_shift(w, sb2 if valley == 0 else ib2)
        return w

    def nonabelian_fhs(frames, valley):
        """frames[i, j] = list of occupied spatial states of one flavor. Returns (curvature, Chern, min |det link|)."""
        def fr(i, j):
            base = frames[i % n][j % n]
            return np.array([shifted(x, valley, i, j) for x in base]) if len(base) else np.zeros((0, dim))
        om = np.zeros((n, n))
        mind = 1.0
        for i in range(n):
            for j in range(n):
                f00, f10, f11, f01 = fr(i, j), fr(i + 1, j), fr(i + 1, j + 1), fr(i, j + 1)
                ph = 1.0 + 0.0j
                for A, B in ((f00, f10), (f10, f11), (f11, f01), (f01, f00)):
                    M = A.conj() @ B.T
                    d = np.linalg.det(M)
                    mind = min(mind, abs(d))
                    ph *= d / abs(d) if abs(d) > 0 else 1.0
                om[i, j] = np.angle(ph)
        return om, float(np.sum(om) / (2.0 * math.pi)), mind

    occ_k = np.zeros((n, n))
    for f in range(4):
        for b in range(2):
            occ_k += (f_occ[f, b] > 0.5).astype(float)
    flavor_occ = [float(np.mean(f_occ[f, 0] + f_occ[f, 1])) for f in range(4)]

    cherns = []
    omega_occ = np.zeros((n, n))
    e_list, om_list, w_list = [], [], []
    min_link = 1.0
    all_uniform = True
    frac_occ = False
    for f in range(4):
        valley = f // 2
        occb = [f_occ[f, b] > 0.5 for b in range(2)]
        counts = [int(np.sum(occb[b])) for b in range(2)]
        uniform = all(c in (0, Nk) for c in counts)
        if np.any((f_occ[f] > 1e-6) & (f_occ[f] < 1 - 1e-6)):
            frac_occ = True
        if not uniform:
            all_uniform = False
        frames = [[[f_states[f, b, i, j] for b in range(2) if occb[b][i, j]] for j in range(n)] for i in range(n)]
        if uniform and counts[0] + counts[1] > 0:
            om, c, md = nonabelian_fhs(frames, valley)
            min_link = min(min_link, md)
        elif counts[0] + counts[1] == 0:
            om, c = np.zeros((n, n)), 0.0
        else:
            om, c = np.zeros((n, n)), float("nan")
        cherns.append(c)
        omega_occ += om
        # Kubo: curvature of each flavor band separately (abelian), weighted by its occupation
        for b in range(2):
            single = [[ [f_states[f, b, i, j]] for j in range(n)] for i in range(n)]
            omb, _, _ = nonabelian_fhs(single, valley)
            e_list.append(f_en[f, b])
            om_list.append(omb)
            w_list.append(f_occ[f, b])

    C_total = float(np.sum(cherns)) if all_uniform else float("nan")
    # gaps
    ev = sol["evals"]
    occ = sol["occ"]
    m_occ = occ > 0.5
    indirect = float(ev[~m_occ].min() - ev[m_occ].max()) if (m_occ.any() and (~m_occ).any()) else float("nan")
    nf = int(sol["n_fill_per_cell"])
    srt = np.sort(ev.reshape(-1, N_ORB), axis=1)
    uniform_gap = float(srt[:, nf].min() - srt[:, nf - 1].max())
    nok_min, nok_max = float(occ_k.min()), float(occ_k.max())
    gapped = bool(all_uniform and not frac_occ and uniform_gap > 1e-6 and nok_min == nok_max == nf)

    ef_grid = np.linspace(-60.0, 60.0, 1201)
    sigma = np.zeros(len(ef_grid))
    for e, om, w in zip(e_list, om_list, w_list):
        ef_ = e.ravel()
        of_ = om.ravel()
        wf = w.ravel()
        for ix, efv in enumerate(ef_grid):
            sigma[ix] += np.sum(wf[ef_ <= efv] * of_[ef_ <= efv])
    sigma /= 2.0 * math.pi
    plateau = float("nan")
    if gapped:
        lo = float(srt[:, nf - 1].max())
        hi = float(srt[:, nf].min())
        sel = (ef_grid > lo + 1e-9) & (ef_grid < hi - 1e-9)
        if np.any(sel):
            plateau = float(np.mean(sigma[sel]))
    return {
        "flavor_cherns": cherns,
        "flavor_occ": flavor_occ,
        "C_total": C_total,
        "omega_occ": omega_occ,
        "uniform_gap": uniform_gap,
        "indirect_gap": indirect,
        "nok_min": nok_min,
        "nok_max": nok_max,
        "gapped": gapped,
        "ef_grid": ef_grid,
        "sigma": sigma,
        "plateau": plateau,
        "min_link": min_link,
        "flavor_offdiag": offdiag,
    }


def analyze_solution(sol, data, cache):
    sites, idx_map, _ = cache
    n = data["n_grid"]
    Nk = n * n
    sb1, sb2 = build_reciprocal_shift_maps(sites, idx_map)
    psi = hf_plane_wave_states(sol, data)
    occ = sol["occ"]
    ev = sol["evals"]
    cherns = []
    omegas = []
    band_occ = []
    for m in range(N_ORB):
        om, c = compute_fhs_berry_and_chern_two_valley(psi[:, :, m, :, :], sb1, sb2)
        cherns.append(c)
        omegas.append(om)
        band_occ.append(float(np.sum(occ[:, :, m])) / Nk)
    # occupied weight per HF band (bands sorted by energy at each k)
    C_total = 0.0
    omega_occ = np.zeros((n, n))
    e_list, om_list = [], []
    for m in range(N_ORB):
        frac = band_occ[m]
        C_total += frac * cherns[m]
        omega_occ += occ[:, :, m] * omegas[m]
        e_list.append(ev[:, :, m])
        om_list.append(omegas[m])
    gap, e_occ_max = quasiparticle_gap(sol)

    P = sol["P"]
    n_K = float(np.mean([np.real(np.trace(P[i, j][:4, :4])) for (i, j) in mp_mesh(n)]))
    n_Kp = float(np.mean([np.real(np.trace(P[i, j][4:, 4:])) for (i, j) in mp_mesh(n)]))
    n_up = float(np.mean([np.real(P[i, j][0, 0] + P[i, j][1, 1] + P[i, j][4, 4] + P[i, j][5, 5]) for (i, j) in mp_mesh(n)]))
    n_dn = float(np.mean([np.real(P[i, j][2, 2] + P[i, j][3, 3] + P[i, j][6, 6] + P[i, j][7, 7]) for (i, j) in mp_mesh(n)]))
    ivc = float(np.mean([np.sum(np.abs(P[i, j][:4, 4:])) for (i, j) in mp_mesh(n)]))
    P_v = (n_K - n_Kp) / max(n_K + n_Kp, 1e-300)
    P_s = (n_up - n_dn) / max(n_up + n_dn, 1e-300)

    # valley-resolved k-map of polarization from the density matrix
    pv_map = np.zeros((n, n))
    for (i, j) in mp_mesh(n):
        a = float(np.real(np.trace(P[i, j][:4, :4])))
        b = float(np.real(np.trace(P[i, j][4:, 4:])))
        pv_map[i, j] = (a - b) / max(a + b, 1e-300)

    # valley exchange splitting: mean HF quasiparticle energy of K-dominated vs K'-dominated eigenvectors
    eK, eKp = [], []
    for (i, j) in mp_mesh(n):
        for m in range(N_ORB):
            c = sol["evecs"][i, j][:, m]
            wK = float(np.sum(np.abs(c[:4]) ** 2))
            (eK if wK >= 0.5 else eKp).append(ev[i, j, m])
    dE_valley = float(np.mean(eK) - np.mean(eKp)) if eK and eKp else float("nan")

    # orbital-moment indicator: occupied Berry-curvature imbalance (valley-weighted), dimensionless
    orb_indicator = float(np.sum(omega_occ) / (2.0 * math.pi * Nk))

    ef_grid = np.linspace(-60.0, 60.0, 1201)
    sigma = kubo_sigma_from_lists(e_list, om_list, ef_grid)
    plateau = float("nan")
    if np.isfinite(gap) and gap > 0:
        occ_mask = occ > 0.5
        lo = float(np.max(ev[occ_mask]))
        hi = float(np.min(ev[~occ_mask]))
        sel = (ef_grid > lo + 1e-9) & (ef_grid < hi - 1e-9)
        if np.any(sel):
            plateau = float(np.mean(sigma[sel]))

    ft = flavor_topology(sol, data, cache)
    cherns = ft["flavor_cherns"]
    band_occ = ft["flavor_occ"]
    C_total = ft["C_total"]
    omega_occ = ft["omega_occ"]
    gap = ft["uniform_gap"]
    ef_grid = ft["ef_grid"]
    sigma = ft["sigma"]
    plateau = ft["plateau"]
    orb_indicator = float(np.sum(omega_occ) / (2.0 * math.pi * Nk))
    return {
        "cherns": cherns,
        "band_occ": band_occ,
        "C_total": C_total,
        "omega_occ": omega_occ,
        "gap": gap,
        "indirect_gap": ft["indirect_gap"],
        "nok_min": ft["nok_min"],
        "nok_max": ft["nok_max"],
        "gapped": ft["gapped"],
        "min_link": ft["min_link"],
        "P_v": P_v,
        "P_s": P_s,
        "ivc": ivc,
        "pv_map": pv_map,
        "dE_valley": dE_valley,
        "orb_indicator": orb_indicator,
        "ef_grid": ef_grid,
        "sigma": sigma,
        "plateau": plateau,
        "n_K": n_K,
        "n_Kp": n_Kp,
    }


# ======================================================================================
# BAND PATH FOR HF QUASIPARTICLES (nearest-mesh self-energy)
# ======================================================================================
def hf_band_path(sol, data, cache, delta_hbn_mev, n_seg=18):
    pts = [GAMMA_M, K_M, M_M, GAMMA_M]
    n = data["n_grid"]
    k_list, s_list, ticks = [], [], [0.0]
    s_cur = 0.0
    for seg in range(len(pts) - 1):
        p0, p1 = pts[seg], pts[seg + 1]
        seg_len = float(np.linalg.norm(p1 - p0))
        ts = np.linspace(0.0, 1.0, n_seg + 1)
        if seg < len(pts) - 2:
            ts = ts[:-1]
        for t in ts:
            k_list.append((1.0 - t) * p0 + t * p1)
            s_list.append(s_cur + t * seg_len)
        s_cur += seg_len
        ticks.append(s_cur)
    Bmat = np.vstack([B1, B2]).T
    Sig = sol["Sigma"]
    bands = np.zeros((len(k_list), N_ORB))
    vweight = np.zeros((len(k_list), N_ORB))
    for idx, kv in enumerate(k_list):
        # non-interacting flat states at this k for both valleys
        efK, vfK, _ = solve_valley_k(kv, delta_hbn_mev, cache)
        efP, _, _ = solve_valley_kp(kv, delta_hbn_mev, cache)
        e_diag = np.zeros(N_ORB)
        for s in range(2):
            for b in range(2):
                e_diag[2 * s + b] = efK[b]
                e_diag[4 + 2 * s + b] = efP[b]
        # nearest mesh point in fractional coordinates (periodic)
        frac = np.linalg.solve(Bmat, np.asarray(kv))
        ii = int(round(frac[0] * n)) % n
        jj = int(round(frac[1] * n)) % n
        H = np.diag(e_diag).astype(np.complex128) + Sig[ii, jj]
        w, v = np.linalg.eigh(0.5 * (H + H.conj().T))
        bands[idx] = w
        vweight[idx] = np.sum(np.abs(v[:4, :]) ** 2, axis=0)
    labels = [r"$\Gamma_m$", r"$K_m$", r"$M_m$", r"$\Gamma_m$"]
    return np.array(s_list), bands, vweight, ticks, labels


# ======================================================================================
# FIGURES
# ======================================================================================
def plot_main_figure(res, save_path=PNG_MAIN_PATH):
    fig, axes = plt.subplots(2, 2, figsize=(14.2, 10.4), dpi=180)
    fig.suptitle(
        "Bridge JXY2 - Spin-Valley Polarization & Net QAHE via Hartree-Fock in Realistic TBG/hBN\n"
        "(kappa = 0.75, theta_1 = 1.076 deg, Delta_hBN = 15 meV, B_ext = 0)",
        fontsize=12.0, fontweight="bold", y=0.985,
    )
    scan = res["scan_eps"]
    # (A) energies vs eps_r
    ax = axes[0, 0]
    for nu, mk, col in ((+3, "o", "tab:blue"), (+1, "s", "tab:orange")):
        xs = [r["eps_r"] for r in scan[nu]]
        ax.plot(xs, [r["dE"] for r in scan[nu]], marker=mk, color=col, ls="--", label=f"E_pol - E_sym, nu = {nu:+d}")
        ax.plot(xs, [r["dE_svp"] for r in scan[nu]], marker=mk, color=col, ls="-", label=f"E_svp - E_sym, nu = {nu:+d}")
    ax.axhline(0.0, color="k", lw=0.8, ls="--")
    ax.set_xlabel(r"$\varepsilon_r$")
    ax.set_ylabel("Delta E_HF (meV per moire cell)")
    ax.set_title("(A) HF energy vs symmetric: pol (dashed), svp (solid)", fontsize=10.5)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    # (B) HF bands at nu = +3
    ax = axes[0, 1]
    s, bands, vw, ticks, labels = res["path_nu3"]
    for m in range(N_ORB):
        col = plt.cm.coolwarm(vw[:, m])
        for q in range(len(s) - 1):
            ax.plot(s[q : q + 2], bands[q : q + 2, m], color=col[q], lw=1.4)
    bm3 = res["best"][+3]
    an3 = res["analysis"][+3][bm3]
    ax.set_xticks(ticks)
    ax.set_xticklabels(labels)
    ax.set_ylabel("E (meV)")
    ax.set_title(f"(B) HF bands, nu = +3, {bm3} (color: K weight); unif. gap = {an3['gap']:.3f} meV", fontsize=10.5)
    ax.grid(alpha=0.3)

    # (C) Kubo sigma_xy
    ax = axes[1, 0]
    b1 = res["block1"]
    ax.plot(b1["ef_grid"], b1["sigma_v0"], "k--", lw=1.4, label="V = 0 control (K + K')")
    for nu, c in ((+3, "tab:red"), (+1, "tab:blue")):
        an = res["analysis"][nu][res["best"][nu]]
        ax.plot(an["ef_grid"], an["sigma"], color=c, lw=1.6,
                label=f"HF {res['best'][nu]}, nu = {nu:+d}" + ("" if an["gapped"] else " (not uniformly gapped)"))
    for y in (-1, 1):
        ax.axhline(y, color="gray", lw=0.7, ls=":")
    ax.set_xlim(-40, 40)
    ax.set_xlabel(r"$E_F$ (meV)")
    ax.set_ylabel(r"$\sigma_{xy}$ ($e^2/h$)")
    ax.set_title(r"(C) Net Kubo Hall conductivity at $B_{ext} = 0$")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    # (D) convergence and summary
    ax = axes[1, 1]
    for nu, c in ((+3, "tab:red"), (+1, "tab:blue")):
        for mode, ls in (("svp", "-"), ("pol", "-.") , ("sym", "--")):
            h = res["solutions"][nu][mode]["history"]
            ax.semilogy([x["iter"] for x in h], [max(x["err"], 1e-16) for x in h], ls=ls, color=c,
                        label=f"nu = {nu:+d}, {mode}")
    ax.set_xlabel("HF iteration")
    ax.set_ylabel("max |P_out - P_in|")
    lines = []
    for nu in FILLINGS:
        bm = res["best"][nu]
        an = res["analysis"][nu][bm]
        cstr = f"{an['C_total']:+.3f}" if np.isfinite(an["C_total"]) else "n/a"
        lines.append(f"nu={nu:+d} [{bm}]: dE_pol={res['dE'][nu]:+.3f}, dE_svp={res['dE_svp'][nu]:+.3f} meV, "
                     f"gap={an['gap']:.3f}, C_tot={cstr}, P_v={an['P_v']:+.3f}, P_s={an['P_s']:+.3f}")
    ax.text(0.02, 0.02, "\n".join(lines), transform=ax.transAxes, fontsize=8, va="bottom",
            bbox=dict(boxstyle="round", fc="white", alpha=0.8))
    ax.set_title("(D) HF convergence and nu = +3 vs nu = +1 summary")
    ax.legend(fontsize=8, loc="upper right")
    ax.grid(alpha=0.3)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(save_path)
    plt.close(fig)


def plot_rainbow_figure(res, save_path=PNG_RAINBOW_PATH):
    fig, axes = plt.subplots(2, 2, figsize=(14.2, 10.4), dpi=180)
    fig.suptitle(
        "Bridge JXY2 - 2D Rainbow Diagnostics of Spin-Valley Polarization & Net QAHE (B_ext = 0)",
        fontsize=12.5, fontweight="bold", y=0.985,
    )
    an3 = res["analysis"][+3][res["best"][+3]]
    ax = axes[0, 0]
    im = ax.imshow(an3["omega_occ"].T, origin="lower", cmap="turbo", aspect="auto")
    fig.colorbar(im, ax=ax)
    ax.set_title("(A) Net occupied Berry curvature Omega_total(k), nu = +3")
    ax.set_xlabel("mesh i (B1)")
    ax.set_ylabel("mesh j (B2)")

    ax = axes[0, 1]
    im = ax.imshow(an3["pv_map"].T, origin="lower", cmap="coolwarm", vmin=-1, vmax=1, aspect="auto")
    fig.colorbar(im, ax=ax)
    ax.set_title("(B) Valley polarization P_v(k), nu = +3")
    ax.set_xlabel("mesh i (B1)")
    ax.set_ylabel("mesh j (B2)")

    ax = axes[1, 0]
    ph = res["phase"]
    im = ax.pcolormesh(ph["eps_r"], ph["deltas"], ph["gap"].T, cmap="turbo", shading="nearest")
    fig.colorbar(im, ax=ax, label="uniform-filling gap (meV); < 0 = metallic")
    for ie, e in enumerate(ph["eps_r"]):
        for idd, d in enumerate(ph["deltas"]):
            c = ph["C"][ie, idd]
            lab = f"{c:+.0f}" if np.isfinite(c) else "met."
            if "gapped" in ph and not ph["gapped"][ie, idd]:
                lab = "met." if not np.isfinite(c) else lab + "*"
            ax.text(e, d, lab, ha="center", va="center", fontsize=7, color="white")

    ax.set_xlabel(r"$\varepsilon_r$")
    ax.set_ylabel(r"$\Delta_{hBN}$ (meV)")
    ax.set_title("(C) (eps_r, Delta_hBN) map, nu = +3: unif.-filling gap; met. = not gapped", fontsize=10.5)

    ax = axes[1, 1]
    fan = res["fan"]
    im = ax.pcolormesh(fan["ef"], fan["eps_r"], fan["sigma"], cmap="coolwarm", shading="auto", vmin=-1.5, vmax=1.5)
    fig.colorbar(im, ax=ax, label=r"$\sigma_{xy}$ ($e^2/h$)")
    ax.set_xlabel(r"$E_F$ (meV)")
    ax.set_ylabel(r"$\varepsilon_r$")
    ax.set_title(r"(D) sigma_xy(E_F, eps_r) Hall-plateau fan, nu = +3, $B_{ext} = 0$")
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(save_path)
    plt.close(fig)


# ======================================================================================
# MAIN
# ======================================================================================

# Spin-valley-polarized projected initial states: flavor occupations (K up, K down, K' up, K' down).
# nu = +3: 7 of 8 filled;  nu = +1: 5 of 8 filled.  All distinct patterns up to flavor permutations are included.
SVP_PATTERNS = {
    +3: [(2, 2, 2, 1), (2, 2, 1, 2), (2, 1, 2, 2), (1, 2, 2, 2)],
    +1: [(2, 2, 1, 0), (2, 2, 0, 1), (2, 1, 2, 0), (2, 0, 2, 1), (2, 1, 1, 1), (1, 2, 1, 1),
         (2, 1, 0, 2), (1, 1, 2, 1)],
}


def projected_svp_density(data, pattern):
    """Slater-determinant density matrix occupying, in each flavor, the lowest non-interacting flat band(s)."""
    n = data["n_grid"]
    P0 = np.zeros((n, n, N_ORB, N_ORB), dtype=np.complex128)
    for (i, j) in mp_mesh(n):
        for f, k in enumerate(pattern):
            idx = [2 * f, 2 * f + 1]
            order = np.argsort(data["e0"][i, j, idx])
            for b in order[:k]:
                P0[i, j, idx[b], idx[b]] = 1.0
    return P0


def run_hf_from_density(data, ff, v_h, v_f, nu, P0, max_iter=MAX_ITER, tol=TOL_DENSITY):
    """Unrestricted HF iteration starting from a given density matrix (linear mixing, then DIIS)."""
    n = data["n_grid"]
    Nk = n * n
    e0 = data["e0"]
    n_fill_total = (4 + nu) * Nk
    h0 = np.zeros((n, n, N_ORB, N_ORB), dtype=np.complex128)
    for a in range(N_ORB):
        h0[:, :, a, a] = e0[:, :, a]
    P = P0.copy()
    diis = DIIS()
    hist = []
    converged = False
    it_done = 0
    for it in range(1, max_iter + 1):
        Sig, E_int = mean_field(P, ff, v_h, v_f)
        H = h0 + Sig
        evals = np.zeros((n, n, N_ORB))
        evecs = np.zeros((n, n, N_ORB, N_ORB), dtype=np.complex128)
        for (i, j) in mp_mesh(n):
            w, v = np.linalg.eigh(0.5 * (H[i, j] + H[i, j].conj().T))
            evals[i, j] = w
            evecs[i, j] = v
        P_out, occ = occupy_polarized(evals, evecs, n_fill_total)
        R = P_out - P
        err = float(np.max(np.abs(R)))
        E_tot, _ = total_energy(P_out, e0, E_int)
        hist.append({"iter": it, "err": err, "E": E_tot})
        it_done = it
        if err < tol:
            P = P_out
            converged = True
            break
        diis.push(P_out, R)
        P_next = diis.extrapolate() if it >= 3 else None
        if P_next is None:
            P_next = (1.0 - LINEAR_MIX) * P + LINEAR_MIX * P_out
        P = P_next
    Sig, E_int = mean_field(P, ff, v_h, v_f)
    H = h0 + Sig
    evals = np.zeros((n, n, N_ORB))
    evecs = np.zeros((n, n, N_ORB, N_ORB), dtype=np.complex128)
    for (i, j) in mp_mesh(n):
        w, v = np.linalg.eigh(0.5 * (H[i, j] + H[i, j].conj().T))
        evals[i, j] = w
        evecs[i, j] = v
    _, occ = occupy_polarized(evals, evecs, n_fill_total)
    E_tot, E_band = total_energy(P, e0, E_int)
    return {
        "mode": "svp", "nu": nu, "P": P, "Sigma": Sig, "H": H, "evals": evals, "evecs": evecs, "occ": occ,
        "E_tot": E_tot, "E_band": E_band, "E_int": E_int, "converged": converged, "iterations": it_done,
        "history": hist, "n_fill_per_cell": 4 + nu,
    }


def run_hf_svp(data, ff, v_h, v_f, nu):
    """Try all spin-valley-polarized projected starts; return the lowest-energy converged solution (or lowest overall)."""
    best = None
    tried = []
    for pat in SVP_PATTERNS[nu]:
        sol = run_hf_from_density(data, ff, v_h, v_f, nu, projected_svp_density(data, pat))
        sol["pattern"] = pat
        tried.append((pat, sol["E_tot"], sol["converged"]))
        key = (not sol["converged"], sol["E_tot"])
        if best is None or key < (not best["converged"], best["E_tot"]):
            best = sol
    best["tried"] = tried
    return best


def solve_point(delta_hbn_mev, eps_r, cache, n_grid, geom, log=None, full=False):
    data = build_noninteracting_data(delta_hbn_mev, cache, n_grid)
    ff = build_form_factors(data, cache, reciprocal_vectors_g_list())
    v_h, v_f = interaction_tensors(ff, geom, eps_r)
    out = {"data": data, "solutions": {}, "analysis": {}, "dE": {}}
    for nu in FILLINGS:
        sols = {}
        ans = {}
        for mode in MODES:
            if mode == "svp":
                sol = run_hf_svp(data, ff, v_h, v_f, nu)
            else:
                sol = run_hf(data, ff, v_h, v_f, nu, mode)
            sols[mode] = sol
            ans[mode] = analyze_solution(sol, data, cache)
        out["solutions"][nu] = sols
        out["analysis"][nu] = ans
        out["dE"][nu] = sols["pol"]["E_tot"] - sols["sym"]["E_tot"]
        out.setdefault("dE_svp", {})[nu] = sols["svp"]["E_tot"] - sols["sym"]["E_tot"]
        # lowest-energy unrestricted candidate (valley-seeded 'pol' or spin-valley-seeded 'svp')
        out.setdefault("best", {})[nu] = min(("pol", "svp"), key=lambda m: sols[m]["E_tot"])
    return out


MODES = ("sym", "pol", "svp")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    buf = io.StringIO()

    def log(msg=""):
        stamp = datetime.datetime.now().strftime("%H:%M:%S")
        line = f"[{stamp}] {msg}" if msg else ""
        print(line, flush=True)
        buf.write(line + "\n")

    t0 = time.time()
    log("=" * 88)
    log("BRIDGE JXY2: SPIN-VALLEY POLARIZATION & NET OBSERVABLE QAHE VIA HARTREE-FOCK (B_ext = 0)")
    log("=" * 88)
    geom = geometry_constants()
    log(
        f"Fixed parameters (JX1 / JXY1, zero fitting): a_0 = {A_GRAPHENE_ANG:.2f} A, hbar*v_F = {HVF_EV_ANG:.3f} eV*A, "
        f"w_1 = {W1_EV*1e3:.1f} meV, kappa = {KAPPA_BENCH:.2f}, theta_1 = {THETA_BENCH_DEG:.5f} deg, "
        f"Delta_hBN = {DELTA_BENCH_MEV:.1f} meV, N_shell = {N_SHELL}, B_ext = {B_EXT_T:.1f} T"
    )
    log(
        f"Screened Coulomb: d_g = {D_GATE_ANG/10:.0f} nm, eps_r = {EPS_R_BENCH:.1f} (primary), scan {list(EPS_R_SCAN)}; "
        f"A_m = {geom['A_m_ang2']:.2f} A^2, L_m = {geom['L_m_nm']:.3f} nm; HF mesh {N_GRID_HF}x{N_GRID_HF}"
    )
    log("")
    cache = build_sites_cache(N_SHELL)

    t1 = time.time()
    log("[BLOCK 1] Two-valley K + K' non-interacting control (V = 0)")
    b1 = block1_two_valley_control(cache)
    ch = b1["chern"]
    log(f"  C_-(K)  = {ch['C_minus_K']:+.6f}   C_+(K)  = {ch['C_plus_K']:+.6f}")
    log(f"  C_-(K') = {ch['C_minus_Kp']:+.6f}   C_+(K') = {ch['C_plus_Kp']:+.6f}")
    log(f"  Time-reversal spectrum check max |E_K'(k) - E_K(-k)| = {b1['tr_err']:.3e} meV")
    log(f"  Equal-occupation sum of lower-band Chern (x2 spins) = {b1['C_total_lower']:+.6f}")
    log(f"  max |sigma_xy| over E_F for the V = 0 control = {np.max(np.abs(b1['sigma_v0'])):.3e} e^2/h")
    log(f"  [Block 1 elapsed: {time.time() - t1:.1f} s]\n")

    t2 = time.time()
    log(f"[BLOCK 2] Self-consistent Hartree-Fock at eps_r = {EPS_R_BENCH:.1f}, Delta_hBN = {DELTA_BENCH_MEV:.1f} meV")
    base = solve_point(DELTA_BENCH_MEV, EPS_R_BENCH, cache, N_GRID_HF, geom)
    for nu in FILLINGS:
        for mode in MODES:
            s = base["solutions"][nu][mode]
            log(
                f"  nu = {nu:+d} {mode}: converged = {s['converged']}, iterations = {s['iterations']}, "
                f"E_tot = {s['E_tot']:+.6f} meV/cell (band {s['E_band']:+.6f}, int {s['E_int']:+.6f})"
                + (f", best start pattern {s.get('pattern')}" if mode == "svp" else "")
            )
            if mode == "svp":
                log("      svp starts (pattern, E, converged): " + "; ".join(
                    f"{p_} {e_:+.4f} {c_}" for p_, e_, c_ in s["tried"]))
        log(f"  nu = {nu:+d}: Delta E_HF = E_pol - E_sym = {base['dE'][nu]:+.6f} meV per moire cell")
        log(f"  nu = {nu:+d}: Delta E_HF = E_svp - E_sym = {base['dE_svp'][nu]:+.6f} meV per moire cell; "
            f"lowest unrestricted candidate = {base['best'][nu]}")
    log(f"  [Block 2 elapsed: {time.time() - t2:.1f} s]\n")

    t3 = time.time()
    log("[BLOCK 3] Net observable QAHE at B_ext = 0")
    for nu in FILLINGS:
        for mode in MODES:
            an = base["analysis"][nu][mode]
            log(
                f"  nu = {nu:+d} {mode}: E_gap^HF (uniform filling) = {an['gap']:.4f} meV, indirect gap = {an['indirect_gap']:.4f} meV, "
                f"occupied states per k = {an['nok_min']:.0f}..{an['nok_max']:.0f}, gapped insulator = {an['gapped']}, "
                f"C_total = {an['C_total']:+.4f}, "
                f"P_v = {an['P_v']:+.4f}, P_s = {an['P_s']:+.4f}, IVC weight = {an['ivc']:.3e}, "
                f"Delta E_valley = {an['dE_valley']:+.4f} meV, orbital indicator = {an['orb_indicator']:+.4e}, "
                f"plateau sigma_xy = {an['plateau']:+.4f} e^2/h"
            )
            log(f"      flavor Chern numbers (K up, K down, K' up, K' down): {[round(c, 4) for c in an['cherns']]}, "
                f"flavor occupations {[round(o, 3) for o in an['band_occ']]}, min |det link| = {an['min_link']:.3e}")

    scan_eps = {nu: [] for nu in FILLINGS}
    fan = {"ef": None, "eps_r": [], "sigma": []}
    scan_cache = {}
    for eps in EPS_R_SCAN:
        r = base if abs(eps - EPS_R_BENCH) < 1e-12 else solve_point(DELTA_BENCH_MEV, eps, cache, N_GRID_SCAN, geom)
        scan_cache[eps] = r
        for nu in FILLINGS:
            bm = r["best"][nu]
            scan_eps[nu].append({"eps_r": eps, "dE": r["dE"][nu], "dE_svp": r["dE_svp"][nu], "best": bm,
                                 "C": r["analysis"][nu][bm]["C_total"],
                                 "gap": r["analysis"][nu][bm]["gap"], "gapped": r["analysis"][nu][bm]["gapped"]})
        an = r["analysis"][+3][r["best"][+3]]
        fan["eps_r"].append(eps)
        fan["sigma"].append(an["sigma"])
        fan["ef"] = an["ef_grid"]
        log(f"  eps_r = {eps:5.1f}: " + "; ".join(
            f"nu={nu:+d} dE_pol={r['dE'][nu]:+.4f} dE_svp={r['dE_svp'][nu]:+.4f} best={r['best'][nu]} "
            f"C={r['analysis'][nu][r['best'][nu]]['C_total']:+.3f} gap={r['analysis'][nu][r['best'][nu]]['gap']:.3f} "
            f"gapped={r['analysis'][nu][r['best'][nu]]['gapped']}"
            for nu in FILLINGS))
    fan["sigma"] = np.array(fan["sigma"])

    deltas = [5.0, 10.0, 15.0, 20.0, 25.0]
    phase = {"eps_r": np.array(EPS_R_SCAN), "deltas": np.array(deltas),
             "gap": np.zeros((len(EPS_R_SCAN), len(deltas))), "C": np.zeros((len(EPS_R_SCAN), len(deltas)))}
    for ie, eps in enumerate(EPS_R_SCAN):
        for idd, d in enumerate(deltas):
            if abs(d - DELTA_BENCH_MEV) < 1e-12:
                r = scan_cache[eps]
            else:
                r = solve_point(d, eps, cache, N_GRID_SCAN, geom)
            bm = r["best"][+3]
            phase["gap"][ie, idd] = r["analysis"][+3][bm]["gap"]
            phase["C"][ie, idd] = r["analysis"][+3][bm]["C_total"]
            phase.setdefault("gapped", np.zeros_like(phase["gap"], dtype=bool))[ie, idd] = r["analysis"][+3][bm]["gapped"]
            phase.setdefault("best", {})[(ie, idd)] = bm
    log(f"  [Block 3 elapsed: {time.time() - t3:.1f} s]\n")

    t4 = time.time()
    log("[BLOCK 4] Figures")
    res = {
        "block1": b1,
        "scan_eps": scan_eps,
        "analysis": base["analysis"],
        "solutions": base["solutions"],
        "dE": base["dE"],
        "phase": phase,
        "fan": fan,
        "best": base["best"],
        "dE_svp": base["dE_svp"],
        "path_nu3": hf_band_path(base["solutions"][+3][base["best"][+3]], base["data"], cache, DELTA_BENCH_MEV),
    }
    plot_main_figure(res)
    plot_rainbow_figure(res)
    log(f"  Saved Figure 1: {PNG_MAIN_PATH}")
    log(f"  Saved Figure 2: {PNG_RAINBOW_PATH}")
    log(f"  [Block 4 elapsed: {time.time() - t4:.1f} s]")
    log(f"TOTAL RUNTIME: {time.time() - t0:.1f} s")
    with open(LOG_PATH, "w", encoding="utf-8") as f:
        f.write(buf.getvalue())
    print(f"Saved run log to {LOG_PATH}", flush=True)


if __name__ == "__main__":
    main()
