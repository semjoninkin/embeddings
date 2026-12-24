#!/usr/bin/env python3
"""Bridge GG2 — 3D lattice of interacting chiral bobbers in the {7, 3, 3} honeycomb.

Hypothesis (reserved, not run): replacing the single isolated defect and the
truncated Coxeter-word generator of Bridge GG1 with a genuine 3D lattice of
interacting chiral bobbers on an exact Lorentzian O(3, 1) Coxeter-reflection
{7, 3, 3} hyperbolic honeycomb tests whether non-Abelian SU(2) monodromy and
an emergent KMS state arise from multi-defect interaction in the 3D bulk.

What this script fixes relative to Bridge GG1 (commit 22bd601):
  1. GG1 ran a breadth-first search of depth 3 in the raw Coxeter generators
     {R_0, R_1, R_2, R_3}. Because R_1, R_2, R_3 stabilize v_0 and R_2, R_3
     commute with R_0, depth 3 yielded only 1 -> 2 -> 3 -> 5 vertices and did
     not even reach the 4 nearest neighbors of v_0. GG2 instead runs BFS by the
     exact 4 graph-neighbor operators g @ (s_k @ R_0) using the order-24
     tetrahedral stabilizer S_4 = <R_1, R_2, R_3>.
  2. GG1 added edges only under raw R_0 @ p (missing conjugated edges and giving
     edge_length_spread = 0.928). GG2 connects all vertex pairs at exact
     hyperbolic distance d_edge = arcosh(-<v_0, R_0 v_0>) and cross-checks
     against the BFS graph edges.
  3. GG1 built faces by alternating R_0, R_1 (which does not step around the
     heptagon perimeter). GG2 builds the exact simple 7-cycle
     [(R_0 R_1)^k v_0 for k in range(7)] and transforms it by g @ s for every
     vertex g and every s in S_4.
  4. GG2 adds exact geodesic parallel-transport SU(2) spin connections U_ij on
     {7, 3, 3} edges alongside a flat U_ij = I_2 ablation control, gauge-
     invariant occupied-subspace Wilson loops around distinct 7-gon faces,
     excess KMS entropy vs additive single defects, free-fermion Peschel mutual
     information, and KMS modular-flow non-commutativity.

Parent hypothesis: Bridge GG (G/GG/bridge_gg_page.md).
Predecessor: Bridge GG1 (G/GG/GG1/bridge_gg1_page.md).
Reference: Zhao-Yan-Dong, arXiv:2607.04266 (chiral bobber).

Status: SKELETON. Importing this module performs NO computation. Running the
file without flags (or with --dry-check) only prints the configuration and plan.
Numerical blocks execute ONLY with the explicit --run flag, which must NOT be
used before a green light from the user.

All parameters are fixed geometric / minimal-model definitions (zero fitting).
Self-contained: standard library, numpy, scipy, and matplotlib only.
"""

from __future__ import annotations

import argparse
import math
import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Set, Tuple

import numpy as np
import scipy.linalg as sla

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


HERE = os.path.dirname(os.path.abspath(__file__))

# Minkowski signature eta = diag(-1, +1, +1, +1) on R^{3,1}.
ETA = np.array([-1.0, 1.0, 1.0, 1.0], dtype=float)


# ---------------------------------------------------------------------------
# Fixed configuration (zero fitting parameters)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class GG2Config:
    """Fixed geometric and minimal-model constants for Bridge GG2."""

    schlafli: Tuple[int, int, int] = (7, 3, 3)
    # Graph-distance BFS shells from v_0. At n_shell = 3:
    #   shells 0, 1, 2 (1 + 4 + 12 = 17 interior vertices) all have exact degree 4,
    #   and shell 3 closes all 6 heptagonal faces incident to v_0.
    n_shell: int = 3
    max_vertices: int = 200
    # Numerical tolerances for exact Lorentzian construction.
    tol_dedup: float = 1e-7
    tol_edge: float = 1e-6
    tol_isometry: float = 1e-10
    # Minimal spin-1/2 tight-binding couplings (t = 1 sets the energy unit).
    hopping_t: float = 1.0
    coupling_J: float = 1.0
    # Chiral bobber geometry (Zhao-Yan-Dong minimal ansatz).
    bobber_chirality: int = +1
    bobber_radius: float = 0.25
    # Non-Abelian Wilson-loop / adiabatic holonomy settings.
    holonomy_rank: int = 2
    loop_steps: int = 48
    # Fixed geometric grid of inverse temperatures for KMS diagnostics.
    beta_grid: Tuple[float, ...] = (0.25, 0.5, 1.0, 2.0, 4.0)
    # Honest pass/fail thresholds.
    tol_edge_spread: float = 1e-10
    tol_integer: float = 0.05
    tol_commutator: float = 1e-6
    tol_kms_excess: float = 1e-4
    # Planned output artifact names (written only under --run).
    log_name: str = "bridge_gg2_run.txt"
    fig_main_name: str = "bridge_gg2_bobber_lattice_3d.png"
    fig_rainbow_name: str = "bridge_gg2_rainbow.png"

    @property
    def vertex_degree(self) -> int:
        """Vertex figure {3, 3} is a regular tetrahedron, so every vertex has degree 4."""
        return 4

    @property
    def face_size(self) -> int:
        return self.schlafli[0]

    @property
    def exact_face_area(self) -> float:
        """Hyperbolic Gauss-Bonnet area of a regular {7, 3} heptagon: (5 - 14/3) pi = pi/3."""
        return math.pi / 3.0


@dataclass
class HoneycombLattice:
    """Exact finite patch of the 3D hyperbolic honeycomb {7, 3, 3}."""

    hyperboloid: np.ndarray                                # (N, 4), <x, x>_eta = -1, x_0 > 0
    poincare: np.ndarray                                   # (N, 3), ||x|| < 1
    group_elements: List[np.ndarray]                       # (4, 4) O(3, 1) matrices with g v_0 = p_i
    frames: np.ndarray                                     # (N, 4, 3) orthonormal H^3 tangent triads
    edges: List[Tuple[int, int]] = field(default_factory=list)
    bfs_edges: List[Tuple[int, int]] = field(default_factory=list)
    faces: List[List[int]] = field(default_factory=list)
    shells: np.ndarray = field(default_factory=lambda: np.zeros(0, dtype=int))
    d_edge: float = 0.0
    max_isometry_err: float = 0.0
    gram_factor_err: float = 0.0
    v0_orth_err: float = 0.0
    stabilizer_order: int = 0
    spin_conn: Dict[Tuple[int, int], np.ndarray] = field(default_factory=dict)


@dataclass
class BobberField:
    """Unit-vector texture n(x) sampled at given 3D positions."""

    positions: np.ndarray                                  # (M, 3)
    vectors: np.ndarray                                    # (M, 3), ||n|| = 1
    centers: List[np.ndarray] = field(default_factory=list)
    axes: List[np.ndarray] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Lorentzian O(3, 1) and SU(2) algebra helpers
# ---------------------------------------------------------------------------
def _pauli() -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    sx = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    sy = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=complex)
    sz = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)
    return sx, sy, sz


def lorentz_inner(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Minkowski inner product <x, y> = -x0 y0 + x1 y1 + x2 y2 + x3 y3."""
    return np.sum(ETA * np.asarray(x, dtype=float) * np.asarray(y, dtype=float), axis=-1)


def hyperboloid_distance(u: np.ndarray, v: np.ndarray) -> float:
    """Exact geodesic distance d_H(u, v) = arcosh(-<u, v>_eta) on H^3."""
    return float(np.arccosh(max(-float(lorentz_inner(u, v)), 1.0)))


def poincare_distance(u: np.ndarray, v: np.ndarray) -> np.ndarray:
    """d(u, v) = arcosh(1 + 2 ||u - v||^2 / ((1 - ||u||^2)(1 - ||v||^2))) in B^3."""
    u = np.asarray(u, dtype=float)
    v = np.asarray(v, dtype=float)
    num = 2.0 * np.sum((u - v) ** 2, axis=-1)
    den = (1.0 - np.sum(u ** 2, axis=-1)) * (1.0 - np.sum(v ** 2, axis=-1))
    return np.arccosh(np.maximum(1.0 + num / np.maximum(den, 1e-15), 1.0))


def lorentz_to_poincare(x: np.ndarray) -> np.ndarray:
    """Map hyperboloid point (x0, x1, x2, x3) with x0 > 0 to Poincaré ball B^3."""
    x = np.asarray(x, dtype=float)
    return x[..., 1:] / (x[..., :1] + 1.0)


def parallel_transport_boost(u: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Exact geodesic parallel transport boost P(u -> v) in SO+(3, 1) on H^3.

    Formula for unit timelike u, v (<u, u> = <v, v> = -1, u0 > 0, v0 > 0):
        P(u -> v) x = x - 2 <u, x> v + (<u + v, x> / (1 - <u, v>)) (u + v).
    Sends u -> v, acts as the identity on span(u, v)^perp, and satisfies
    P(v -> u) = P(u -> v)^{-1}.
    """
    u = np.asarray(u, dtype=float)
    v = np.asarray(v, dtype=float)
    uv = u + v
    denom = 1.0 - float(lorentz_inner(u, v))
    eta_u = ETA * u
    eta_uv = ETA * uv
    return np.eye(4) - 2.0 * np.outer(v, eta_u) + np.outer(uv, eta_uv) / denom


def so3_to_su2(R: np.ndarray) -> np.ndarray:
    """Lift a proper rotation R in SO(3) to U in SU(2) via unit quaternion."""
    tr = float(np.trace(R))
    if tr > 0.0:
        s = math.sqrt(tr + 1.0) * 2.0
        w = 0.25 * s
        x = (R[2, 1] - R[1, 2]) / s
        y = (R[0, 2] - R[2, 0]) / s
        z = (R[1, 0] - R[0, 1]) / s
    elif R[0, 0] > R[1, 1] and R[0, 0] > R[2, 2]:
        s = math.sqrt(max(1.0 + R[0, 0] - R[1, 1] - R[2, 2], 0.0)) * 2.0
        w = (R[2, 1] - R[1, 2]) / s
        x = 0.25 * s
        y = (R[0, 1] + R[1, 0]) / s
        z = (R[0, 2] + R[2, 0]) / s
    elif R[1, 1] > R[2, 2]:
        s = math.sqrt(max(1.0 + R[1, 1] - R[0, 0] - R[2, 2], 0.0)) * 2.0
        w = (R[0, 2] - R[2, 0]) / s
        x = (R[0, 1] + R[1, 0]) / s
        y = 0.25 * s
        z = (R[1, 2] + R[2, 1]) / s
    else:
        s = math.sqrt(max(1.0 + R[2, 2] - R[0, 0] - R[1, 1], 0.0)) * 2.0
        w = (R[1, 0] - R[0, 1]) / s
        x = (R[0, 2] + R[2, 0]) / s
        y = (R[1, 2] + R[2, 1]) / s
        z = 0.25 * s
    q = np.array([w, x, y, z], dtype=float)
    q /= max(float(np.linalg.norm(q)), 1e-15)
    sx, sy, sz = _pauli()
    return q[0] * np.eye(2, dtype=complex) - 1.0j * (q[1] * sx + q[2] * sy + q[3] * sz)


# ---------------------------------------------------------------------------
# Block 1 — Exact Lorentzian O(3, 1) Coxeter-reflection {7, 3, 3} lattice
# ---------------------------------------------------------------------------
def coxeter_gram_733() -> np.ndarray:
    """Exact Gram matrix G_ij = -cos(pi / m_ij) of the Coxeter group [7, 3, 3]."""
    c7 = math.cos(math.pi / 7.0)
    return np.array(
        [
            [1.0, -c7, 0.0, 0.0],
            [-c7, 1.0, -0.5, 0.0],
            [0.0, -0.5, 1.0, -0.5],
            [0.0, 0.0, -0.5, 1.0],
        ],
        dtype=float,
    )


def factor_lorentz_normals(gram: np.ndarray) -> Tuple[np.ndarray, float]:
    """Factor G = N @ diag(ETA) @ N.T via eigendecomposition.

    Returns unit spacelike mirror normals n_i (rows of N, <n_i, n_i>_eta = +1,
    <n_i, n_j>_eta = G_ij) and the maximum reconstruction error.
    """
    evals, evecs = np.linalg.eigh(gram)
    order = np.argsort(evals)  # single negative eigenvalue first (matches ETA[0] = -1)
    evals, evecs = evals[order], evecs[:, order]
    n_neg = int(np.sum(evals < 0.0))
    n_pos = int(np.sum(evals > 0.0))
    if n_neg != 1 or n_pos != 3:
        raise RuntimeError(f"Expected Lorentzian signature (+,+,+,-), got ({n_pos}+, {n_neg}-).")
    normals = evecs * np.sqrt(np.abs(evals))[None, :]
    reconstructed = (normals * ETA[None, :]) @ normals.T
    err = float(np.max(np.abs(reconstructed - gram)))
    if err > 1e-11:
        raise RuntimeError(f"Gram factorization error too large: {err:.3e}")
    return normals, err


def build_reflections(normals: np.ndarray) -> Tuple[List[np.ndarray], float]:
    """Construct Lorentzian mirror reflections R_i(x) = x - 2 <x, n_i> n_i."""
    eta_mat = np.diag(ETA)
    refls: List[np.ndarray] = []
    max_err = 0.0
    for i in range(4):
        n = normals[i]
        nn = float(lorentz_inner(n, n))
        R = np.eye(4) - 2.0 * np.outer(n, ETA * n) / nn
        err_iso = float(np.max(np.abs(R.T @ eta_mat @ R - eta_mat)))
        err_inv = float(np.max(np.abs(R @ R - np.eye(4))))
        max_err = max(max_err, err_iso, err_inv)
        refls.append(R)
    return refls, max_err


def fundamental_vertex_v0(normals: np.ndarray) -> Tuple[np.ndarray, float]:
    """Exact fundamental vertex v_0 orthogonal to n_1, n_2, n_3 with <v_0, v_0> = -1."""
    constraints = normals[1:] * ETA[None, :]
    _, _, vt = np.linalg.svd(constraints)
    v0 = vt[-1].copy()
    if v0[0] < 0.0:
        v0 = -v0
    norm2 = float(lorentz_inner(v0, v0))
    if norm2 >= 0.0:
        raise RuntimeError(f"Fundamental vertex is not timelike: <v0, v0> = {norm2:.3e}")
    v0 /= math.sqrt(-norm2)
    orth_err = float(np.max(np.abs(constraints @ v0)))
    return v0, orth_err


def generate_stabilizer_s4(reflections: Sequence[np.ndarray], tol: float = 1e-8) -> List[np.ndarray]:
    """Generate the exact tetrahedral vertex stabilizer <R_1, R_2, R_3> = [3, 3] ~ S_4."""
    gens = [reflections[1], reflections[2], reflections[3]]

    def mat_key(M: np.ndarray) -> Tuple[int, ...]:
        return tuple(int(v) for v in np.round(M.ravel() / tol).astype(np.int64))

    eye = np.eye(4)
    seen: Set[Tuple[int, ...]] = {mat_key(eye)}
    group: List[np.ndarray] = [eye]
    queue: List[np.ndarray] = [eye]
    while queue:
        cur = queue.pop(0)
        for g in gens:
            nxt = cur @ g
            k = mat_key(nxt)
            if k not in seen:
                seen.add(k)
                group.append(nxt)
                queue.append(nxt)
    if len(group) != 24:
        raise RuntimeError(f"Expected S_4 stabilizer of order 24, got {len(group)}.")
    return group


def fundamental_neighbor_operators(
    reflections: Sequence[np.ndarray],
    stabilizer: Sequence[np.ndarray],
    v0: np.ndarray,
    tol: float = 1e-7,
) -> Tuple[List[np.ndarray], float]:
    """Find the 4 exact neighbor-step operators s_k @ R_0 sending v_0 to its 4 neighbors."""
    R0 = reflections[0]
    v1 = R0 @ v0
    d_edge = hyperboloid_distance(v0, v1)

    seen_pts: List[np.ndarray] = []
    step_ops: List[np.ndarray] = []
    for s in stabilizer:
        op = s @ R0
        u = op @ v0
        if all(np.linalg.norm(u - p) > tol for p in seen_pts):
            seen_pts.append(u)
            step_ops.append(op)
    if len(step_ops) != 4:
        raise RuntimeError(f"Expected 4 tetrahedral neighbor operators, got {len(step_ops)}.")
    for u in seen_pts:
        d = hyperboloid_distance(v0, u)
        if abs(d - d_edge) > 1e-9:
            raise RuntimeError(f"Neighbor distance mismatch: {d:.12f} vs {d_edge:.12f}")
    return step_ops, d_edge


def fundamental_heptagon(reflections: Sequence[np.ndarray], v0: np.ndarray, d_edge: float) -> List[np.ndarray]:
    """Exact simple 7-cycle [(R_0 R_1)^k v_0 for k in range(7)] of the {7, 3, 3} face."""
    rot = reflections[0] @ reflections[1]
    pts: List[np.ndarray] = []
    cur = v0.copy()
    for _ in range(7):
        pts.append(cur)
        cur = rot @ cur
    if np.linalg.norm(cur - v0) > 1e-8:
        raise RuntimeError("Fundamental heptagon failed to close under (R_0 R_1)^7.")
    for k in range(7):
        d = hyperboloid_distance(pts[k], pts[(k + 1) % 7])
        if abs(d - d_edge) > 1e-8:
            raise RuntimeError(f"Heptagon edge {k} distance mismatch: {d:.12f} vs {d_edge:.12f}")
    for i in range(7):
        for j in range(i + 1, 7):
            if np.linalg.norm(pts[i] - pts[j]) < 1e-6:
                raise RuntimeError("Fundamental heptagon has a repeated vertex.")
    return pts


def _initial_triad_at_v0(v0: np.ndarray) -> np.ndarray:
    """Build a right-handed orthonormal spacelike triad E_0 (4 x 3) tangent to H^3 at v_0."""
    seeds = [
        np.array([0.0, 1.0, 0.0, 0.0]),
        np.array([0.0, 0.0, 1.0, 0.0]),
        np.array([0.0, 0.0, 0.0, 1.0]),
    ]
    cols: List[np.ndarray] = []
    for s in seeds:
        w = s + float(lorentz_inner(v0, s)) * v0  # since <v0, v0> = -1
        for c in cols:
            w = w - float(lorentz_inner(c, w)) * c
        norm = math.sqrt(max(float(lorentz_inner(w, w)), 1e-15))
        cols.append(w / norm)
    E0 = np.column_stack(cols)
    if np.linalg.det(np.column_stack([v0, E0])) < 0.0:
        E0[:, 2] = -E0[:, 2]
    return E0


def _build_spin_connections(
    hyperboloid: np.ndarray,
    frames: np.ndarray,
    edges: Sequence[Tuple[int, int]],
) -> Dict[Tuple[int, int], np.ndarray]:
    """Compute exact geodesic parallel-transport SU(2) link matrices U_ij on all edges."""
    conn: Dict[Tuple[int, int], np.ndarray] = {}
    for i, j in edges:
        if i > j:
            i, j = j, i
        P_ij = parallel_transport_boost(hyperboloid[i], hyperboloid[j])
        R_ij = (frames[j].T * ETA[None, :]) @ (P_ij @ frames[i])
        u, _, vt = np.linalg.svd(R_ij)
        R_clean = u @ vt
        if np.linalg.det(R_clean) < 0.0:
            u[:, -1] = -u[:, -1]
            R_clean = u @ vt
        U_ij = so3_to_su2(R_clean)
        conn[(i, j)] = U_ij
        conn[(j, i)] = U_ij.conj().T
    return conn


def build_honeycomb_733_lattice(cfg: GG2Config = GG2Config()) -> HoneycombLattice:
    """Construct an exact finite patch of {7, 3, 3} via Lorentzian O(3, 1) reflections.

    Uses exact graph-distance BFS under the 4 tetrahedral neighbor operators
    g @ (s_k @ R_0), connects all vertex pairs at exact hyperbolic distance
    d_edge (cross-checked against BFS edges), extracts simple 7-gon faces via
    S_4-orbit images of [(R_0 R_1)^k v_0], and attaches exact geodesic SU(2)
    spin-connection link variables along every edge.
    """
    gram = coxeter_gram_733()
    normals, gram_err = factor_lorentz_normals(gram)
    refls, iso_err = build_reflections(normals)
    v0, v0_orth_err = fundamental_vertex_v0(normals)
    stabilizer = generate_stabilizer_s4(refls)
    step_ops, d_edge = fundamental_neighbor_operators(refls, stabilizer, v0, tol=cfg.tol_dedup)
    face0 = fundamental_heptagon(refls, v0, d_edge)

    coords: List[np.ndarray] = [v0]
    group_elems: List[np.ndarray] = [np.eye(4)]
    shells: List[int] = [0]
    bfs_edges_set: Set[Tuple[int, int]] = set()

    def find_vertex(pt: np.ndarray) -> Optional[int]:
        arr = np.asarray(coords, dtype=float)
        dists = np.linalg.norm(arr - pt[None, :], axis=1)
        idx = int(np.argmin(dists))
        return idx if dists[idx] < cfg.tol_dedup else None

    frontier = [0]
    for shell in range(1, cfg.n_shell + 1):
        new_frontier: List[int] = []
        for idx in frontier:
            g_cur = group_elems[idx]
            for op in step_ops:
                g_nxt = g_cur @ op
                p_nxt = g_nxt @ v0
                p_nxt = p_nxt / math.sqrt(max(-float(lorentz_inner(p_nxt, p_nxt)), 1e-15))
                if p_nxt[0] < 0.0:
                    p_nxt = -p_nxt
                existing = find_vertex(p_nxt)
                if existing is None:
                    if len(coords) >= cfg.max_vertices:
                        continue
                    existing = len(coords)
                    coords.append(p_nxt)
                    group_elems.append(g_nxt)
                    shells.append(shell)
                    new_frontier.append(existing)
                if existing != idx:
                    bfs_edges_set.add((min(idx, existing), max(idx, existing)))
        frontier = new_frontier
        if not frontier:
            break

    hyp = np.asarray(coords, dtype=float)
    n_v = len(hyp)

    dist_edges_set: Set[Tuple[int, int]] = set()
    for i in range(n_v):
        for j in range(i + 1, n_v):
            if abs(hyperboloid_distance(hyp[i], hyp[j]) - d_edge) < cfg.tol_edge:
                dist_edges_set.add((i, j))
    edges = sorted(dist_edges_set)
    bfs_edges = sorted(bfs_edges_set)

    faces_seen: Set[Tuple[int, ...]] = set()
    faces: List[List[int]] = []
    for g in group_elems:
        for s in stabilizer:
            gs = g @ s
            cycle: List[int] = []
            valid = True
            for p_ref in face0:
                q = gs @ p_ref
                idx = find_vertex(q)
                if idx is None:
                    valid = False
                    break
                cycle.append(idx)
            if valid and len(set(cycle)) == cfg.face_size:
                canon = tuple(sorted(cycle))
                if canon not in faces_seen:
                    faces_seen.add(canon)
                    faces.append(cycle)

    E0 = _initial_triad_at_v0(v0)
    frames = np.zeros((n_v, 4, 3), dtype=float)
    for i in range(n_v):
        if i == 0:
            frames[i] = E0
        else:
            frames[i] = parallel_transport_boost(v0, hyp[i]) @ E0

    spin_conn = _build_spin_connections(hyp, frames, edges)
    xyz = lorentz_to_poincare(hyp)

    return HoneycombLattice(
        hyperboloid=hyp,
        poincare=xyz,
        group_elements=group_elems,
        frames=frames,
        edges=edges,
        bfs_edges=bfs_edges,
        faces=faces,
        shells=np.asarray(shells, dtype=int),
        d_edge=d_edge,
        max_isometry_err=iso_err,
        gram_factor_err=gram_err,
        v0_orth_err=v0_orth_err,
        stabilizer_order=len(stabilizer),
        spin_conn=spin_conn,
    )


def honeycomb_diagnostics(lat: HoneycombLattice, cfg: GG2Config = GG2Config()) -> Dict[str, float]:
    """Exact geometric invariants gating downstream Blocks 3 and 4."""
    n = len(lat.poincare)
    deg = np.zeros(n, dtype=int)
    lengths_hyp = []
    lengths_b3 = []
    for i, j in lat.edges:
        deg[i] += 1
        deg[j] += 1
        lengths_hyp.append(hyperboloid_distance(lat.hyperboloid[i], lat.hyperboloid[j]))
        lengths_b3.append(float(poincare_distance(lat.poincare[i], lat.poincare[j])))
    max_shell = int(lat.shells.max()) if n else 0
    interior = lat.shells < max_shell if n else np.zeros(0, dtype=bool)
    lh = np.asarray(lengths_hyp, dtype=float) if lengths_hyp else np.zeros(1)
    lb = np.asarray(lengths_b3, dtype=float) if lengths_b3 else np.zeros(1)
    mismatch = len(set(lat.bfs_edges).symmetric_difference(set(lat.edges)))
    interior_deg4 = float(np.mean(deg[interior] == cfg.vertex_degree)) if interior.any() else 0.0
    face7_frac = (
        float(np.mean([len(f) == cfg.face_size and len(set(f)) == cfg.face_size for f in lat.faces]))
        if lat.faces
        else 0.0
    )
    spread = float(lh.max() - lh.min())
    return {
        "n_vertices": float(n),
        "n_interior": float(np.sum(interior)),
        "n_edges": float(len(lat.edges)),
        "n_faces": float(len(lat.faces)),
        "interior_degree4_fraction": interior_deg4,
        "face7_fraction": face7_frac,
        "exact_d_edge": float(lat.d_edge),
        "edge_length_mean": float(lh.mean()),
        "edge_length_spread": spread,
        "poincare_edge_spread": float(lb.max() - lb.min()),
        "bfs_vs_dist_edge_mismatch": float(mismatch),
        "gram_factor_err": float(lat.gram_factor_err),
        "max_isometry_err": float(lat.max_isometry_err),
        "v0_orth_err": float(lat.v0_orth_err),
        "stabilizer_order": float(lat.stabilizer_order),
        "max_poincare_radius": float(np.max(np.linalg.norm(lat.poincare, axis=1))) if n else 0.0,
        "geometry_pass": float(
            interior_deg4 == 1.0 and face7_frac == 1.0 and spread < cfg.tol_edge_spread and mismatch == 0
        ),
    }


# ---------------------------------------------------------------------------
# Block 2 — 3D lattice of interacting chiral bobbers + 1-defect/2D controls
# ---------------------------------------------------------------------------
def _orthonormal_axis_frame(axis: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Construct right-handed orthonormal triad (t1, t2, a) from unit axis a."""
    a = np.asarray(axis, dtype=float)
    a = a / max(float(np.linalg.norm(a)), 1e-15)
    ref = np.array([1.0, 0.0, 0.0]) if abs(a[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    t1 = ref - float(np.dot(ref, a)) * a
    t1 /= max(float(np.linalg.norm(t1)), 1e-15)
    t2 = np.cross(a, t1)
    return t1, t2, a


def single_bobber_vectors(
    positions: np.ndarray,
    center: np.ndarray,
    axis: np.ndarray,
    chirality: int = +1,
    radius: float = 0.25,
) -> np.ndarray:
    """Oriented 3D chiral bobber unit-vector field (Zhao-Yan-Dong minimal model).

    In the local orthonormal frame (t1, t2, a) centered at 'center':
    - for z_par < 0, each transverse slice carries a Bloch-type skyrmion whose
      core scale shrinks linearly to zero at the Bloch point (z_par = 0);
    - for z_par >= 0, the texture is uniform n = +a.
    When center = (0, 0, z_bp) and axis = +z, this reproduces GG1 identically.
    """
    p = np.asarray(positions, dtype=float)
    c = np.asarray(center, dtype=float)
    t1, t2, a = _orthonormal_axis_frame(axis)
    rel = p - c[None, :]
    x_loc = rel @ t1
    y_loc = rel @ t2
    z_loc = rel @ a
    rho = np.hypot(x_loc, y_loc)
    phi = np.arctan2(y_loc, x_loc)
    below = z_loc < 0.0
    depth = np.clip(-z_loc / radius, 0.0, 1.0)
    scale = np.where(below, radius * np.maximum(depth, 1e-6), radius)
    theta = np.pi * np.exp(-((rho / scale) ** 2))
    n_par = np.where(below, np.cos(theta), 1.0)
    n_perp = np.where(below, np.sin(theta), 0.0)
    az = phi + chirality * math.pi / 2.0
    vec = (
        (n_perp * np.cos(az))[:, None] * t1[None, :]
        + (n_perp * np.sin(az))[:, None] * t2[None, :]
        + n_par[:, None] * a[None, :]
    )
    norms = np.linalg.norm(vec, axis=1, keepdims=True)
    return vec / np.maximum(norms, 1e-12)


def defect_axis_for_vertex(lat: HoneycombLattice, vertex_idx: int) -> np.ndarray:
    """Zero-fitting local defect axis: +z at central v_0, radial direction elsewhere."""
    if vertex_idx == 0:
        return np.array([0.0, 0.0, 1.0], dtype=float)
    pos = lat.poincare[vertex_idx]
    norm = float(np.linalg.norm(pos))
    return pos / norm if norm > 1e-12 else np.array([0.0, 0.0, 1.0], dtype=float)


def multi_bobber_texture(
    positions: np.ndarray,
    centers: Sequence[np.ndarray],
    axes: Sequence[np.ndarray],
    cfg: GG2Config = GG2Config(),
) -> BobberField:
    """Superpose deviations (n_m - +z) of multiple oriented chiral bobbers."""
    p = np.asarray(positions, dtype=float)
    up = np.array([0.0, 0.0, 1.0], dtype=float)
    acc = np.zeros((len(p), 3), dtype=float)
    for c, a in zip(centers, axes):
        nm = single_bobber_vectors(p, c, a, chirality=cfg.bobber_chirality, radius=cfg.bobber_radius)
        acc += nm - up[None, :]
    vec = acc + up[None, :]
    norms = np.linalg.norm(vec, axis=1, keepdims=True)
    unit = np.where(norms > 1e-9, vec / np.maximum(norms, 1e-12), up[None, :])
    return BobberField(
        positions=p,
        vectors=unit,
        centers=[np.asarray(c, dtype=float) for c in centers],
        axes=[np.asarray(a, dtype=float) for a in axes],
    )


def select_defect_configurations(lat: HoneycombLattice) -> Dict[str, List[int]]:
    """Canonical zero-fitting defect configurations derived directly from {7, 3, 3}."""
    nbrs = sorted({j for i, j in lat.edges if i == 0} | {i for i, j in lat.edges if j == 0})
    configs: Dict[str, List[int]] = {
        "uniform_0": [],
        "single_1": [0],
    }
    if len(nbrs) >= 1:
        configs["pair_2"] = [0, nbrs[0]]
    if len(nbrs) >= 2:
        configs["triple_3"] = [0, nbrs[0], nbrs[1]]
    if len(nbrs) >= 3:
        configs["quad_4"] = [0, nbrs[0], nbrs[1], nbrs[2]]
    if len(nbrs) >= 4:
        configs["lattice_star_5"] = [0] + nbrs[:4]
    max_shell = int(lat.shells.max()) if len(lat.shells) else 0
    interior = sorted(int(i) for i in np.where(lat.shells < max_shell)[0])
    if len(interior) > 5:
        configs[f"lattice_interior_{len(interior)}"] = interior
    return configs


def _solid_angle(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    num = float(np.dot(a, np.cross(b, c)))
    den = 1.0 + float(np.dot(a, b)) + float(np.dot(b, c)) + float(np.dot(c, a))
    return 2.0 * math.atan2(num, den)


def compute_bloch_point_charge(
    field_fn,
    center: np.ndarray,
    sphere_radius: float = 0.05,
    n_theta: int = 24,
    n_phi: int = 48,
) -> float:
    """Berg-Lüscher topological charge Q_BP on a small sphere around 'center'."""
    thetas = np.linspace(0.0, math.pi, n_theta + 1)
    phis = np.linspace(0.0, 2.0 * math.pi, n_phi, endpoint=False)
    pts = []
    for th in thetas:
        for ph in phis:
            pts.append([
                center[0] + sphere_radius * math.sin(th) * math.cos(ph),
                center[1] + sphere_radius * math.sin(th) * math.sin(ph),
                center[2] + sphere_radius * math.cos(th),
            ])
    vecs = field_fn(np.asarray(pts, dtype=float)).reshape(n_theta + 1, n_phi, 3)
    omega = 0.0
    for i in range(n_theta):
        for j in range(n_phi):
            jn = (j + 1) % n_phi
            omega += _solid_angle(vecs[i, j], vecs[i + 1, j], vecs[i + 1, jn])
            omega += _solid_angle(vecs[i, j], vecs[i + 1, jn], vecs[i, jn])
    return omega / (4.0 * math.pi)


def skyrmion_number_slice(field_fn, z_val: float, half_width: float = 0.5, grid_n: int = 41) -> float:
    """Discrete Berg-Lüscher skyrmion number Q_sk on horizontal slice z = z_val."""
    xs = np.linspace(-half_width, half_width, grid_n)
    ys = np.linspace(-half_width, half_width, grid_n)
    gx, gy = np.meshgrid(xs, ys, indexing="ij")
    pts = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, z_val)], axis=1)
    vecs = field_fn(pts).reshape(grid_n, grid_n, 3)
    omega = 0.0
    for i in range(grid_n - 1):
        for j in range(grid_n - 1):
            omega += _solid_angle(vecs[i, j], vecs[i + 1, j], vecs[i + 1, j + 1])
            omega += _solid_angle(vecs[i, j], vecs[i + 1, j + 1], vecs[i, j + 1])
    return omega / (4.0 * math.pi)


def test_2d_vortex_projection(
    field_fn,
    z_values: Sequence[float],
    loop_radius: float = 0.15,
    n_loop: int = 72,
) -> Dict[str, float]:
    """Project 3D bobber along z and measure 2D in-plane vortex winding W."""
    ang = np.linspace(0.0, 2.0 * math.pi, n_loop, endpoint=False)
    loop_xy = np.stack([loop_radius * np.cos(ang), loop_radius * np.sin(ang)], axis=1)
    acc = np.zeros((n_loop, 2), dtype=float)
    for z in z_values:
        pts = np.concatenate([loop_xy, np.full((n_loop, 1), float(z))], axis=1)
        acc += field_fn(pts)[:, :2]
    phase = np.arctan2(acc[:, 1], acc[:, 0])
    dphi = np.angle(np.exp(1.0j * (np.roll(phase, -1) - phase)))
    winding = float(np.sum(dphi) / (2.0 * math.pi))
    return {
        "winding_W": winding,
        "u1_holonomy_phase_over_pi": float(winding % 2.0),
        "holonomy_rank": 1.0,
        "abelian_commutator_norm": 0.0,
    }


# ---------------------------------------------------------------------------
# Block 3 — SU(2) spin-connection Hamiltonian & non-Abelian Wilson loops
# ---------------------------------------------------------------------------
def build_lattice_hamiltonian(
    lat: HoneycombLattice,
    vertex_indices: Sequence[int],
    cfg: GG2Config = GG2Config(),
    use_spin_connection: bool = True,
    texture_override: Optional[np.ndarray] = None,
) -> np.ndarray:
    """Spin-1/2 tight-binding Hamiltonian on the {7, 3, 3} honeycomb (2N x 2N).

    H = -t sum_<ij> (|i><j| otimes U_ij + h.c.) + J sum_i |i><i| otimes (n(x_i) . sigma).
    Setting use_spin_connection=False enforces flat U_ij = I_2 (ablation control).
    """
    n = len(lat.poincare)
    sx, sy, sz = _pauli()
    eye2 = np.eye(2, dtype=complex)
    H = np.zeros((2 * n, 2 * n), dtype=complex)

    for i, j in lat.edges:
        U_ij = lat.spin_conn[(i, j)] if use_spin_connection else eye2
        H[2 * i:2 * i + 2, 2 * j:2 * j + 2] -= cfg.hopping_t * U_ij
        H[2 * j:2 * j + 2, 2 * i:2 * i + 2] -= cfg.hopping_t * U_ij.conj().T

    if texture_override is not None:
        tex = np.asarray(texture_override, dtype=float)
    elif len(vertex_indices) > 0:
        centers = [lat.poincare[idx] for idx in vertex_indices]
        axes = [defect_axis_for_vertex(lat, idx) for idx in vertex_indices]
        tex = multi_bobber_texture(lat.poincare, centers, axes, cfg).vectors
    else:
        tex = np.tile([0.0, 0.0, 1.0], (n, 1))

    for i in range(n):
        H[2 * i:2 * i + 2, 2 * i:2 * i + 2] += cfg.coupling_J * (
            tex[i, 0] * sx + tex[i, 1] * sy + tex[i, 2] * sz
        )
    return H


def _polar_unitary(M: np.ndarray) -> np.ndarray:
    u, _, vt = np.linalg.svd(M)
    return u @ vt


def faces_through_basepoint(lat: HoneycombLattice, basepoint: int = 0) -> List[List[int]]:
    """Return all simple 7-gon faces containing 'basepoint', rotated to start there."""
    out: List[List[int]] = []
    for face in lat.faces:
        if basepoint in face:
            k = face.index(basepoint)
            out.append(face[k:] + face[:k])
    return out


def bare_su2_face_holonomy(lat: HoneycombLattice, cycle: Sequence[int]) -> np.ndarray:
    """Path-ordered product of bare SU(2) hyperbolic spin-connection links around a 7-gon."""
    W = np.eye(2, dtype=complex)
    m = len(cycle)
    for k in range(m):
        i = cycle[k]
        j = cycle[(k + 1) % m]
        W = lat.spin_conn[(i, j)] @ W
    return W


def occupied_subspace_face_holonomy(P_occ: np.ndarray, cycle: Sequence[int]) -> np.ndarray:
    """Gauge-invariant 2x2 occupied-subspace Wilson loop around a closed 7-gon face."""
    W = np.eye(2, dtype=complex)
    m = len(cycle)
    for k in range(m):
        i = cycle[k]
        j = cycle[(k + 1) % m]
        block = P_occ[2 * j:2 * j + 2, 2 * i:2 * i + 2]
        W = _polar_unitary(block) @ W
    return W


def _rotate_xy(vec: np.ndarray, angle: float) -> np.ndarray:
    c, s = math.cos(angle), math.sin(angle)
    return np.array([c * vec[0] - s * vec[1], s * vec[0] + c * vec[1], vec[2]], dtype=float)


def _adiabatic_wilson_loop(frames: Sequence[np.ndarray]) -> np.ndarray:
    U = np.eye(frames[0].shape[1], dtype=complex)
    n = len(frames)
    for k in range(n):
        m = frames[k].conj().T @ frames[(k + 1) % n]
        U = U @ _polar_unitary(m)
    return U


def compute_parameter_holonomy(
    lat: HoneycombLattice,
    vertex_indices: Sequence[int],
    loop: str,
    cfg: GG2Config = GG2Config(),
    use_spin_connection: bool = True,
) -> np.ndarray:
    """Adiabatic Berry-Wilczek-Zee U(2) holonomy in the mid-spectrum subspace.

    - For M == 0: uniform background (trivial control).
    - For M == 1: azimuth rotation of the single bobber around its axis.
    - For M >= 2: loop='orbit' orbits the last defect around the first;
      loop='exchange' exchanges the first two defects along half-circles.
    """
    frames: List[np.ndarray] = []
    steps = cfg.loop_steps
    base_centers = [lat.poincare[idx].copy() for idx in vertex_indices]
    base_axes = [defect_axis_for_vertex(lat, idx) for idx in vertex_indices]

    for s in range(steps):
        a = 2.0 * math.pi * s / steps
        if len(base_centers) == 0:
            H = build_lattice_hamiltonian(lat, [], cfg, use_spin_connection=use_spin_connection)
        elif len(base_centers) == 1:
            rot_ang = a if loop == "orbit" else 0.5 * a
            raw = single_bobber_vectors(
                lat.poincare, base_centers[0], base_axes[0],
                chirality=cfg.bobber_chirality, radius=cfg.bobber_radius,
            )
            tex = np.array([_rotate_xy(v, rot_ang) for v in raw], dtype=float)
            H = build_lattice_hamiltonian(
                lat, [], cfg, use_spin_connection=use_spin_connection, texture_override=tex,
            )
        else:
            moved = [c.copy() for c in base_centers]
            if loop == "orbit":
                rel = moved[-1] - moved[0]
                rad = float(np.hypot(rel[0], rel[1])) or 0.1
                a0 = math.atan2(rel[1], rel[0])
                moved[-1][0] = moved[0][0] + rad * math.cos(a0 + a)
                moved[-1][1] = moved[0][1] + rad * math.sin(a0 + a)
            elif loop == "exchange":
                mid = 0.5 * (moved[0] + moved[1])
                half = 0.5 * (moved[1] - moved[0])
                rh = _rotate_xy(half, 0.5 * a)
                moved[0], moved[1] = mid - rh, mid + rh
            else:
                raise ValueError(f"Unknown parameter loop: {loop}")
            tex = multi_bobber_texture(lat.poincare, moved, base_axes, cfg).vectors
            H = build_lattice_hamiltonian(
                lat, [], cfg, use_spin_connection=use_spin_connection, texture_override=tex,
            )
        _, evecs = sla.eigh(H)
        start = evecs.shape[1] // 2 - cfg.holonomy_rank // 2
        frames.append(evecs[:, start:start + cfg.holonomy_rank])
    return _adiabatic_wilson_loop(frames)


# ---------------------------------------------------------------------------
# Block 4 — Emergent KMS state, excess entropy, Peschel MI, modular flow
# ---------------------------------------------------------------------------
def _von_neumann_entropy_from_evals(p: np.ndarray) -> float:
    p_pos = p[p > 1e-15]
    return float(-np.sum(p_pos * np.log(p_pos)))


def kms_density_matrix(H: np.ndarray, beta: float) -> Tuple[np.ndarray, float]:
    """Single-particle thermal KMS matrix rho(beta) = exp(-beta H) / Z and S(rho)."""
    evals, evecs = sla.eigh(H)
    w = np.exp(-beta * (evals - evals.min()))
    w /= w.sum()
    rho = (evecs * w[None, :]) @ evecs.conj().T
    return rho, _von_neumann_entropy_from_evals(w)


def fermion_correlation_matrix(H: np.ndarray, beta: float) -> np.ndarray:
    """Free-fermion KMS two-point correlation matrix C(beta) = (1 + exp(beta H))^{-1}."""
    evals, evecs = sla.eigh(H)
    x = np.clip(beta * evals, -500.0, 500.0)
    occ = 1.0 / (1.0 + np.exp(x))
    return (evecs * occ[None, :]) @ evecs.conj().T


def peschel_entropy(C_sub: np.ndarray) -> float:
    """Exact free-fermion entropy S_F(A) = -Tr[C_A log C_A + (1 - C_A) log(1 - C_A)]."""
    occ = np.clip(np.linalg.eigvalsh(C_sub), 1e-15, 1.0 - 1e-15)
    return float(-np.sum(occ * np.log(occ) + (1.0 - occ) * np.log(1.0 - occ)))


def balanced_bipartition(lat: HoneycombLattice, vertex_indices: Sequence[int]) -> Tuple[List[int], List[int]]:
    """Split vertices into two balanced halves anchored by the first two defects (or x-axis)."""
    n = len(lat.poincare)
    if len(vertex_indices) >= 2:
        c0 = lat.poincare[vertex_indices[0]]
        c1 = lat.poincare[vertex_indices[1]]
        scores = np.linalg.norm(lat.poincare - c0[None, :], axis=1) - np.linalg.norm(
            lat.poincare - c1[None, :], axis=1
        )
    else:
        scores = lat.poincare[:, 0]
    order = np.argsort(scores)
    half = n // 2
    return sorted(int(i) for i in order[:half]), sorted(int(i) for i in order[half:])


def modular_flow_commutator(H: np.ndarray, beta: float, site_a: int, site_b: int) -> float:
    """KMS modular-flow non-commutativity ||[S_z(a), sigma_1(S_z(b))]||_F at t = 1."""
    n = H.shape[0] // 2
    evals, evecs = sla.eigh(H)
    phase = np.exp(1.0j * beta * evals)
    U_mod = (evecs * phase[None, :]) @ evecs.conj().T
    Oa = np.zeros((2 * n, 2 * n), dtype=complex)
    Ob = np.zeros((2 * n, 2 * n), dtype=complex)
    Oa[2 * site_a, 2 * site_a] = 1.0
    Oa[2 * site_a + 1, 2 * site_a + 1] = -1.0
    Ob[2 * site_b, 2 * site_b] = 1.0
    Ob[2 * site_b + 1, 2 * site_b + 1] = -1.0
    Ob_flow = U_mod @ Ob @ U_mod.conj().T
    return float(np.linalg.norm(Oa @ Ob_flow - Ob_flow @ Oa, ord="fro"))


def evaluate_configuration(
    lat: HoneycombLattice,
    name: str,
    vertex_indices: Sequence[int],
    face_loops: Sequence[List[int]],
    cfg: GG2Config,
    use_spin_connection: bool,
    rho0_cache: Dict[float, Tuple[np.ndarray, float]],
    single_S_cache: Dict[Tuple[int, float], float],
) -> Dict[str, float]:
    """Run Blocks 3 and 4 for one defect configuration and spin-connection mode."""
    H = build_lattice_hamiltonian(lat, vertex_indices, cfg, use_spin_connection=use_spin_connection)
    evals, evecs = sla.eigh(H)
    occ_mask = evals < 0.0
    if not np.any(occ_mask):
        occ_mask = np.arange(len(evals)) < (len(evals) // 2)
    V_occ = evecs[:, occ_mask]
    P_occ = V_occ @ V_occ.conj().T

    face_comm = 0.0
    bare_comm = 0.0
    if len(face_loops) >= 2:
        W_f1 = occupied_subspace_face_holonomy(P_occ, face_loops[0])
        W_f2 = occupied_subspace_face_holonomy(P_occ, face_loops[1])
        face_comm = float(np.linalg.norm(W_f1 @ W_f2 - W_f2 @ W_f1, ord="fro"))
        if use_spin_connection:
            B1 = bare_su2_face_holonomy(lat, face_loops[0])
            B2 = bare_su2_face_holonomy(lat, face_loops[1])
            bare_comm = float(np.linalg.norm(B1 @ B2 - B2 @ B1, ord="fro"))

    U1 = compute_parameter_holonomy(lat, vertex_indices, "orbit", cfg, use_spin_connection=use_spin_connection)
    U2 = compute_parameter_holonomy(lat, vertex_indices, "exchange", cfg, use_spin_connection=use_spin_connection)
    param_comm = float(np.linalg.norm(U1 @ U2 - U2 @ U1, ord="fro"))

    out: Dict[str, float] = {
        "n_defects": float(len(vertex_indices)),
        "use_spin_conn": float(use_spin_connection),
        "bare_su2_face_comm_F": bare_comm,
        "occ_face_comm_F": face_comm,
        "param_loop_comm_F": param_comm,
        "non_abelian_flag": float(max(face_comm, param_comm) > cfg.tol_commutator),
    }

    part_a, part_b = balanced_bipartition(lat, vertex_indices)
    idx_a = np.concatenate([[2 * i, 2 * i + 1] for i in part_a])
    idx_b = np.concatenate([[2 * i, 2 * i + 1] for i in part_b])
    site_a = vertex_indices[0] if len(vertex_indices) >= 1 else part_a[0]
    site_b = vertex_indices[1] if len(vertex_indices) >= 2 else part_b[0]

    for beta in cfg.beta_grid:
        rho_int, S_int = kms_density_matrix(H, beta)
        rho0, S0 = rho0_cache[beta]
        S_add = S0 + sum(single_S_cache[(v_idx, beta)] - S0 for v_idx in vertex_indices)
        dS_kms = S_int - S_add

        C = fermion_correlation_matrix(H, beta)
        S_fa = peschel_entropy(C[np.ix_(idx_a, idx_a)])
        S_fb = peschel_entropy(C[np.ix_(idx_b, idx_b)])
        S_fab = peschel_entropy(C)
        mi_f = max(S_fa + S_fb - S_fab, 0.0)

        rho_comm = float(np.linalg.norm(rho_int @ rho0 - rho0 @ rho_int, ord="fro"))
        mod_comm = modular_flow_commutator(H, beta, site_a, site_b)

        btag = f"{beta:g}"
        out[f"dS_kms_b{btag}"] = dS_kms
        out[f"mi_fermion_b{btag}"] = mi_f
        out[f"rho_comm_b{btag}"] = rho_comm
        out[f"mod_comm_b{btag}"] = mod_comm
    return out


# ---------------------------------------------------------------------------
# Block 5 — Planned 4-panel main and Rainbow diagnostic figures
# ---------------------------------------------------------------------------
def generate_figures(
    lat: HoneycombLattice,
    configs: Dict[str, List[int]],
    results_su2: Dict[str, Dict[str, float]],
    results_flat: Dict[str, Dict[str, float]],
    qsk: Sequence[Tuple[float, float]],
    q_bp: float,
    proj: Dict[str, float],
    cfg: GG2Config,
) -> Tuple[str, str]:
    """Generate 4-panel main figure and 4-panel Rainbow diagnostic figure."""
    main_path = os.path.join(HERE, cfg.fig_main_name)
    rainbow_path = os.path.join(HERE, cfg.fig_rainbow_name)
    max_shell = int(lat.shells.max()) if len(lat.shells) else 0
    interior = lat.shells < max_shell

    # --- Main 4-panel figure ---
    fig = plt.figure(figsize=(13, 10))

    ax1 = fig.add_subplot(2, 2, 1, projection="3d")
    for i, j in lat.edges:
        p, q = lat.poincare[i], lat.poincare[j]
        ax1.plot([p[0], q[0]], [p[1], q[1]], [p[2], q[2]], color="0.65", lw=0.7, alpha=0.7)
    ax1.scatter(
        lat.poincare[~interior, 0], lat.poincare[~interior, 1], lat.poincare[~interior, 2],
        c="#7f8c8d", s=18, label="Boundary shell",
    )
    ax1.scatter(
        lat.poincare[interior, 0], lat.poincare[interior, 1], lat.poincare[interior, 2],
        c="#c0392b", s=42, label="Interior deg-4 (bobber sites)",
    )
    ax1.set_title("{7, 3, 3} Lattice in Poincaré Ball B³")
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax1.set_zlabel("z")
    ax1.legend(fontsize=8, loc="upper left")

    ax2 = fig.add_subplot(2, 2, 2)
    deg = np.zeros(len(lat.poincare), dtype=int)
    for i, j in lat.edges:
        deg[i] += 1
        deg[j] += 1
    bins = np.arange(0.5, max(int(deg.max()), 5) + 1.5, 1.0)
    ax2.hist(deg[interior], bins=bins, alpha=0.85, color="#c0392b", label=f"Interior ({int(interior.sum())})")
    ax2.hist(deg[~interior], bins=bins, alpha=0.55, color="#7f8c8d", label=f"Boundary ({int((~interior).sum())})")
    ax2.axvline(4.0, color="k", ls="--", lw=1.0, label="Exact deg = 4")
    ax2.set_title(f"Degree Check ({len(lat.edges)} edges, {len(lat.faces)} 7-gon faces)")
    ax2.set_xlabel("Vertex degree")
    ax2.set_ylabel("Count")
    ax2.legend(fontsize=8)

    ax3 = fig.add_subplot(2, 2, 3)
    names = list(configs.keys())
    x = np.arange(len(names))
    eps = 1e-17
    f_su2 = [max(results_su2[k]["occ_face_comm_F"], eps) for k in names]
    f_flt = [max(results_flat[k]["occ_face_comm_F"], eps) for k in names]
    p_su2 = [max(results_su2[k]["param_loop_comm_F"], eps) for k in names]
    ax3.semilogy(x, f_su2, "o-", color="#2980b9", label="7-gon face (SU(2) conn)")
    ax3.semilogy(x, f_flt, "s--", color="#e67e22", label="7-gon face (flat I₂)")
    ax3.semilogy(x, p_su2, "^:", color="#8e44ad", label="Param loops (SU(2) conn)")
    ax3.axhline(cfg.tol_commutator, color="k", ls=":", lw=0.9, label="Threshold 10⁻⁶")
    ax3.set_xticks(x)
    ax3.set_xticklabels(names, rotation=28, ha="right", fontsize=8)
    ax3.set_ylabel("‖[W₁, W₂]‖_F")
    ax3.set_title("Non-Abelian Holonomy Commutators")
    ax3.legend(fontsize=7.5)

    ax4 = fig.add_subplot(2, 2, 4)
    betas = np.asarray(cfg.beta_grid, dtype=float)
    for k in names:
        if len(configs[k]) >= 2:
            ds_vals = [results_su2[k][f"dS_kms_b{b:g}"] for b in betas]
            mi_vals = [results_su2[k][f"mi_fermion_b{b:g}"] for b in betas]
            ax4.plot(betas, ds_vals, "o-", lw=1.3, label=f"ΔS {k}")
            ax4.plot(betas, mi_vals, "--", lw=1.0, alpha=0.8, label=f"I_F {k}")
    ax4.axhline(0.0, color="k", lw=0.7)
    ax4.set_xlabel("β")
    ax4.set_ylabel("ΔS_KMS(β),  I_F(A:B; β)")
    ax4.set_title("Emergent KMS Excess Entropy & Mutual Info")
    ax4.legend(fontsize=6.8, ncol=2)

    fig.tight_layout()
    fig.savefig(main_path, dpi=150)
    plt.close(fig)

    # --- 4-panel Rainbow diagnostic figure ---
    fig2, axes = plt.subplots(2, 2, figsize=(12.5, 9.5))

    largest_key = names[-1]
    largest_idx = configs[largest_key]
    grid = np.linspace(-0.55, 0.55, 45)
    gx, gy = np.meshgrid(grid, grid, indexing="ij")
    slice_pts = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, -0.05)], axis=1)
    centers = [lat.poincare[i] for i in largest_idx]
    ax_list = [defect_axis_for_vertex(lat, i) for i in largest_idx]
    fld = multi_bobber_texture(slice_pts, centers, ax_list, cfg).vectors.reshape(45, 45, 3)
    az = np.arctan2(fld[:, :, 1], fld[:, :, 0])
    im1 = axes[0, 0].imshow(
        az.T, origin="lower", extent=[-0.55, 0.55, -0.55, 0.55],
        cmap="hsv", vmin=-math.pi, vmax=math.pi,
    )
    step = 4
    axes[0, 0].quiver(
        gx[::step, ::step], gy[::step, ::step],
        fld[::step, ::step, 0], fld[::step, ::step, 1],
        color="k", scale=22, width=0.004,
    )
    fig2.colorbar(im1, ax=axes[0, 0], label="azimuth φ (rad)")
    axes[0, 0].set_title(f"2D Slice (z = −0.05): {largest_key}")
    axes[0, 0].set_xlabel("x")
    axes[0, 0].set_ylabel("y")

    zs = [z for z, _ in qsk]
    qs = [q for _, q in qsk]
    axes[0, 1].plot(zs, qs, "o-", color="#2c3e50", lw=1.6)
    axes[0, 1].axvline(0.0, color="#c0392b", ls="--", label="z_BP = 0")
    axes[0, 1].set_title(f"1-Defect Control: Q_BP = {q_bp:.4f}, W = {proj['winding_W']:.2f}")
    axes[0, 1].set_xlabel("z")
    axes[0, 1].set_ylabel("Q_sk(z)")
    axes[0, 1].legend(fontsize=8)

    for k in names:
        Hk = build_lattice_hamiltonian(lat, configs[k], cfg, use_spin_connection=True)
        ev = np.linalg.eigvalsh(Hk)
        axes[1, 0].plot(np.linspace(0, 1, len(ev)), ev, lw=1.2, label=k)
    axes[1, 0].set_title("Energy Spectra (SU(2) spin connection)")
    axes[1, 0].set_xlabel("Normalized level index")
    axes[1, 0].set_ylabel("E / t")
    axes[1, 0].legend(fontsize=7.5)

    H_full = build_lattice_hamiltonian(lat, largest_idx, cfg, use_spin_connection=True)
    C_full = fermion_correlation_matrix(H_full, 1.0)
    n_v = len(lat.poincare)
    C_site = np.zeros((n_v, n_v), dtype=float)
    for i in range(n_v):
        for j in range(n_v):
            C_site[i, j] = float(np.linalg.norm(C_full[2 * i:2 * i + 2, 2 * j:2 * j + 2], ord="fro"))
    im4 = axes[1, 1].imshow(C_site, origin="lower", cmap="turbo")
    fig2.colorbar(im4, ax=axes[1, 1], label="‖C_ij(β = 1)‖_F")
    axes[1, 1].set_title(f"Thermal Correlation Rainbow: {largest_key}")
    axes[1, 1].set_xlabel("Vertex index j")
    axes[1, 1].set_ylabel("Vertex index i")

    fig2.tight_layout()
    fig2.savefig(rainbow_path, dpi=150)
    plt.close(fig2)
    return main_path, rainbow_path


# ---------------------------------------------------------------------------
# Dry-check summary and explicit --run entry point
# ---------------------------------------------------------------------------
def describe_plan(cfg: GG2Config = GG2Config()) -> str:
    """Return a text summary of the fixed parameters and planned blocks (no computation)."""
    return "\n".join([
        "Bridge GG2 — skeleton (reserved, NOT run yet)",
        f"  Schlaefli symbol:       {cfg.schlafli} (exact O(3,1) Coxeter reflection, deg = {cfg.vertex_degree})",
        f"  Graph-distance shells:  n_shell = {cfg.n_shell} (max_vertices = {cfg.max_vertices})",
        f"  Couplings:              t = {cfg.hopping_t}, J = {cfg.coupling_J} (zero fitting)",
        f"  Bobber parameters:      chirality = {cfg.bobber_chirality:+d}, radius = {cfg.bobber_radius}",
        f"  Holonomy:               rank = {cfg.holonomy_rank}, loop_steps = {cfg.loop_steps}",
        f"  KMS beta grid:          {cfg.beta_grid}",
        f"  Thresholds:             edge_spread < {cfg.tol_edge_spread:.0e}, comm > {cfg.tol_commutator:.0e}, dS_KMS > {cfg.tol_kms_excess:.0e}",
        f"  Exact (7, 3) face area: pi/3 = {cfg.exact_face_area:.6f} (Gauss-Bonnet check)",
        "  Planned blocks:",
        "    1. Exact Lorentzian O(3,1) {7,3,3} lattice (degree 4, uniform d_edge, simple 7-gons)",
        "    2. 3D lattice of interacting chiral bobbers (0, 1, 2, 3, 4, star-5, interior-17) + 2D control",
        "    3. Non-Abelian SU(2) spin-connection & Wilson-loop commutators (flat I_2 ablation vs SU(2))",
        "    4. Emergent KMS excess entropy dS_KMS, Peschel mutual info I_F(A:B), modular-flow commutator",
        f"    5. Figures: {cfg.fig_main_name}, {cfg.fig_rainbow_name}; log: {cfg.log_name}",
        "  Calculations run ONLY when invoked with --run after explicit user approval.",
    ])


def run_experiment(cfg: GG2Config = GG2Config()) -> None:
    """Execute all numerical blocks (call ONLY after explicit green light)."""
    lines: List[str] = ["Bridge GG2 run"]

    lat = build_honeycomb_733_lattice(cfg)
    diag = honeycomb_diagnostics(lat, cfg)
    lines.append("Block 1: " + ", ".join(f"{k} = {v:.10g}" for k, v in diag.items()))
    if diag["geometry_pass"] < 0.5:
        lines.append("WARNING: Block 1 geometry gate failed; interpret Blocks 3-4 with caution.")

    fn1 = lambda pts: single_bobber_vectors(
        pts, np.array([0.0, 0.0, 0.0]), np.array([0.0, 0.0, 1.0]),
        chirality=cfg.bobber_chirality, radius=cfg.bobber_radius,
    )
    q_bp = compute_bloch_point_charge(fn1, np.array([0.0, 0.0, 0.0]))
    zs = np.linspace(-0.30, 0.30, 9)
    qsk = [(float(z), float(skyrmion_number_slice(fn1, float(z)))) for z in zs]
    proj = test_2d_vortex_projection(fn1, zs)
    lines.append(
        f"Block 2 (1-defect control): Q_BP = {q_bp:.6f}; Q_sk(z) = "
        + ", ".join(f"({z:.3f}, {q:.3f})" for z, q in qsk)
    )
    lines.append("Block 2 (2D projection): " + ", ".join(f"{k} = {v:.6g}" for k, v in proj.items()))

    configs = select_defect_configurations(lat)
    face_loops = faces_through_basepoint(lat, 0)
    lines.append(f"Face loops sharing v_0: {len(face_loops)}")

    results_su2: Dict[str, Dict[str, float]] = {}
    results_flat: Dict[str, Dict[str, float]] = {}

    for mode_label, use_conn, store in [
        ("SU(2) spin-conn", True, results_su2),
        ("flat I_2 ablation", False, results_flat),
    ]:
        H0 = build_lattice_hamiltonian(lat, [], cfg, use_spin_connection=use_conn)
        rho0_cache = {b: kms_density_matrix(H0, b) for b in cfg.beta_grid}
        unique_sites = sorted({i for idxs in configs.values() for i in idxs})
        single_S_cache: Dict[Tuple[int, float], float] = {}
        for v_idx in unique_sites:
            Hs = build_lattice_hamiltonian(lat, [v_idx], cfg, use_spin_connection=use_conn)
            for b in cfg.beta_grid:
                _, Ss = kms_density_matrix(Hs, b)
                single_S_cache[(v_idx, b)] = Ss

        for name, idxs in configs.items():
            res = evaluate_configuration(
                lat, name, idxs, face_loops, cfg, use_conn, rho0_cache, single_S_cache,
            )
            store[name] = res
            lines.append(
                f"Blocks 3-4 [{mode_label}] ({name}, M={len(idxs)}): "
                + ", ".join(f"{k} = {v:.6g}" for k, v in res.items())
            )

    main_path, rainbow_path = generate_figures(
        lat, configs, results_su2, results_flat, qsk, q_bp, proj, cfg,
    )
    lines.append(f"Figures: {os.path.basename(main_path)}, {os.path.basename(rainbow_path)}")
    text = "\n".join(lines)
    print(text)
    with open(os.path.join(HERE, cfg.log_name), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Bridge GG2 skeleton (reserved, not run yet).")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true", help="print plan and fixed parameters only (default)")
    group.add_argument("--run", action="store_true", help="execute numerical blocks (only after green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment(GG2Config())
    else:
        print(describe_plan(GG2Config()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
