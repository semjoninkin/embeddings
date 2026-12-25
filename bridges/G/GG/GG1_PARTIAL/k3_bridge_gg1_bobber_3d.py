#!/usr/bin/env python3
"""Bridge GG1 — 3D chiral bobber in the {7, 3, 3} honeycomb.

Hypothesis (reserved, not run): a minimal model on a finite patch of the 3D
hyperbolic honeycomb {7, 3, 3} reproduces a single 3D chiral bobber with an
internal Bloch point (Q_BP = ±1); its 2D projection collapses into an ordinary
vortex with winding W = +1 (360°) and strictly Abelian U(1) holonomy; and a
configuration of 2–3 such defects in a common 3D patch may generate non-Abelian
monodromy ‖[U_1, U_2]‖_F > 0 together with an emergent KMS state
ρ(β) = exp(−β H) / Z from the defect-defect interaction.

Parent hypothesis: Bridge GG (G/GG/bridge_gg_page.md).
Reference: Zhao–Yan–Dong, arXiv:2607.04266 (chiral bobber).

Status: SKELETON. Importing this module performs no computation. Running the
file without flags (or with --dry-check) only prints the plan and the fixed
parameters. Numerical blocks execute only with the explicit --run flag, which
must not be used before a green light from the user.

All parameters are fixed geometric / minimal-model definitions (zero fitting).
The script is self-contained: standard library, numpy, scipy and matplotlib.
"""

from __future__ import annotations

import argparse
import math
import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
import scipy
import scipy.linalg as sla

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# Fixed configuration (zero fitting parameters)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class GG1Config:
    """Fixed geometric and minimal-model constants for Bridge GG1."""

    schlafli: Tuple[int, int, int] = (7, 3, 3)
    # Size truncation: graph-distance shells from the central vertex.
    n_shell: int = 3
    # Minimal-model couplings in units of the edge hopping t = 1.
    hopping_t: float = 1.0
    coupling_J: float = 1.0
    # Bobber geometry: Bloch point at the middle of the patch along the axis.
    bloch_point_fraction: float = 0.5
    bobber_chirality: int = +1
    # Dimension of the degenerate subspace tracked by the holonomy.
    holonomy_rank: int = 2
    # Steps discretising each loop in parameter space.
    loop_steps: int = 48
    # Fixed geometric grid of inverse temperatures for the KMS diagnostic.
    beta_grid: Tuple[float, ...] = (0.25, 0.5, 1.0, 2.0, 4.0)
    # Numerical tolerances for pass/fail decisions.
    tol_integer: float = 0.05
    tol_commutator: float = 1e-6
    log_name: str = "bridge_gg1_run.txt"
    fig_main_name: str = "bridge_gg1_bobber_3d.png"
    fig_rainbow_name: str = "bridge_gg1_rainbow.png"

    @property
    def vertex_degree(self) -> int:
        """Vertex figure {3, 3} is a tetrahedron, so every vertex has degree 4."""
        return 4

    @property
    def face_size(self) -> int:
        return self.schlafli[0]


@dataclass
class HoneycombPatch:
    """Finite patch of {7, 3, 3} embedded in the Poincaré ball."""

    vertices: np.ndarray                      # (N, 3), ‖x‖ < 1
    edges: List[Tuple[int, int]] = field(default_factory=list)
    faces: List[List[int]] = field(default_factory=list)
    shells: np.ndarray = field(default_factory=lambda: np.zeros(0, dtype=int))


@dataclass
class BobberField:
    """Unit-vector texture n(x) sampled on given positions."""

    positions: np.ndarray                     # (N, 3)
    vectors: np.ndarray                       # (N, 3), ‖n‖ = 1
    z_bp: float = 0.0
    axis_xy: Tuple[float, float] = (0.0, 0.0)


# ---------------------------------------------------------------------------
# Hyperbolic geometry helpers (Poincaré ball B³)
# ---------------------------------------------------------------------------
def poincare_distance(u: np.ndarray, v: np.ndarray) -> np.ndarray:
    """d(u, v) = arcosh(1 + 2‖u − v‖² / ((1 − ‖u‖²)(1 − ‖v‖²)))."""
    u = np.asarray(u, dtype=float)
    v = np.asarray(v, dtype=float)
    num = 2.0 * np.sum((u - v) ** 2, axis=-1)
    den = (1.0 - np.sum(u ** 2, axis=-1)) * (1.0 - np.sum(v ** 2, axis=-1))
    return np.arccosh(np.maximum(1.0 + num / den, 1.0))


def lorentz_to_poincare(x: np.ndarray) -> np.ndarray:
    """Hyperboloid point (x0, x1, x2, x3), −x0² + x1² + x2² + x3² = −1, to B³."""
    x = np.asarray(x, dtype=float)
    return x[..., 1:] / (x[..., :1] + 1.0)


def coxeter_gram_733() -> np.ndarray:
    """Gram matrix G_ij = −cos(π / m_ij) of the Coxeter group [7, 3, 3]."""
    m = np.array(
        [
            [1, 7, 2, 2],
            [7, 1, 3, 2],
            [2, 3, 1, 3],
            [2, 2, 3, 1],
        ],
        dtype=float,
    )
    return -np.cos(np.pi / m)


# ---------------------------------------------------------------------------
# Block 1 — finite {7, 3, 3} patch
# ---------------------------------------------------------------------------
def build_honeycomb_733_patch(cfg: GG1Config = GG1Config()) -> HoneycombPatch:
    """Construct a finite {7, 3, 3} patch in the Poincaré ball.

    Reflection representation of the Coxeter group [7, 3, 3] in the Lorentz
    model: mirror normals come from a signature-aware factorisation of the Gram
    matrix. Vertices are the orbit of the point fixed by mirrors 1, 2, 3, kept
    within ``cfg.n_shell`` shells of the breadth-first orbit; edges join
    vertices related by mirror 0; faces are 7-cycles of ⟨M_0, M_1⟩. The result
    must pass ``honeycomb_diagnostics`` (degree 4, heptagonal faces, equal
    hyperbolic edge lengths) before any further block is interpreted.
    """
    gram = coxeter_gram_733()
    if np.sum(np.linalg.eigvalsh(gram) < 0) != 1:
        raise RuntimeError("Gram matrix of [7, 3, 3] is not of hyperbolic signature (3, 1).")

    signs = np.array([-1.0, 1.0, 1.0, 1.0])
    w, v = np.linalg.eigh(gram)
    order = np.argsort(w)                      # negative eigenvalue first
    w, v = w[order], v[:, order]
    normals = np.sqrt(np.abs(w))[None, :] * v   # row i: normal of mirror i

    reflections = []
    for i in range(4):
        n = normals[i]
        nn = float(np.sum(signs * n * n))
        reflections.append(np.eye(4) - 2.0 * np.outer(n, signs * n) / nn)

    # Base vertex: Lorentz-orthogonal to normals 1, 2, 3.
    _, _, vt = np.linalg.svd(normals[1:] * signs[None, :])
    base = vt[-1]
    if base[0] < 0:
        base = -base
    base = base / math.sqrt(-float(np.sum(signs * base * base)))

    def key(p: np.ndarray) -> Tuple[float, ...]:
        return tuple(np.round(p, 8))

    index: Dict[Tuple[float, ...], int] = {key(base): 0}
    coords: List[np.ndarray] = [base]
    shells: List[int] = [0]
    frontier = [0]
    for shell in range(1, cfg.n_shell + 1):
        new_frontier: List[int] = []
        for idx in frontier:
            for refl in reflections:
                q = refl @ coords[idx]
                k = key(q)
                if k not in index:
                    index[k] = len(coords)
                    coords.append(q)
                    shells.append(shell)
                    new_frontier.append(index[k])
        frontier = new_frontier

    edges = set()
    for idx, p in enumerate(coords):
        j = index.get(key(reflections[0] @ p))
        if j is not None and j != idx:
            edges.add(tuple(sorted((idx, j))))

    faces: List[List[int]] = []
    seen = set()
    for idx, p in enumerate(coords):
        orbit = [idx]
        cur = p
        closed = False
        for step in range(2 * cfg.face_size):
            cur = reflections[step % 2] @ cur
            j = index.get(key(cur))
            if j is None:
                orbit = []
                break
            if j == idx:
                closed = True
                break
            orbit.append(j)
        if closed and len(orbit) == cfg.face_size:
            fs = tuple(sorted(orbit))
            if fs not in seen:
                seen.add(fs)
                faces.append(orbit)

    xyz = lorentz_to_poincare(np.array(coords))
    return HoneycombPatch(vertices=xyz, edges=sorted(edges), faces=faces, shells=np.array(shells, dtype=int))


def honeycomb_diagnostics(patch: HoneycombPatch, cfg: GG1Config = GG1Config()) -> Dict[str, float]:
    """Degree, face-size and edge-length checks for the patch."""
    n = len(patch.vertices)
    deg = np.zeros(n, dtype=int)
    lengths = []
    for i, j in patch.edges:
        deg[i] += 1
        deg[j] += 1
        lengths.append(float(poincare_distance(patch.vertices[i], patch.vertices[j])))
    interior = patch.shells < patch.shells.max() if n else np.zeros(0, dtype=bool)
    la = np.array(lengths) if lengths else np.zeros(1)
    return {
        "n_vertices": float(n),
        "n_edges": float(len(patch.edges)),
        "n_faces": float(len(patch.faces)),
        "interior_degree4_fraction": float(np.mean(deg[interior] == cfg.vertex_degree)) if interior.any() else 0.0,
        "face7_fraction": float(np.mean([len(f) == cfg.face_size for f in patch.faces])) if patch.faces else 0.0,
        "edge_length_mean": float(la.mean()),
        "edge_length_spread": float(la.max() - la.min()),
    }


# ---------------------------------------------------------------------------
# Block 2 — single chiral bobber, Bloch point, 2D projection
# ---------------------------------------------------------------------------
def chiral_bobber_field(
    positions: np.ndarray,
    z_bp: float,
    axis_xy: Tuple[float, float] = (0.0, 0.0),
    chirality: int = +1,
    radius: float = 0.25,
) -> BobberField:
    """3D unit-vector field of a chiral bobber terminated by a Bloch point.

    Below ``z_bp`` every horizontal slice carries a skyrmion (n_z = −1 in the
    core, +1 far away) whose core scale shrinks linearly to zero at z_bp; at
    and above ``z_bp`` the field is uniform n = +ẑ. The in-plane azimuth is
    φ + chirality · π/2 (Bloch-type skyrmion). The texture is a minimal
    geometric model defined in the coordinates of the Poincaré-ball embedding.
    """
    p = np.asarray(positions, dtype=float)
    dx = p[:, 0] - axis_xy[0]
    dy = p[:, 1] - axis_xy[1]
    rho = np.hypot(dx, dy)
    phi = np.arctan2(dy, dx)
    below = p[:, 2] < z_bp
    depth = np.clip((z_bp - p[:, 2]) / radius, 0.0, 1.0)
    scale = np.where(below, radius * np.maximum(depth, 1e-6), radius)
    theta = np.pi * np.exp(-((rho / scale) ** 2))
    nz = np.where(below, np.cos(theta), 1.0)
    nperp = np.where(below, np.sin(theta), 0.0)
    az = phi + chirality * np.pi / 2.0
    vec = np.stack([nperp * np.cos(az), nperp * np.sin(az), nz], axis=1)
    vec /= np.linalg.norm(vec, axis=1, keepdims=True)
    return BobberField(positions=p, vectors=vec, z_bp=z_bp, axis_xy=axis_xy)


def _solid_angle(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    """Signed solid angle of the spherical triangle (a, b, c)."""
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
    """Berg–Lüscher charge Q_BP on a small sphere around the Bloch point.

    ``field_fn(points)`` returns unit vectors at the given (M, 3) points.
    """
    th = (np.arange(n_theta) + 0.5) * np.pi / n_theta
    ph = np.arange(n_phi) * 2.0 * np.pi / n_phi
    pts = [[math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t)] for t in th for f in ph]
    grid = np.vstack([np.array([[0.0, 0.0, 1.0]]), np.array(pts), np.array([[0.0, 0.0, -1.0]])])
    n = field_fn(np.asarray(center, dtype=float)[None, :] + sphere_radius * grid)
    i_n, i_s = 0, len(grid) - 1

    def idx(it: int, ip: int) -> int:
        return 1 + it * n_phi + (ip % n_phi)

    total = 0.0
    for ip in range(n_phi):
        total += _solid_angle(n[i_n], n[idx(0, ip)], n[idx(0, ip + 1)])
        total += _solid_angle(n[i_s], n[idx(n_theta - 1, ip + 1)], n[idx(n_theta - 1, ip)])
    for it in range(n_theta - 1):
        for ip in range(n_phi):
            a, b = idx(it, ip), idx(it, ip + 1)
            c, d = idx(it + 1, ip + 1), idx(it + 1, ip)
            total += _solid_angle(n[a], n[b], n[c]) + _solid_angle(n[a], n[c], n[d])
    return total / (4.0 * math.pi)


def skyrmion_number_slice(field_fn, z: float, half_width: float = 0.5, n_grid: int = 81) -> float:
    """Layer skyrmion number Q_sk(z) on the slice z = const (Berg–Lüscher)."""
    xs = np.linspace(-half_width, half_width, n_grid)
    gx, gy = np.meshgrid(xs, xs, indexing="ij")
    pts = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, z)], axis=1)
    n = field_fn(pts).reshape(n_grid, n_grid, 3)
    total = 0.0
    for i in range(n_grid - 1):
        for j in range(n_grid - 1):
            a, b, c, d = n[i, j], n[i + 1, j], n[i + 1, j + 1], n[i, j + 1]
            total += _solid_angle(a, b, c) + _solid_angle(a, c, d)
    return total / (4.0 * math.pi)


def test_2d_vortex_projection(
    field_fn,
    z_values: Sequence[float],
    axis_xy: Tuple[float, float] = (0.0, 0.0),
    loop_radius: float = 0.3,
    n_loop: int = 180,
) -> Dict[str, float]:
    """Null control: project the bobber along z and measure the 2D winding W.

    The projection averages the in-plane components over the sampled slices,
    losing the third coordinate and the Bloch point. W is the accumulated phase
    of n_x + i n_y along a loop around the axis. The resulting holonomy is a
    rank-1 U(1) phase; rank-1 phases commute, so the commutator is 0.
    """
    ang = np.arange(n_loop) * 2.0 * np.pi / n_loop
    loop_xy = np.stack([axis_xy[0] + loop_radius * np.cos(ang), axis_xy[1] + loop_radius * np.sin(ang)], axis=1)
    acc = np.zeros((n_loop, 2))
    for z in z_values:
        pts = np.concatenate([loop_xy, np.full((n_loop, 1), z)], axis=1)
        acc += field_fn(pts)[:, :2]
    phase = np.arctan2(acc[:, 1], acc[:, 0])
    dphi = np.angle(np.exp(1j * (np.roll(phase, -1) - phase)))
    winding = float(np.sum(dphi) / (2.0 * np.pi))
    return {
        "winding_W": winding,
        "u1_holonomy_phase_over_pi": float(winding % 2.0),
        "holonomy_rank": 1.0,
        "abelian_commutator_norm": 0.0,
    }


# ---------------------------------------------------------------------------
# Block 3 — multi-defect Hamiltonian, holonomy, non-Abelian test, KMS state
# ---------------------------------------------------------------------------
def multi_defect_texture(positions: np.ndarray, centers: Sequence[np.ndarray], z_bp: float, cfg: GG1Config) -> np.ndarray:
    """Combined texture of several bobbers: normalised sum of their deviations from +ẑ."""
    acc = np.zeros((len(positions), 3))
    up = np.array([0.0, 0.0, 1.0])
    for c in centers:
        f = chiral_bobber_field(positions, z_bp, axis_xy=(float(c[0]), float(c[1])), chirality=cfg.bobber_chirality)
        acc += f.vectors - up
    vec = acc + up
    norms = np.linalg.norm(vec, axis=1, keepdims=True)
    return np.where(norms > 1e-9, vec / np.maximum(norms, 1e-12), up)


def build_multi_defect_hamiltonian(
    patch: HoneycombPatch,
    centers: Sequence[np.ndarray],
    z_bp: float,
    cfg: GG1Config = GG1Config(),
    coupling_on: bool = True,
) -> np.ndarray:
    """Spin-coupled tight-binding Hamiltonian on the patch graph (2 spin components per vertex).

    H = −t Σ_⟨ij⟩ |i⟩⟨j| ⊗ 1_σ + J Σ_i |i⟩⟨i| ⊗ (n_a(x_i) · σ),
    with t = cfg.hopping_t and J = cfg.coupling_J. ``coupling_on=False`` is the
    decoupled control: the texture is replaced by the uniform background.
    """
    n = len(patch.vertices)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    H = np.zeros((2 * n, 2 * n), dtype=complex)
    for i, j in patch.edges:
        H[2 * i:2 * i + 2, 2 * j:2 * j + 2] -= cfg.hopping_t * np.eye(2)
        H[2 * j:2 * j + 2, 2 * i:2 * i + 2] -= cfg.hopping_t * np.eye(2)
    if coupling_on and len(centers) > 0:
        tex = multi_defect_texture(patch.vertices, centers, z_bp, cfg)
    else:
        tex = np.tile([0.0, 0.0, 1.0], (n, 1))
    for i in range(n):
        H[2 * i:2 * i + 2, 2 * i:2 * i + 2] += cfg.coupling_J * (tex[i, 0] * sx + tex[i, 1] * sy + tex[i, 2] * sz)
    return H


def _wilson_loop(frames: List[np.ndarray]) -> np.ndarray:
    """Holonomy of a closed sequence of subspace frames (link overlaps, polar correction)."""
    U = np.eye(frames[0].shape[1], dtype=complex)
    for k in range(len(frames)):
        m = frames[k].conj().T @ frames[(k + 1) % len(frames)]
        u, _, vt = np.linalg.svd(m)
        U = U @ (u @ vt)
    return U


def _rotate_xy(vec: np.ndarray, angle: float) -> np.ndarray:
    c, s = math.cos(angle), math.sin(angle)
    return np.array([c * vec[0] - s * vec[1], s * vec[0] + c * vec[1], vec[2]])


def _single_texture_rotated(patch: HoneycombPatch, center: np.ndarray, z_bp: float, angle: float, cfg: GG1Config) -> np.ndarray:
    """Single-bobber Hamiltonian with the in-plane texture rotated by ``angle``."""
    H = build_multi_defect_hamiltonian(patch, [center], z_bp, cfg, coupling_on=False)
    f = chiral_bobber_field(patch.vertices, z_bp, axis_xy=(float(center[0]), float(center[1])), chirality=cfg.bobber_chirality)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    for i in range(len(patch.vertices)):
        r = _rotate_xy(f.vectors[i], angle)
        H[2 * i:2 * i + 2, 2 * i:2 * i + 2] += cfg.coupling_J * (r[0] * sx + r[1] * sy + r[2] * sz)
    return H


def compute_wilson_holonomy(
    patch: HoneycombPatch,
    centers: Sequence[np.ndarray],
    z_bp: float,
    loop: str,
    cfg: GG1Config = GG1Config(),
) -> np.ndarray:
    """Holonomy matrix U for a loop in defect-configuration space.

    ``loop == "orbit"``: the last defect moves on a closed circle around the
    first defect axis. ``loop == "exchange"``: the first two defects are
    exchanged along half-circles. For a single defect both loops rotate the
    bobber texture azimuth around its own axis (Abelian control). Frames are
    the ``cfg.holonomy_rank`` eigenstates nearest the middle of the spectrum
    (fixed rule, no fitting).
    """
    centers = [np.asarray(c, dtype=float) for c in centers]
    frames: List[np.ndarray] = []
    steps = cfg.loop_steps
    for s in range(steps):
        a = 2.0 * np.pi * s / steps
        moved = [c.copy() for c in centers]
        if len(centers) < 2:
            H = _single_texture_rotated(patch, centers[0], z_bp, a if loop == "orbit" else a / 2.0, cfg)
        else:
            if loop == "orbit":
                rel = moved[-1] - moved[0]
                rad = float(np.hypot(rel[0], rel[1])) or 0.1
                a0 = math.atan2(rel[1], rel[0])
                moved[-1][0] = moved[0][0] + rad * math.cos(a0 + a)
                moved[-1][1] = moved[0][1] + rad * math.sin(a0 + a)
            elif loop == "exchange":
                mid = 0.5 * (moved[0] + moved[1])
                half = 0.5 * (moved[1] - moved[0])
                rh = _rotate_xy(half, a / 2.0)
                moved[0], moved[1] = mid - rh, mid + rh
            else:
                raise ValueError(f"unknown loop: {loop}")
            H = build_multi_defect_hamiltonian(patch, moved, z_bp, cfg)
        _, evecs = sla.eigh(H)
        start = evecs.shape[1] // 2 - cfg.holonomy_rank // 2
        frames.append(evecs[:, start:start + cfg.holonomy_rank])
    return _wilson_loop(frames)


def kms_state(H: np.ndarray, beta: float) -> np.ndarray:
    """Thermal KMS state ρ(β) = exp(−β H) / Z, Z = Tr exp(−β H)."""
    evals, evecs = sla.eigh(H)
    p = np.exp(-beta * (evals - evals.min()))
    p /= p.sum()
    return (evecs * p[None, :]) @ evecs.conj().T


def test_non_abelian_monodromy(
    patch: HoneycombPatch,
    defect_sets: Dict[int, Sequence[np.ndarray]],
    z_bp: float,
    cfg: GG1Config = GG1Config(),
) -> Dict[int, Dict[str, float]]:
    """Compare ‖[U_1, U_2]‖_F for 1, 2 and 3 defects and record KMS diagnostics.

    The KMS diagnostic is the von Neumann entropy S(ρ(β)) of the configuration;
    comparison with decoupled single defects is left for the run analysis.
    """
    out: Dict[int, Dict[str, float]] = {}
    for k, centers in sorted(defect_sets.items()):
        U1 = compute_wilson_holonomy(patch, centers, z_bp, "orbit", cfg)
        U2 = compute_wilson_holonomy(patch, centers, z_bp, "exchange", cfg)
        comm = float(np.linalg.norm(U1 @ U2 - U2 @ U1, ord="fro"))
        H = build_multi_defect_hamiltonian(patch, centers, z_bp, cfg)
        res: Dict[str, float] = {"commutator_norm_F": comm, "non_abelian": float(comm > cfg.tol_commutator)}
        for beta in cfg.beta_grid:
            p = np.clip(np.linalg.eigvalsh(kms_state(H, beta)).real, 1e-300, None)
            res[f"kms_entropy_beta_{beta:g}"] = float(-np.sum(p * np.log(p)))
        out[k] = res
    return out


# ---------------------------------------------------------------------------
# Figures (hooks; called only under --run)
# ---------------------------------------------------------------------------
def generate_figures(
    patch: HoneycombPatch,
    bobber: BobberField,
    qsk_profile: Sequence[Tuple[float, float]],
    monodromy: Dict[int, Dict[str, float]],
    cfg: GG1Config = GG1Config(),
) -> Tuple[str, str]:
    """Main four-panel figure and four-panel 2D/3D rainbow diagnostic."""
    main_path = os.path.join(HERE, cfg.fig_main_name)
    rainbow_path = os.path.join(HERE, cfg.fig_rainbow_name)

    fig = plt.figure(figsize=(14, 12))
    ax = fig.add_subplot(2, 2, 1, projection="3d")
    for i, j in patch.edges:
        seg = patch.vertices[[i, j]]
        ax.plot(seg[:, 0], seg[:, 1], seg[:, 2], lw=0.5)
    ax.set_title("(a) {7, 3, 3} patch in the Poincaré ball")

    ax = fig.add_subplot(2, 2, 2, projection="3d")
    v = bobber.vectors
    ax.quiver(bobber.positions[:, 0], bobber.positions[:, 1], bobber.positions[:, 2],
              v[:, 0], v[:, 1], v[:, 2], length=0.04)
    ax.set_title("(b) Chiral bobber field with Bloch point")

    ax = fig.add_subplot(2, 2, 3)
    if qsk_profile:
        zs, qs = zip(*qsk_profile)
        ax.plot(zs, qs, "o-")
    ax.axvline(bobber.z_bp, ls="--")
    ax.set_xlabel("z")
    ax.set_ylabel("Q_sk(z)")
    ax.set_title("(c) Layer skyrmion number")

    ax = fig.add_subplot(2, 2, 4)
    ks = sorted(monodromy)
    ax.bar([str(k) for k in ks], [monodromy[k]["commutator_norm_F"] for k in ks])
    ax.set_xlabel("number of defects")
    ax.set_ylabel("‖[U_1, U_2]‖_F")
    ax.set_title("(d) Non-Abelian commutator test")
    fig.tight_layout()
    fig.savefig(main_path, dpi=150)
    plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(12, 11))
    for ax, dz in zip(axes.ravel(), [-0.2, -0.05, 0.05, 0.2]):
        xs = np.linspace(-0.5, 0.5, 121)
        gx, gy = np.meshgrid(xs, xs, indexing="xy")
        pts = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, bobber.z_bp + dz)], axis=1)
        f = chiral_bobber_field(pts, bobber.z_bp, bobber.axis_xy, cfg.bobber_chirality)
        hsv = np.zeros((gx.size, 3))
        hsv[:, 0] = (np.arctan2(f.vectors[:, 1], f.vectors[:, 0]) / (2 * np.pi)) % 1.0
        hsv[:, 1] = 1.0
        hsv[:, 2] = 0.5 * (f.vectors[:, 2] + 1.0)
        rgb = matplotlib.colors.hsv_to_rgb(hsv).reshape(gx.shape + (3,))
        ax.imshow(rgb, origin="lower", extent=[-0.5, 0.5, -0.5, 0.5])
        ax.set_title(f"slice z − z_BP = {dz:+.2f}")
    fig.suptitle("Bridge GG1 rainbow diagnostic")
    fig.tight_layout()
    fig.savefig(rainbow_path, dpi=150)
    plt.close(fig)
    return main_path, rainbow_path


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------
def describe_plan(cfg: GG1Config = GG1Config()) -> str:
    """Human-readable plan; performs no computation."""
    return "\n".join(
        [
            "Bridge GG1 — 3D chiral bobber in {7, 3, 3}: skeleton, reserved, not run.",
            f"Schläfli symbol: {cfg.schlafli}; shells: {cfg.n_shell}; t = {cfg.hopping_t}; J = {cfg.coupling_J}.",
            "Block 1: finite {7, 3, 3} patch in the Poincaré ball.",
            "Block 2: single bobber, Q_BP, Q_sk(z), 2D projection winding W = +1 (null control).",
            "Block 3: 1/2/3 defects, holonomies U_1, U_2, ‖[U_1, U_2]‖_F, KMS state ρ(β).",
            "Block 4: honest criteria and figures.",
            "No calculation executed. Use --run only after a green light.",
        ]
    )


def run_experiment(cfg: GG1Config = GG1Config()) -> None:
    """Execute all blocks (only via --run, and only after a green light)."""
    lines: List[str] = ["Bridge GG1 run"]
    patch = build_honeycomb_733_patch(cfg)
    diag = honeycomb_diagnostics(patch, cfg)
    lines.append("Block 1: " + ", ".join(f"{k} = {v:.6g}" for k, v in diag.items()))

    zmin, zmax = float(patch.vertices[:, 2].min()), float(patch.vertices[:, 2].max())
    z_bp = zmin + cfg.bloch_point_fraction * (zmax - zmin)
    bobber = chiral_bobber_field(patch.vertices, z_bp, chirality=cfg.bobber_chirality)

    def fn(pts: np.ndarray) -> np.ndarray:
        return chiral_bobber_field(pts, z_bp, chirality=cfg.bobber_chirality).vectors

    q_bp = compute_bloch_point_charge(fn, np.array([0.0, 0.0, z_bp]))
    zs = np.linspace(zmin, zmax, 9)
    qsk = [(float(z), float(skyrmion_number_slice(fn, float(z)))) for z in zs]
    proj = test_2d_vortex_projection(fn, zs)
    lines.append(f"Block 2: Q_BP = {q_bp:.6f}; Q_sk(z) = " + ", ".join(f"({z:.3f}, {q:.3f})" for z, q in qsk))
    lines.append("Block 2 projection: " + ", ".join(f"{k} = {v:.6g}" for k, v in proj.items()))

    nbrs = sorted(set([j for i, j in patch.edges if i == 0] + [i for i, j in patch.edges if j == 0]))
    defect_sets: Dict[int, List[np.ndarray]] = {1: [patch.vertices[0]]}
    if len(nbrs) >= 1:
        defect_sets[2] = [patch.vertices[0], patch.vertices[nbrs[0]]]
    if len(nbrs) >= 2:
        defect_sets[3] = [patch.vertices[0], patch.vertices[nbrs[0]], patch.vertices[nbrs[1]]]
    mono = test_non_abelian_monodromy(patch, defect_sets, z_bp, cfg)
    for k, res in mono.items():
        lines.append(f"Block 3 ({k} defects): " + ", ".join(f"{a} = {b:.6g}" for a, b in res.items()))

    main_path, rainbow_path = generate_figures(patch, bobber, qsk, mono, cfg)
    lines.append(f"Figures: {os.path.basename(main_path)}, {os.path.basename(rainbow_path)}")
    text = "\n".join(lines)
    print(text)
    with open(os.path.join(HERE, cfg.log_name), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Bridge GG1 skeleton (reserved, not run).")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true", help="print the plan and fixed parameters only (default)")
    group.add_argument("--run", action="store_true", help="execute the numerical blocks (only after a green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment(GG1Config())
    else:
        print(describe_plan(GG1Config()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
