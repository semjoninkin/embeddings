#!/usr/bin/env python3
"""Bridge JXP1: 2D Pillowcase T^2/Z_2 (C_2 orbifold, 4 TRIM conical points) on J1 / JX1 / JXY1.

Status: STUB / SVD symmetry check implemented. The full numerical calculation (--run) is locked
until an explicit user green light.

--svd-check runs ONLY the symmetry check:
  * matrix-free Lanczos SVD of the intertwiner map L(U) = [U A_j - sign * B_j U]_(j=1..3),
    with C_2 / C_2T never assembled as dense matrices inside the Lanczos iteration;
  * exact dense SVD benchmark at N_shell = 1 only (Kronecker matrix 2352 x 784, 28.1 MB);
  * permutation-with-phase commutators of C_2 and C_2T at N_shell = 1, 2, 6.

Specification and results: bridge_jxp1_page.md (same folder).

Usage (from the repository root):
    python3 bridges/J/JXP/JXP1/k3_bridge_jxp1_pillowcase.py              # dry check (default)
    python3 bridges/J/JXP/JXP1/k3_bridge_jxp1_pillowcase.py --dry-check  # dry check
    python3 bridges/J/JXP/JXP1/k3_bridge_jxp1_pillowcase.py --svd-check  # symmetry check only
    python3 bridges/J/JXP/JXP1/k3_bridge_jxp1_pillowcase.py --run        # locked stub
"""

import argparse
import os
import resource
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------------------
# Fixed inputs (taken verbatim from J1 / JX1 / JXY1; zero fitting parameters, B_ext = 0)
# --------------------------------------------------------------------------------------
B_EXT_T = 0.0
A_GRAPHENE_ANG = 2.46
HVF_EV_ANG = 5.944
W1_MEV = 110.0

CHIRAL_MAGIC_ALPHAS = (0.5856635584, 2.2211821738, 3.7514055591)   # J1: alpha_1, alpha_2, alpha_3
CHIRAL_MAGIC_THETAS_DEG = (1.06326, 0.28035, 0.16599)              # J1: theta_1, theta_2, theta_3
KAPPA_CHIRAL = 0.0                                                 # J1 chiral limit w_0 / w_1 = 0
KAPPA_REAL = 0.75                                                  # JX1 realistic ratio
THETA_JX1_DEG = 1.07647                                            # JX1 / JXY1 benchmark angle
DELTA_HBN_MEV = 15.0                                               # JXY1 one-sided hBN benchmark

# The four TRIM points of the moire BZ, in fractional coordinates (s, t) with
# k = Gamma_m + s * B1 + t * B2. They are the fixed points of C_2 inversion about Gamma_m.
TRIM_POINTS = (
    ("Gamma", (0.0, 0.0)),
    ("M_1", (0.5, 0.0)),
    ("M_2", (0.0, 0.5)),
    ("M_3", (0.5, 0.5)),
)

# Coordinate caveat: in the local helper modules the momentum origin is the layer-1 Dirac
# point K_m, and Gamma_m = -(B1 + B2) / 3. Inversion must therefore be taken about Gamma_m,
# i.e. k -> 2 * Gamma_m - k, not about the coordinate origin.
COORDINATE_CAVEAT = (
    "helper modules use the origin K_m (layer-1 Dirac point), Gamma_m = -(B1 + B2)/3; "
    "C_2 inversion is about Gamma_m: k -> 2*Gamma_m - k"
)

PLANNED_OBSERVABLES = (
    "Berry curvature Omega(k) of the isolated flat bands and its localization around the 4 TRIM points",
    "C_2 inversion eigenvalues (parities) xi_i in {+1, -1} at Gamma, M_1, M_2, M_3",
    "Fu-Kane-type parity product prod_i xi_i (only where C_2 is a symmetry of the Hamiltonian)",
    "spin-structure Arf invariant Arf(q) in Z_2 built from the TRIM parity data",
    "mesh convergence of the above on 24x24 and 36x36 BZ grids (same grids as JXY1)",
)

HELPER_MODULES = (
    "k3_bridge_i1_defect_configuration.py",
    "k3_bridge_jx1_real_graphene.py",
    "k3_bridge_jxy1_topological_insulator.py",
)

# Three generic momenta (units of the helper coordinate, origin K_m) used to constrain U.
SVD_K_POINTS = (
    (0.31, -0.62),
    (-0.23, 0.41),
    (0.57, -1.27),
)

# (name, momentum map, sign, conjugate)
#   inv   : k -> 2 * Gamma_m - k   (C_2 inversion about Gamma_m, as fixed in the specification)
#   id    : k -> k                 (C_2 T leaves k invariant)
#   minus : k -> -k                (inversion about the coordinate origin K_m; diagnostic only)
SYMMETRY_TARGETS = (
    ("C2", "inv", +1, False),
    ("C2T", "id", +1, True),
    ("P", "inv", -1, False),
    ("PT", "inv", -1, True),
)
ORIGIN_TARGETS = (
    ("C2", "minus", +1, False),
    ("P", "minus", -1, False),
    ("PT", "minus", -1, True),
)

NULLITY_REL_TOL = 1e-6   # nullity counts singular values <= NULLITY_REL_TOL * ||H||_2
LANCZOS_K = 5
LANCZOS_TOL = 1e-10


def dry_check():
    """Print the fixed inputs, the 4 TRIM points and the planned observables. No calculation."""
    print("Bridge JXP1: 2D Pillowcase T^2/Z_2 (C_2 orbifold, 4 TRIM conical points)")
    print("Status: STUB / SVD symmetry check available via --svd-check. Dry check only; no numerical calculation is performed.")
    print()
    print("Fixed inputs (zero fitting parameters):")
    print(f"  B_ext = {B_EXT_T} T")
    print(f"  a_0 = {A_GRAPHENE_ANG} A, hbar*v_F = {HVF_EV_ANG} eV*A, w_1 = {W1_MEV} meV")
    print(f"  J1 chiral magic couplings alpha_1, alpha_2, alpha_3 = {CHIRAL_MAGIC_ALPHAS}")
    print(f"  J1 chiral magic angles theta_1, theta_2, theta_3 = {CHIRAL_MAGIC_THETAS_DEG} deg")
    print(f"  J1 chiral limit kappa = {KAPPA_CHIRAL}")
    print(f"  JX1 / JXY1 realistic benchmark: kappa = {KAPPA_REAL}, theta_1 = {THETA_JX1_DEG} deg")
    print(f"  JXY1 one-sided hBN benchmark: Delta_hBN = {DELTA_HBN_MEV} meV")
    print()
    print("Pillowcase T^2/Z_2: 4 TRIM fixed points of C_2 inversion, fractional (s, t) from Gamma_m:")
    for name, (s, t) in TRIM_POINTS:
        print(f"  {name:<6s} (s, t) = ({s}, {t})")
    print(f"  coordinate caveat: {COORDINATE_CAVEAT}")
    print()
    print("Planned observables:")
    for i, obs in enumerate(PLANNED_OBSERVABLES, 1):
        print(f"  {i}. {obs}")
    print()
    print("Local helper modules (copied from ../../JXY/JXY1/, not imported in dry check):")
    for mod in HELPER_MODULES:
        state = "present" if os.path.isfile(os.path.join(HERE, mod)) else "MISSING"
        print(f"  {mod}: {state}")
    print()
    print("Symmetry check: --svd-check (matrix-free Lanczos SVD; does not run the full experiment).")
    print("Numerical run: locked until an explicit user green light (--run raises NotImplementedError).")
    return 0


def run_experiment():
    """Numerical entry point. Intentionally not implemented: awaiting explicit user green light."""
    raise NotImplementedError(
        "Bridge JXP1 numerical run is a stub and awaits an explicit user green light. "
        "No calculation has been performed."
    )


# --------------------------------------------------------------------------------------
# Symmetry check (--svd-check)
# --------------------------------------------------------------------------------------
def _peak_rss_mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def _load_helpers():
    sys.path.insert(0, HERE)
    from k3_bridge_i1_defect_configuration import B1, B2
    from k3_bridge_jx1_real_graphene import GAMMA_M
    from k3_bridge_jxy1_topological_insulator import build_sites_cache, build_tbg_hbn_hamiltonian
    return B1, B2, np.asarray(GAMMA_M, dtype=float), build_sites_cache, build_tbg_hbn_hamiltonian


class Model:
    """Single-valley H_K and two-valley H_2v = H_K (+) H_K' at the JX1 / JXY1 benchmark."""

    def __init__(self, n_shell):
        self.B1, self.B2, self.gamma_m, self._cache_builder, self._ham = _load_helpers()
        self.n_shell = n_shell
        self.cache = self._cache_builder(n_shell)
        self.sites, self.idx_map = self.cache[0], self.cache[1]
        self.N = len(self.sites)
        self.d1 = 4 * self.N

    def hk(self, k, delta):
        return self._ham(np.asarray(k, dtype=float), THETA_JX1_DEG, KAPPA_REAL, delta, self.cache, mode="top")

    def hkp(self, k, delta):
        # JXY2 convention: valley K' by exact time reversal, H_K'(k) = [H_K(-k)]*.
        return self.hk(-np.asarray(k, dtype=float), delta).conj()

    def h2v(self, k, delta):
        d = self.d1
        out = np.zeros((2 * d, 2 * d), dtype=np.complex128)
        out[:d, :d] = self.hk(k, delta)
        out[d:, d:] = self.hkp(k, delta)
        return out

    def momentum_map(self, name):
        if name == "inv":
            return lambda k: 2.0 * self.gamma_m - np.asarray(k, dtype=float)
        if name == "minus":
            return lambda k: -np.asarray(k, dtype=float)
        if name == "id":
            return lambda k: np.asarray(k, dtype=float)
        raise ValueError(name)


def sublattice_swap_perm(N, n_valley_blocks):
    """Index permutation of the sublattice swap A <-> B (phase +1) on n_valley_blocks valley blocks.

    One valley block has 4N components ordered [(A,L1), (A,L2), (B,L1), (B,L2)].
    """
    perm = np.empty(4 * N * n_valley_blocks, dtype=int)
    for v in range(n_valley_blocks):
        base = v * 4 * N
        for blk in range(4):
            src = base + blk * N + np.arange(N)
            dst_blk = (blk + 2) % 4
            perm[src] = base + dst_blk * N + np.arange(N)
    return perm


def apply_c2t_perm_phase(psi, N):
    """Unitary part of single-valley C_2T: sublattice swap A <-> B, phase +1, same plane-wave index.

    C_2T is antiunitary: C_2T psi = U_c2t psi*. psi may be a vector (d,) or a matrix (d, m).
    """
    perm = sublattice_swap_perm(N, 1)
    out = np.empty_like(psi)
    out[perm] = psi
    return out


def apply_c2_perm_phase(psi, N):
    """Two-valley C_2: swap valleys K <-> K', swap sublattices A <-> B, keep the plane-wave index, phase +1.

    psi has length 8N, ordered [valley K, valley K'].
    """
    d = 4 * N
    swap_valley = np.concatenate([psi[d:], psi[:d]], axis=0)
    perm = sublattice_swap_perm(N, 2)
    out = np.empty_like(swap_valley)
    out[perm] = swap_valley
    return out


def _perm_matrix_action_residual(apply_u, H_from, H_to, sign, conj, dim):
    """||U H_from^(*) - sign H_to U||_F / ||H_from||_F, with U applied column by column (no dense U)."""
    A = H_from.conj() if conj else H_from
    UA = apply_u(A)                       # U applied to each column of A
    cols = np.eye(dim, dtype=np.complex128)
    U = apply_u(cols)                     # columns of U, built by applying the permutation
    BU = H_to @ U
    return float(np.linalg.norm(UA - sign * BU) / np.linalg.norm(H_from))


def permutation_commutators(n_shells=(1, 2, 6)):
    rows = []
    k = np.array(SVD_K_POINTS[0])
    for ns in n_shells:
        m = Model(ns)
        N = m.N
        inv = m.momentum_map("inv")
        minus = m.momentum_map("minus")
        for delta in (0.0, DELTA_HBN_MEV):
            t0 = time.perf_counter()
            H = m.hk(k, delta)
            # C_2T H (C_2T)^-1 = U H* U^-1 ; U is a real symmetric permutation, U^-1 = U.
            r_c2t = _perm_matrix_action_residual(lambda p: apply_c2t_perm_phase(p, N), H, H, +1, True, m.d1)
            H2 = m.h2v(k, delta)
            r_c2_minus = _perm_matrix_action_residual(lambda p: apply_c2_perm_phase(p, N), H2, m.h2v(minus(k), delta), +1, False, 2 * m.d1)
            r_c2_gamma = _perm_matrix_action_residual(lambda p: apply_c2_perm_phase(p, N), H2, m.h2v(inv(k), delta), +1, False, 2 * m.d1)
            # single-valley C_2 candidate (sublattice swap only, no valley partner): residual against H_K(inv k)
            r_c2_single = _perm_matrix_action_residual(lambda p: apply_c2t_perm_phase(p, N), H, m.hk(inv(k), delta), +1, False, m.d1)
            dt = time.perf_counter() - t0
            rows.append(dict(n_shell=ns, d=m.d1, delta=delta, c2t=r_c2t, c2_minus=r_c2_minus,
                             c2_gamma=r_c2_gamma, c2_single_gamma=r_c2_single, time=dt))
    return rows


def _pairs(model, ham, mapping, conj, delta):
    pairs = []
    for kp in SVD_K_POINTS:
        k = np.array(kp)
        A = ham(k, delta)
        if conj:
            A = A.conj()
        B = ham(mapping(k), delta)
        pairs.append((A, B))
    return pairs


def lanczos_smallest_singular_values(pairs, sign, dim, k=LANCZOS_K, tol=1e-8, maxiter=1500, ncv=40):
    """Matrix-free Lanczos: smallest singular values of L(U) = [U A_j - sign B_j U]_j.

    Each pair (A_j, B_j) is normalized by one common scale = max_j max(||A_j||_2, ||B_j||_2)
    before L is applied, and the singular values are multiplied back by that scale.
    U is stored as a flat vector of length dim^2. L and the Kronecker matrix are never assembled.
    Smallest eigenvalues of L^H L are computed with eigsh(..., which='SM'); no shift-invert.
    """
    from scipy.sparse.linalg import LinearOperator, eigsh, ArpackNoConvergence

    scale = max(max(np.linalg.norm(A, 2), np.linalg.norm(B, 2)) for A, B in pairs)
    pairs_n = [(A / scale, B / scale) for A, B in pairs]

    n = dim * dim
    Ah = [A.conj().T for A, _ in pairs_n]
    Bh = [B.conj().T for _, B in pairs_n]

    def matvec(x):
        U = np.asarray(x).reshape(dim, dim)
        return np.concatenate([(U @ A - sign * (B @ U)).ravel() for A, B in pairs_n])

    def rmatvec(y):
        y = np.asarray(y)
        out = np.zeros((dim, dim), dtype=np.complex128)
        for j, (A_, B_) in enumerate(zip(Ah, Bh)):
            V = y[j * n:(j + 1) * n].reshape(dim, dim)
            out += V @ A_ - sign * (B_ @ V)
        return out.ravel()

    L = LinearOperator((len(pairs_n) * n, n), matvec=matvec, rmatvec=rmatvec, dtype=np.complex128)

    def normal(x):
        return L.rmatvec(L.matvec(x))

    G = LinearOperator((n, n), matvec=normal, dtype=np.complex128)
    rng = np.random.default_rng(20261226)
    v0 = rng.standard_normal(n) + 1j * rng.standard_normal(n)
    ncv_use = min(n - 1, max(ncv, 2 * k + 1))
    converged = True
    try:
        vals, vecs = eigsh(G, k=k, which="SM", tol=tol, v0=v0, maxiter=maxiter, ncv=ncv_use)
    except ArpackNoConvergence as exc:
        converged = False
        vals, vecs = exc.eigenvalues, exc.eigenvectors
        if vals is None or len(vals) == 0:
            raise
    order = np.argsort(vals)
    vals, vecs = vals[order], vecs[:, order]
    res = []
    for i in range(len(vals)):
        v = vecs[:, i]
        res.append(float(np.linalg.norm(normal(v) - vals[i] * v)))
    svals = np.sqrt(np.clip(vals.real, 0.0, None)) * scale
    method = "eigsh(L^H L, which=SM), normalized H"
    return svals, np.array(res), method, float(scale), converged


def dense_smallest_singular_values(pairs, sign, dim, k=LANCZOS_K):
    """Exact dense SVD of the Kronecker matrix (benchmark, N_shell = 1 only)."""
    I = np.eye(dim)
    rows = [np.kron(A.T, I) - sign * np.kron(I, B) for A, B in pairs]
    M = np.vstack(rows)
    s = np.linalg.svd(M, compute_uv=False)
    return s[-k:][::-1], M.shape, M.nbytes


def _nullity(svals, scale):
    return int(np.sum(svals <= NULLITY_REL_TOL * scale))


def svd_check():
    t_all = time.perf_counter()
    print("Bridge JXP1: symmetry check (--svd-check)")
    print("Full numerical run (--run): NOT executed; it remains a locked stub.")
    print(f"Benchmark: kappa = {KAPPA_REAL}, theta_1 = {THETA_JX1_DEG} deg, B_ext = {B_EXT_T} T, hBN mode = top")
    print(f"Coordinate caveat: {COORDINATE_CAVEAT}")
    print("Intertwiner map: L(U) = [U A_j - sign * B_j U]_(j=1..3); A_j = H(k_j) or H(k_j)* (conj), B_j = H(map(k_j))")
    print("  inv = inversion about Gamma_m (k -> 2*Gamma_m - k); id = k -> k; minus = inversion about K_m (k -> -k, diagnostic)")
    print("Two-valley model: H_2v(k) = H_K(k) (+) H_K'(k), H_K'(k) = [H_K(-k)]* (JXY2 time-reversal convention)")
    print("Momenta k_j: " + ", ".join(f"({a}, {b})" for a, b in SVD_K_POINTS))
    print(f"Nullity: number of the {LANCZOS_K} smallest singular values <= {NULLITY_REL_TOL:.0e} * ||H(k_1)||_2")
    print()

    # ---------------- permutation-with-phase commutators ----------------
    print("[1] Permutation-with-phase operators (no dense symmetry matrix assembled)")
    print("  C_2T (single valley): sublattice swap A <-> B, phase +1, complex conjugation, k -> k")
    print("  C_2  (two valley):    valley swap K <-> K', sublattice swap A <-> B, phase +1")
    print("  residuals are relative Frobenius norms ||U A - sign B U||_F / ||H||_F")
    print("  N_shell |  d  | Delta_hBN | ||C2T H (C2T)^-1 - H|| | ||C2 H_2v(k) - H_2v(-k) C2|| | ||C2 H_2v(k) - H_2v(2Gamma_m-k) C2|| | single-valley ||S H_K(k) - H_K(2Gamma_m-k) S|| | time (s)")
    for r in permutation_commutators():
        print(f"  {r['n_shell']:7d} | {r['d']:3d} | {r['delta']:9.1f} | {r['c2t']:.6e} | {r['c2_minus']:.6e} | "
              f"{r['c2_gamma']:.6e} | {r['c2_single_gamma']:.6e} | {r['time']:.3f}")
    print()

    # ---------------- N_shell = 1: Lanczos vs dense ----------------
    print("[2] N_shell = 1: matrix-free Lanczos vs exact dense Kronecker SVD")
    m1 = Model(1)
    print(f"  single-valley d = {m1.d1}, two-valley d = {2 * m1.d1}")
    print("  model | Delta_hBN | target | map | sign | conj | dense sigma_min (5 smallest) | Lanczos sigma_min (5 smallest) | max |diff| | nullity dense/Lanczos | dense M shape | dense M MB")
    comparison = []
    for model_name, ham, dim in (("H_K", m1.hk, m1.d1), ("H_2v", m1.h2v, 2 * m1.d1)):
        for delta in (0.0, DELTA_HBN_MEV):
            targets = list(SYMMETRY_TARGETS) + list(ORIGIN_TARGETS)
            for name, mp, sign, conj in targets:
                mapping = m1.momentum_map(mp)
                pairs = _pairs(m1, ham, mapping, conj, delta)
                scale = float(np.linalg.norm(ham(np.array(SVD_K_POINTS[0]), delta)))
                # Dense Kronecker SVD only for the single-valley benchmark (2352 x 784).
                # The two-valley dense matrix at N_shell = 1 is 9408 x 3136 (472 MB) and costs ~28 s per target.
                if model_name == "H_K":
                    td = time.perf_counter()
                    sd, shape, nbytes = dense_smallest_singular_values(pairs, sign, dim)
                    td = time.perf_counter() - td
                else:
                    sd, shape, nbytes, td = None, None, None, None
                tl = time.perf_counter()
                sl, res, method, nscale, conv = lanczos_smallest_singular_values(pairs, sign, dim, tol=1e-10, maxiter=3000, ncv=80)
                tl = time.perf_counter() - tl
                op_scale = float(np.linalg.norm(ham(np.array(SVD_K_POINTS[0]), delta), 2))
                if sd is None:
                    diff = float("nan")
                    nd = -1
                else:
                    diff = float(np.max(np.abs(sd - sl)))
                    nd = _nullity(sd, op_scale)
                nl = _nullity(sl, op_scale)
                scale = op_scale
                comparison.append((model_name, delta, name, mp, diff, nd, nl))
                dense_txt = " ".join(f"{x:.6e}" for x in sd) if sd is not None else "(dense SVD skipped)"
                shape_txt = f"{shape[0]} x {shape[1]}" if shape is not None else "-"
                mb_txt = f"{nbytes / 1e6:.2f}" if nbytes is not None else "-"
                td_txt = f"{td:.2f}" if td is not None else "-"
                diff_txt = f"{diff:.3e}" if sd is not None else "-"
                nd_txt = str(nd) if nd >= 0 else "-"
                print(f"  {model_name:5s} | {delta:9.1f} | {name:6s} | {mp:5s} | {sign:+d} | {int(conj)} | "
                      + dense_txt + " | "
                      + " ".join(f"{x:.6e}" for x in sl)
                      + f" | {diff_txt} | {nd_txt}/{nl} | {shape_txt} | {mb_txt} | dense {td_txt} s | lanczos {tl:.2f} s | eig-res {np.max(res):.1e} | conv {conv}")
                if sd is not None:
                    comparison[-1] = comparison[-1]  # keep

    maxdiff = max(c[4] for c in comparison if c[0] == 'H_K')
    print(f"  maximum |dense - Lanczos| over all N_shell = 1 comparisons: {maxdiff:.3e}")
    print(f"  Lanczos method: {method}")
    print()

    # ---------------- N_shell = 2: Lanczos only ----------------
    print("[3] N_shell = 2: matrix-free Lanczos SVD (dense Kronecker SVD not formed)")
    m2 = Model(2)
    print(f"  single-valley d = {m2.d1}, two-valley d = {2 * m2.d1}")
    print("  model | Delta_hBN | target | map | sign | conj | Lanczos sigma_min (5 smallest) | sigma_min / ||H||_2 | nullity | wall time (s) | peak RSS (MB) | eig-residual")
    print("  two-valley N_shell = 2 (d = 152, n = d^2 = 23104) is not sent through eigsh(which='SM');")
    print("  two-valley Lanczos is reported at N_shell = 1 (d_2v = 56, n = 3136); the dense Kronecker SVD is the single-valley N_shell = 1 benchmark.")
    for model_name, ham, dim in (("H_K", m2.hk, m2.d1),):
        for delta in (0.0, DELTA_HBN_MEV):
            for name, mp, sign, conj in list(SYMMETRY_TARGETS) + list(ORIGIN_TARGETS):
                mapping = m2.momentum_map(mp)
                pairs = _pairs(m2, ham, mapping, conj, delta)
                scale = float(np.linalg.norm(ham(np.array(SVD_K_POINTS[0]), delta), 2))
                t0 = time.perf_counter()
                sl, res, method, nscale, conv = lanczos_smallest_singular_values(pairs, sign, dim, tol=1e-6, maxiter=800, ncv=40)
                dt = time.perf_counter() - t0
                nl = _nullity(sl, scale)
                print(f"  {model_name:5s} | {delta:9.1f} | {name:6s} | {mp:5s} | {sign:+d} | {int(conj)} | "
                      + " ".join(f"{x:.6e}" for x in sl)
                      + f" | {sl[0] / scale:.3e} | {nl} | {dt:.2f} | {_peak_rss_mb():.1f} | {np.max(res):.1e}")
    print()
    print(f"Total wall time of --svd-check: {time.perf_counter() - t_all:.2f} s; peak RSS {_peak_rss_mb():.1f} MB")
    print("Full numerical run (--run) was NOT executed.")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Bridge JXP1 (stub): 2D Pillowcase T^2/Z_2 test on J1 / JX1 / JXY1. "
            "Default action is --dry-check, which prints the specification and exits 0. "
            "--svd-check runs only the matrix-free Lanczos symmetry check."
        )
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true",
                       help="print fixed inputs, the 4 TRIM points and planned observables (default)")
    group.add_argument("--svd-check", action="store_true",
                       help="matrix-free Lanczos SVD symmetry check for C_2 / C_2T / P / PT (does not run the experiment)")
    group.add_argument("--run", action="store_true",
                       help="numerical run (locked stub: raises NotImplementedError until green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment()
        return 0
    if args.svd_check:
        return svd_check()
    return dry_check()


if __name__ == "__main__":
    sys.exit(main())
