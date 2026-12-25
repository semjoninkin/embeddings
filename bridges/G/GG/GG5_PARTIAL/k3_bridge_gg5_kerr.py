#!/usr/bin/env python3
"""Bridge GG5 - topological defect as a rotating Kerr black hole.

Hypothesis (prepared, NOT run): a rotating / helical 3D Bloch point, i.e. the
static GG4 hedgehog with an added azimuthal helicity gamma_hel,
n(r) = (sin(theta) cos(phi + gamma_hel), sin(theta) sin(phi + gamma_hel), cos(theta)),
keeps the exact discrete Berg-Luescher monopole charge |Q_BP| = 1 (topological
invariance under twist) and is treated as a microscopic analogue of a rotating
Kerr black hole with dimensionless spin a_* = a / M.

Block 1: Kerr horizons r_+- = M +- sqrt(M^2 - a^2), ergosphere
r_erg(theta) = M + sqrt(M^2 - a^2 cos^2 theta), frame dragging omega(r, theta),
horizon angular velocity Omega_H = a / (r_+^2 + a^2), surface gravity
kappa = (r_+ - r_-) / (2 (r_+^2 + a^2)) and T_H = kappa / (2 pi), for
a_* in {0.0, 0.3, 0.6, 0.9, 0.95} with M = 1. a_* = 0 is the exact
Schwarzschild limit (r_+ = 2M, kappa = 1/(4M), T_H = 1/(8 pi M)).

Block 2: prograde / retrograde equatorial photon orbits found by bisection,
2D Bardeen shadow contours at inclinations i = 90 deg and 17 deg, centroid
shift, D-shape asymmetry, effective diameter d / r_g, and the EHT azimuthal
polarization mode beta_2 of the helical texture around the photon ring
(dimensionless EHT pre-check feeding Bridge GG8).

Block 3: 3D tight-binding model on the centred 8^3 lattice (1024 spin-orbital
states): helical Kerr defect with an azimuthal Peierls frame-dragging phase,
static GG4 Bloch-point control and uniform control; azimuthal probability
current J_phi, 3D ball entanglement entropies, area vs volume law,
Delta S_Kerr(R) and shell KMS beta_eff.

Autonomous: imports only the standard library, numpy and matplotlib. Nothing
is imported from GG1-GG4 or GG6-GG8.

Status: SKELETON. Importing this module performs no computation. Running the
file without flags (or with --dry-check) only prints the plan and the fixed
parameters. Numerical blocks execute only with the explicit --run flag, which
must not be used before a green light from the user.
"""

from __future__ import annotations

import argparse
import math
import os
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


HERE = os.path.dirname(os.path.abspath(__file__))

PASS, PARTIAL, FAIL = "PASS", "PARTIAL", "FAIL"


# ---------------------------------------------------------------------------
# Fixed configuration (zero fitted parameters)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class GG5Config:
    """Fixed dimensionless canonical choices for Bridge GG5."""

    seed: int = 20261224
    # Kerr geometry (M = 1 -> r_g = M = 1).
    M: float = 1.0
    spins: Tuple[float, ...] = (0.0, 0.3, 0.6, 0.9, 0.95)
    inclinations_deg: Tuple[float, ...] = (90.0, 17.0)   # edge-on, M87*-like
    # Block 1: topology of the helical Bloch point.
    helicities: Tuple[float, ...] = (0.0, math.pi / 6.0, math.pi / 3.0, math.pi / 2.0)
    shell_radii: Tuple[float, ...] = (1.0, 2.0, 3.0, 4.0, 5.0)
    latlon_ntheta: int = 24
    latlon_nphi: int = 48
    fd_step: float = 1e-4
    omega_probe_r: Tuple[float, ...] = (2.0, 3.0, 5.0)
    omega_probe_theta_deg: Tuple[float, ...] = (30.0, 60.0, 90.0)
    # Block 2: photon orbits, Bardeen shadow, beta_2.
    root_iter: int = 200
    shadow_n_r: int = 2001
    pol_n_phi: int = 720
    # Block 3: 3D tight-binding lattice.
    L3: int = 8
    hopping_t: float = 1.0
    exchange_JH: float = 2.0
    chemical_potential: float = 0.0     # half filling, N_occ = 512
    gamma_hel_kerr: float = math.pi / 3.0
    phi_drag: float = 0.25
    r0_drag: float = 1.0
    ball_radii: Tuple[float, ...] = (1.0, 1.5, 2.0, 2.5, 3.0, 3.5)
    R_ref: float = 2.0
    shell_halfwidth: float = 0.5
    beta_lo: float = 1e-3
    beta_hi: float = 1e3
    beta_tol: float = 1e-10
    # Decision thresholds (fixed before any run).
    tol_charge: float = 1e-4            # ||Q_BP| - 1| < tol
    tol_helicity_inv: float = 1e-6      # |Q_BP(gamma) - Q_BP(0)| < tol (same triangulation)
    tol_null: float = 1e-10             # uniform control Q, B_em ~ 0
    tol_exact: float = 1e-9             # analytic Schwarzschild-limit identities
    erg_gap_min: float = 1e-6           # r_erg(pi/2) - r_+ > min for a_* > 0
    omega_min: float = 1e-9             # Omega_H, omega > min for a_* > 0
    tol_photon_limit: float = 1e-6      # |r_ph / M - 3| < tol at a_* = 0
    photon_split_min: float = 1e-3      # 3M - r_ph^- and r_ph^+ - 3M > min for a_* > 0
    tol_diam_gg4: float = 1e-4          # |d / r_g - 6 sqrt3| < tol at a_* = 0
    eht_d_lo: float = 9.5
    eht_d_hi: float = 10.5
    tol_asym_zero: float = 1e-6         # asymmetry, |centroid shift| < tol at a_* = 0
    asym_step_min: float = 1e-4         # strict increase of asymmetry with a_* at i = 90 deg
    tol_beta2_null: float = 1e-9        # gamma_hel = 0: |Im beta_2|, |arg beta_2| < tol
    beta2_abs_min: float = 0.1          # |beta_2| > min for all helicities
    arg_step_min: float = 1e-3          # arg(beta_2) strictly increasing with gamma_hel
    current_min: float = 1e-3           # |J_phi(Kerr)| > min
    tol_current_null: float = 1e-10     # |J_phi| < tol for static GG4 and uniform controls
    tol_beta_residual: float = 1e-8
    log_name: str = "bridge_gg5_run.txt"
    fig_main_name: str = "bridge_gg5_kerr.png"
    fig_rainbow_name: str = "bridge_gg5_rainbow.png"


SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


# ---------------------------------------------------------------------------
# Textures
# ---------------------------------------------------------------------------
def helical_bloch_point(positions: np.ndarray, gamma_hel: float) -> np.ndarray:
    """Helical Bloch point: hedgehog rotated about z by the helicity gamma_hel.

    gamma_hel = 0 gives the static GG4 radial hedgehog n = r_hat.
    """
    p = np.asarray(positions, dtype=float)
    r = np.linalg.norm(p, axis=1)
    c, s = math.cos(gamma_hel), math.sin(gamma_hel)
    nx = (c * p[:, 0] - s * p[:, 1]) / r
    ny = (s * p[:, 0] + c * p[:, 1]) / r
    nz = p[:, 2] / r
    return np.stack([nx, ny, nz], axis=1)


def uniform_vectors(positions: np.ndarray) -> np.ndarray:
    out = np.zeros((len(positions), 3))
    out[:, 2] = 1.0
    return out


# ---------------------------------------------------------------------------
# Discrete Berg-Luescher charge (same construction as GG4)
# ---------------------------------------------------------------------------
def latlon_triangulation(radius: float, n_theta: int, n_phi: int
                         ) -> Tuple[np.ndarray, List[Tuple[int, int, int]]]:
    """Closed triangulated sphere; triangles oriented counter-clockwise from outside."""
    verts: List[np.ndarray] = [np.array([0.0, 0.0, radius])]
    for i in range(1, n_theta):
        th = math.pi * i / n_theta
        for j in range(n_phi):
            ph = 2.0 * math.pi * j / n_phi
            verts.append(np.array([radius * math.sin(th) * math.cos(ph),
                                   radius * math.sin(th) * math.sin(ph),
                                   radius * math.cos(th)]))
    south = len(verts)
    verts.append(np.array([0.0, 0.0, -radius]))

    def ring(i: int, j: int) -> int:
        return 1 + (i - 1) * n_phi + (j % n_phi)

    tris: List[Tuple[int, int, int]] = []
    for j in range(n_phi):
        tris.append((0, ring(1, j), ring(1, j + 1)))
    for i in range(1, n_theta - 1):
        for j in range(n_phi):
            a, b = ring(i, j), ring(i, j + 1)
            c, d = ring(i + 1, j), ring(i + 1, j + 1)
            tris.append((a, c, d))
            tris.append((a, d, b))
    for j in range(n_phi):
        tris.append((south, ring(n_theta - 1, j + 1), ring(n_theta - 1, j)))
    return np.array(verts), tris


def spherical_triangle_solid_angle(n1: np.ndarray, n2: np.ndarray, n3: np.ndarray) -> float:
    """Signed solid angle of the spherical triangle (n1, n2, n3), Van Oosterom-Strackee."""
    triple = float(np.dot(n1, np.cross(n2, n3)))
    denom = 1.0 + float(np.dot(n1, n2)) + float(np.dot(n2, n3)) + float(np.dot(n3, n1))
    return 2.0 * math.atan2(triple, denom)


def berg_luescher_charge(cfg: GG5Config, radius: float, gamma_hel: float = 0.0,
                         uniform: bool = False) -> float:
    verts, tris = latlon_triangulation(radius, cfg.latlon_ntheta, cfg.latlon_nphi)
    n = uniform_vectors(verts) if uniform else helical_bloch_point(verts, gamma_hel)
    total = 0.0
    for a, b, c in tris:
        total += spherical_triangle_solid_angle(n[a], n[b], n[c])
    return total / (4.0 * math.pi)


def emergent_field(points: np.ndarray, h: float, gamma_hel: float = 0.0,
                   uniform: bool = False) -> np.ndarray:
    """B_i = n . (d_j n x d_k n) (cyclic i, j, k) by central finite differences."""
    def tex(p: np.ndarray) -> np.ndarray:
        return uniform_vectors(p) if uniform else helical_bloch_point(p, gamma_hel)

    derivs = []
    for axis in range(3):
        e = np.zeros(3)
        e[axis] = h
        derivs.append((tex(points + e) - tex(points - e)) / (2.0 * h))
    n = tex(points)
    dx, dy, dz = derivs
    return np.stack([
        np.einsum("ij,ij->i", n, np.cross(dy, dz)),
        np.einsum("ij,ij->i", n, np.cross(dz, dx)),
        np.einsum("ij,ij->i", n, np.cross(dx, dy)),
    ], axis=1)


# ---------------------------------------------------------------------------
# Kerr geometry (G = c = 1)
# ---------------------------------------------------------------------------
def kerr_delta(r: float, M: float, a: float) -> float:
    return r * r - 2.0 * M * r + a * a


def kerr_sigma(r: float, theta: float, a: float) -> float:
    return r * r + a * a * math.cos(theta) ** 2


def kerr_horizons(M: float, a: float) -> Tuple[float, float]:
    s = math.sqrt(max(M * M - a * a, 0.0))
    return M + s, M - s


def kerr_ergosphere(M: float, a: float, theta: float) -> float:
    return M + math.sqrt(max(M * M - a * a * math.cos(theta) ** 2, 0.0))


def kerr_omega(r: float, theta: float, M: float, a: float) -> float:
    """Frame-dragging angular velocity omega = -g_tphi / g_phiphi."""
    D = kerr_delta(r, M, a)
    s2 = math.sin(theta) ** 2
    return 2.0 * M * a * r / ((r * r + a * a) ** 2 - a * a * D * s2)


def kerr_omega_horizon(M: float, a: float) -> float:
    rp, _ = kerr_horizons(M, a)
    return a / (rp * rp + a * a)


def kerr_surface_gravity(M: float, a: float) -> float:
    rp, rm = kerr_horizons(M, a)
    return (rp - rm) / (2.0 * (rp * rp + a * a))


def bisect_root(fun, lo: float, hi: float, n_iter: int) -> float:
    flo = fun(lo)
    for _ in range(n_iter):
        mid = 0.5 * (lo + hi)
        fm = fun(mid)
        if (fm > 0.0) == (flo > 0.0):
            lo, flo = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# Block 1
# ---------------------------------------------------------------------------
def run_block1(cfg: GG5Config) -> Dict[str, object]:
    M = cfg.M
    # Topology: helical Bloch point for every helicity, on every shell.
    Q_table: Dict[float, List[float]] = {}
    for g in cfg.helicities:
        Q_table[g] = [berg_luescher_charge(cfg, r, gamma_hel=g) for r in cfg.shell_radii]
    Q0 = Q_table[cfg.helicities[0]]
    max_Q_dev = max(abs(abs(q) - 1.0) for qs in Q_table.values() for q in qs)
    max_helicity_diff = max(abs(q - q0) for g in cfg.helicities for q, q0 in zip(Q_table[g], Q0))
    null_Q = [berg_luescher_charge(cfg, r, uniform=True) for r in cfg.shell_radii]
    null_B = []
    for r in cfg.shell_radii:
        pts = np.array([[r, 0.0, 0.0], [0.0, r, 0.0], [0.0, 0.0, r], [-r, 0.0, 0.0]])
        null_B.append(float(np.max(np.abs(emergent_field(pts, cfg.fd_step, uniform=True)))))
    # Emergent field of the helical Bloch point (diagnostic): radial inverse-square law.
    hel_dev = []
    for g in cfg.helicities:
        for r in cfg.shell_radii:
            pts = np.array([[r, 0.0, 0.0], [0.0, r, 0.0], [0.0, 0.0, r], [-r, 0.0, 0.0],
                            [0.0, -r, 0.0], [0.0, 0.0, -r]])
            B = emergent_field(pts, cfg.fd_step, gamma_hel=g)
            hel_dev.append(float(np.max(np.abs(np.linalg.norm(B, axis=1) * r * r - 1.0))))
    max_hel_inv_dev = max(hel_dev)

    rows: List[Dict[str, float]] = []
    for a_star in cfg.spins:
        a = a_star * M
        rp, rm = kerr_horizons(M, a)
        erg_eq = kerr_ergosphere(M, a, 0.5 * math.pi)
        erg_pole = kerr_ergosphere(M, a, 0.0)
        Om_H = kerr_omega_horizon(M, a)
        kap = kerr_surface_gravity(M, a)
        omegas = [kerr_omega(r, math.radians(th), M, a)
                  for r in cfg.omega_probe_r for th in cfg.omega_probe_theta_deg]
        # consistency: omega at the horizon (limit from outside, equatorial) equals Omega_H
        om_h_eq = kerr_omega(rp * (1.0 + 1e-12), 0.5 * math.pi, M, a)
        rows.append({
            "a_star": a_star, "a": a, "r_plus": rp, "r_minus": rm,
            "r_erg_eq": erg_eq, "r_erg_pole": erg_pole, "erg_gap": erg_eq - rp,
            "Omega_H": Om_H, "omega_horizon_eq": om_h_eq,
            "omega_min_probe": min(omegas), "omega_max_probe": max(omegas),
            "kappa": kap, "T_H": kap / (2.0 * math.pi),
            "sigma_horizon_eq": kerr_sigma(rp, 0.5 * math.pi, a),
        })

    r0 = rows[0]
    ok_Q = max_Q_dev < cfg.tol_charge and max_helicity_diff < cfg.tol_helicity_inv
    ok_schw = (abs(r0["r_plus"] - 2.0 * M) < cfg.tol_exact
               and abs(r0["r_minus"]) < cfg.tol_exact
               and abs(r0["r_erg_eq"] - r0["r_plus"]) < cfg.tol_exact
               and abs(r0["r_erg_pole"] - r0["r_plus"]) < cfg.tol_exact
               and abs(r0["Omega_H"]) < cfg.tol_exact
               and r0["omega_max_probe"] == 0.0 and r0["omega_min_probe"] == 0.0
               and abs(r0["kappa"] - 1.0 / (4.0 * M)) < cfg.tol_exact
               and abs(r0["T_H"] - 1.0 / (8.0 * math.pi * M)) < cfg.tol_exact)
    ok_erg = all(row["erg_gap"] > cfg.erg_gap_min and row["Omega_H"] > cfg.omega_min
                 and row["omega_min_probe"] > cfg.omega_min
                 and abs(row["r_erg_pole"] - row["r_plus"]) < cfg.tol_exact
                 and abs(row["r_erg_eq"] - 2.0 * M) < cfg.tol_exact
                 for row in rows[1:])
    rp_list = [row["r_plus"] for row in rows]
    T_list = [row["T_H"] for row in rows]
    ok_mono = (all(rp_list[k + 1] < rp_list[k] for k in range(len(rows) - 1))
               and all(T_list[k + 1] < T_list[k] for k in range(len(rows) - 1))
               and T_list[-1] > 0.0)
    ok_null = all(abs(q) < cfg.tol_null for q in null_Q) and all(b < cfg.tol_null for b in null_B)
    checks = {"Q_BP_invariant_under_helicity": bool(ok_Q),
              "schwarzschild_limit_exact": bool(ok_schw),
              "ergosphere_and_dragging_positive": bool(ok_erg),
              "T_H_monotone_to_extremal": bool(ok_mono),
              "uniform_null_control_zero": bool(ok_null)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    return {"Q_table": Q_table, "max_Q_dev": max_Q_dev, "max_helicity_diff": max_helicity_diff,
            "max_hel_inv_dev": max_hel_inv_dev, "null_Q": null_Q, "null_B": null_B,
            "rows": rows, "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# Block 2 - photon orbits, Bardeen shadow, beta_2
# ---------------------------------------------------------------------------
def photon_orbit_condition(r: float, M: float, a: float, prograde: bool) -> float:
    """Equatorial circular null orbit: r^2 - 3 M r + 2 a sqrt(M r) = 0 (prograde),
    r^2 - 3 M r - 2 a sqrt(M r) = 0 (retrograde)."""
    sgn = 1.0 if prograde else -1.0
    return r * r - 3.0 * M * r + sgn * 2.0 * a * math.sqrt(M * r)


def photon_orbits(cfg: GG5Config, a_star: float) -> Tuple[float, float]:
    """Return (r_ph^-, r_ph^+) by bisection (roots are not hard-coded)."""
    M = cfg.M
    a = a_star * M
    rp, _ = kerr_horizons(M, a)
    if a == 0.0:
        # single double-family root in (r_+, 4M); both branches coincide
        f = lambda r: photon_orbit_condition(r, M, 0.0, True)
        r_root = bisect_root(f, rp + 1e-9, 4.0 * M, cfg.root_iter)
        return r_root, r_root
    r_minus = bisect_root(lambda r: photon_orbit_condition(r, M, a, True),
                          rp + 1e-12, 3.0 * M, cfg.root_iter)
    r_plus = bisect_root(lambda r: photon_orbit_condition(r, M, a, False),
                         3.0 * M, 4.0 * M + 1e-9, cfg.root_iter)
    return r_minus, r_plus


def bardeen_contour(cfg: GG5Config, a_star: float, incl_deg: float,
                    r_lo: float, r_hi: float) -> Dict[str, object]:
    """Closed shadow contour (alpha, beta) from the Bardeen critical curve."""
    M = cfg.M
    a = a_star * M
    inc = math.radians(incl_deg)
    si, ci = math.sin(inc), math.cos(inc)
    if a_star == 0.0 or a == 0.0:
        # Schwarzschild: circle for every inclination; radius b = r_ph / sqrt(f(r_ph)),
        # f = 1 - 2M/r, from the numerically found photon orbit r_ph (not hard-coded).
        ph = np.linspace(0.0, 2.0 * math.pi, 2 * cfg.shadow_n_r, endpoint=False)
        rad = r_lo / math.sqrt(1.0 - 2.0 * M / r_lo)
        alpha = rad * np.cos(ph)
        beta = rad * np.sin(ph)
        r_par = np.full_like(ph, r_lo)
        return {"alpha": alpha, "beta": beta, "r": r_par}
    rr = np.linspace(r_lo, r_hi, cfg.shadow_n_r)
    al, be, rp_ = [], [], []
    for r in rr:
        D = r * r - 2.0 * M * r + a * a
        xi = (M * (r * r - a * a) - r * D) / (a * (r - M))
        eta = r ** 3 * (4.0 * a * a * M - r * (r - 3.0 * M) ** 2) / (a * a * (r - M) ** 2)
        rad2 = eta + a * a * ci * ci - xi * xi * (ci / si) ** 2
        if rad2 < 0.0:
            continue
        al.append(xi / si)
        be.append(math.sqrt(rad2))
        rp_.append(r)
    al_a = np.array(al)
    be_a = np.array(be)
    r_a = np.array(rp_)
    # closed contour: upper branch (increasing r) + lower branch (decreasing r)
    alpha = np.concatenate([al_a, al_a[::-1]])
    beta = np.concatenate([be_a, -be_a[::-1]])
    r_par = np.concatenate([r_a, r_a[::-1]])
    return {"alpha": alpha, "beta": beta, "r": r_par}


def shadow_metrics(contour: Dict[str, object], M: float) -> Dict[str, float]:
    al = np.asarray(contour["alpha"])
    be = np.asarray(contour["beta"])
    a_min, a_max = float(al.min()), float(al.max())
    b_min, b_max = float(be.min()), float(be.max())
    width = a_max - a_min
    height = b_max - b_min
    shift = 0.5 * (a_min + a_max)
    # polygon area (shoelace) and area-equivalent diameter
    x, y = np.append(al, al[0]), np.append(be, be[0])
    area = 0.5 * abs(float(np.sum(x[:-1] * y[1:] - x[1:] * y[:-1])))
    d_area = 2.0 * math.sqrt(area / math.pi)
    # D-shape asymmetry: relative left-right displacement of the horizontal midpoint
    asym = abs(shift) / (0.5 * width)
    circ = min(width, height) / max(width, height)
    return {"alpha_min": a_min, "alpha_max": a_max, "width": width, "height": height,
            "centroid_shift": shift, "asymmetry": asym, "axis_ratio": circ,
            "area": area, "d_area": d_area, "d_over_rg": d_area / M,
            "d_width_over_rg": width / M}


def beta2_mode(cfg: GG5Config, gamma_hel: float) -> Dict[str, float]:
    """beta_2 = (1/N) sum P(phi) exp(-2 i phi) for the texture around the photon ring.

    Linear polarization follows the in-plane texture direction
    chi(phi) = phi + gamma_hel, encoded as P = exp(2 i chi) (headless EVPA).
    """
    phi = (np.arange(cfg.pol_n_phi) + 0.5) * 2.0 * math.pi / cfg.pol_n_phi
    tex = helical_bloch_point(np.stack([np.cos(phi), np.sin(phi), np.zeros_like(phi)], axis=1), gamma_hel)
    chi = np.arctan2(tex[:, 1], tex[:, 0])
    P = np.exp(2j * chi)
    b2 = complex(np.mean(P * np.exp(-2j * phi)))
    return {"gamma_hel": gamma_hel, "re": b2.real, "im": b2.imag, "abs": abs(b2),
            "arg": math.atan2(b2.imag, b2.real)}


def run_block2(cfg: GG5Config) -> Dict[str, object]:
    M = cfg.M
    orbits = []
    for a_star in cfg.spins:
        rm, rp_ = photon_orbits(cfg, a_star)
        orbits.append({"a_star": a_star, "r_ph_minus": rm, "r_ph_plus": rp_})

    shadows: Dict[Tuple[float, float], Dict[str, object]] = {}
    for inc in cfg.inclinations_deg:
        for k, a_star in enumerate(cfg.spins):
            cont = bardeen_contour(cfg, a_star, inc, orbits[k]["r_ph_minus"], orbits[k]["r_ph_plus"])
            met = shadow_metrics(cont, M)
            shadows[(inc, a_star)] = {"contour": cont, "metrics": met}

    b2_rows = [beta2_mode(cfg, g) for g in cfg.helicities]

    o0 = orbits[0]
    ok_split = (abs(o0["r_ph_minus"] / M - 3.0) < cfg.tol_photon_limit
                and abs(o0["r_ph_plus"] / M - 3.0) < cfg.tol_photon_limit
                and all(o["r_ph_minus"] < 3.0 * M - cfg.photon_split_min
                        and o["r_ph_plus"] > 3.0 * M + cfg.photon_split_min for o in orbits[1:])
                and all(orbits[k + 1]["r_ph_minus"] < orbits[k]["r_ph_minus"]
                        and orbits[k + 1]["r_ph_plus"] > orbits[k]["r_ph_plus"]
                        for k in range(len(orbits) - 1)))
    d_gg4 = 6.0 * math.sqrt(3.0)
    ok_limit = all(abs(shadows[(inc, 0.0)]["metrics"]["d_over_rg"] - d_gg4) < cfg.tol_diam_gg4
                   for inc in cfg.inclinations_deg)
    ok_window = all(cfg.eht_d_lo <= shadows[(inc, a)]["metrics"]["d_over_rg"] <= cfg.eht_d_hi
                    for inc in cfg.inclinations_deg for a in cfg.spins)
    asym90 = [shadows[(90.0, a)]["metrics"]["asymmetry"] for a in cfg.spins]
    shift90 = [shadows[(90.0, a)]["metrics"]["centroid_shift"] for a in cfg.spins]
    ok_asym = (asym90[0] < cfg.tol_asym_zero and abs(shift90[0]) < cfg.tol_asym_zero
               and all(asym90[k + 1] > asym90[k] + cfg.asym_step_min for k in range(len(asym90) - 1)))
    b0 = b2_rows[0]
    args = [b["arg"] for b in b2_rows]
    ok_b2 = (abs(b0["im"]) < cfg.tol_beta2_null and abs(b0["arg"]) < cfg.tol_beta2_null
             and all(b["abs"] > cfg.beta2_abs_min for b in b2_rows)
             and all(abs(b["arg"]) > cfg.arg_step_min for b in b2_rows[1:])
             and all(args[k + 1] > args[k] + cfg.arg_step_min for k in range(len(args) - 1)))
    checks = {"photon_orbit_splitting": bool(ok_split),
              "shadow_gg4_limit_and_eht_window": bool(ok_limit and ok_window),
              "shadow_asymmetry_grows_with_spin": bool(ok_asym),
              "beta2_spiral_chirality_and_null": bool(ok_b2)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    return {"orbits": orbits, "shadows": shadows, "beta2": b2_rows, "d_gg4": d_gg4,
            "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# Block 3 - 3D tight-binding rotating defect
# ---------------------------------------------------------------------------
def lattice_positions_3d(cfg: GG5Config) -> np.ndarray:
    """8^3 sites; r = 0 at the cube centre, between lattice sites (spacing 1)."""
    L = cfg.L3
    c = 0.5 * (L - 1)
    pts = [(ix - c, iy - c, iz - c) for ix in range(L) for iy in range(L) for iz in range(L)]
    return np.array(pts, dtype=float)


def drag_vector_potential(mid: np.ndarray, phi_drag: float, r0: float) -> np.ndarray:
    """A_phi(r) = Phi_drag (x y_hat - y x_hat) / (r^2 + r0^2)."""
    x, y, z = mid
    return phi_drag * np.array([-y, x, 0.0]) / (x * x + y * y + z * z + r0 * r0)


def build_hamiltonian_3d(cfg: GG5Config, texture: np.ndarray, pos: np.ndarray,
                         phi_drag: float) -> Tuple[np.ndarray, List[Tuple[int, int, np.ndarray]]]:
    """H = -t sum_<ij> (e^{i theta_ij} c_i^dag c_j + h.c.) + J_H sum_i c_i^dag (sigma . n_i) c_i,
    theta_ij = A(mid) . (r_i - r_j)  (Peierls phase)."""
    L = cfg.L3
    n_sites = L ** 3
    H = np.zeros((2 * n_sites, 2 * n_sites), dtype=complex)
    for i in range(n_sites):
        n = texture[i]
        H[2 * i:2 * i + 2, 2 * i:2 * i + 2] += cfg.exchange_JH * (n[0] * SX + n[1] * SY + n[2] * SZ)

    def site(ix: int, iy: int, iz: int) -> int:
        return (ix * L + iy) * L + iz

    bonds: List[Tuple[int, int, np.ndarray]] = []
    for ix in range(L):
        for iy in range(L):
            for iz in range(L):
                i = site(ix, iy, iz)
                for jx, jy, jz in ((ix + 1, iy, iz), (ix, iy + 1, iz), (ix, iy, iz + 1)):
                    if jx < L and jy < L and jz < L:
                        j = site(jx, jy, jz)
                        d = pos[i] - pos[j]
                        mid = 0.5 * (pos[i] + pos[j])
                        A = drag_vector_potential(mid, phi_drag, cfg.r0_drag)
                        phase = float(np.dot(A, d))
                        hop = -cfg.hopping_t * np.exp(1j * phase) * np.eye(2)
                        H[2 * i:2 * i + 2, 2 * j:2 * j + 2] += hop
                        H[2 * j:2 * j + 2, 2 * i:2 * i + 2] += hop.conj().T
                        bonds.append((i, j, d))
    return 0.5 * (H + H.conj().T), bonds


def ground_state(H: np.ndarray, mu: float) -> Tuple[np.ndarray, np.ndarray, float, int]:
    E, U = np.linalg.eigh(H)
    occ = E < mu
    n_occ = int(np.sum(occ))
    gap = float(E[n_occ] - E[n_occ - 1]) if 0 < n_occ < len(E) else 0.0
    C = U[:, occ] @ U[:, occ].conj().T
    return C, E, gap, n_occ


def azimuthal_current(H: np.ndarray, C: np.ndarray, pos: np.ndarray,
                      bonds: List[Tuple[int, int, np.ndarray]]) -> Dict[str, float]:
    """Net azimuthal probability current in the equatorial band.

    Bond current from j to i: J_{j->i} = -2 Im(H_{ji} C_{ij}), with C = U_occ U_occ^dag.
    Each bond is weighted by the azimuthal component of its direction (r_i - r_j) 
    the lever arm rho of its midpoint; the result is averaged over the band bonds.
    The equatorial band consists of the bonds whose midpoint lies on one of the two
    lattice planes nearest the equator (|z_mid| = z_eq), chosen dynamically.
    """
    mids = np.array([0.5 * (pos[i] + pos[j]) for i, j, _ in bonds])
    # Only bonds with an in-plane component can carry azimuthal current; bonds along z
    # have midpoints at z_mid = 0 and zero azimuthal projection, so they are excluded.
    horiz = np.array([abs(d[0]) + abs(d[1]) > 1e-12 for _, _, d in bonds])
    z_abs = np.abs(mids[:, 2])
    z_eq = float(z_abs[horiz].min())
    sel = horiz & np.isclose(z_abs, z_eq)
    total = 0.0
    count = 0
    max_abs = 0.0
    for k in np.where(sel)[0]:
        i, j, d = bonds[k]
        Hij = H[2 * i:2 * i + 2, 2 * j:2 * j + 2]
        Cji = C[2 * j:2 * j + 2, 2 * i:2 * i + 2]
        J_j_to_i = -2.0 * float(np.imag(np.trace(Hij @ Cji)))
        mx, my = mids[k, 0], mids[k, 1]
        rho = math.hypot(mx, my)
        if rho < 1e-12:
            continue
        phi_hat = np.array([-my, mx, 0.0]) / rho
        weight = float(np.dot(d, phi_hat))
        total += J_j_to_i * weight
        max_abs = max(max_abs, abs(J_j_to_i))
        count += 1
    return {"J_phi": total / max(count, 1), "J_phi_sum": total, "n_band_bonds": count,
            "z_eq_mid": z_eq, "max_abs_bond_current": max_abs}


def binary_entropy(nu: np.ndarray) -> float:
    nu = np.clip(np.real(nu), 0.0, 1.0)
    s = 0.0
    for v in nu:
        if 0.0 < v < 1.0:
            s += -(v * math.log(v) + (1.0 - v) * math.log(1.0 - v))
    return float(s)


def spin_indices(sites: np.ndarray) -> np.ndarray:
    return np.sort(np.concatenate([2 * sites, 2 * sites + 1])) if len(sites) else np.zeros(0, dtype=int)


def ball_sites(pos: np.ndarray, R: float) -> np.ndarray:
    return np.where(np.linalg.norm(pos, axis=1) <= R + 1e-12)[0]


def shell_sites(pos: np.ndarray, R_ref: float, halfwidth: float) -> np.ndarray:
    return np.where(np.abs(np.linalg.norm(pos, axis=1) - R_ref) <= halfwidth + 1e-12)[0]


def reduced_spectrum(C: np.ndarray, idx: np.ndarray) -> np.ndarray:
    if len(idx) == 0:
        return np.zeros(0)
    return np.clip(np.real(np.linalg.eigvalsh(C[np.ix_(idx, idx)])), 0.0, 1.0)


def fermi_dirac(E: np.ndarray, beta: float, mu: float = 0.0) -> np.ndarray:
    x = np.clip(beta * (np.asarray(E, dtype=float) - mu), -500, 500)
    return 1.0 / (1.0 + np.exp(x))


def kms_entropy_from_levels(levels: np.ndarray, beta: float) -> float:
    return binary_entropy(fermi_dirac(levels, beta))


def solve_beta_eff(levels: np.ndarray, target: float, cfg: GG5Config) -> Tuple[float, float, bool]:
    lo, hi = cfg.beta_lo, cfg.beta_hi
    s_lo = kms_entropy_from_levels(levels, lo)
    s_hi = kms_entropy_from_levels(levels, hi)
    if not (s_hi <= target <= s_lo):
        return float("nan"), float("nan"), False
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if kms_entropy_from_levels(levels, mid) > target:
            lo = mid
        else:
            hi = mid
        if hi / lo - 1.0 < cfg.beta_tol:
            break
    beta = math.sqrt(lo * hi)
    return beta, abs(kms_entropy_from_levels(levels, beta) - target), True


def linear_fit(x: np.ndarray, y: np.ndarray) -> Dict[str, float]:
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    pred = A @ coef
    ss_res = float(np.sum((y - pred) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    return {"slope": float(coef[0]), "intercept": float(coef[1]), "r2": r2,
            "rms": math.sqrt(ss_res / len(y))}


def run_block3(cfg: GG5Config) -> Dict[str, object]:
    pos = lattice_positions_3d(cfg)
    n_sites = len(pos)
    cases = {
        "Kerr": (helical_bloch_point(pos, cfg.gamma_hel_kerr), cfg.phi_drag),
        "static": (helical_bloch_point(pos, 0.0), 0.0),
        "uniform": (uniform_vectors(pos), 0.0),
    }
    out: Dict[str, Dict[str, object]] = {}
    for label, (tex, drag) in cases.items():
        H, bonds = build_hamiltonian_3d(cfg, tex, pos, drag)
        C, E, gap, n_occ = ground_state(H, cfg.chemical_potential)
        S, n_ball = [], []
        for R in cfg.ball_radii:
            sites = ball_sites(pos, R)
            S.append(binary_entropy(reduced_spectrum(C, spin_indices(sites))))
            n_ball.append(int(len(sites)))
        cur = azimuthal_current(H, C, pos, bonds)
        sh = shell_sites(pos, cfg.R_ref, cfg.shell_halfwidth)
        idx_sh = spin_indices(sh)
        eps = np.linalg.eigvalsh(H[np.ix_(idx_sh, idx_sh)]).real - cfg.chemical_potential
        i_ref = int(np.argmin(np.abs(np.array(cfg.ball_radii) - cfg.R_ref)))
        beta_eff, resid, ok_beta = solve_beta_eff(eps, S[i_ref], cfg)
        out[label] = {"S": np.array(S), "n_ball": n_ball, "n_occ": n_occ, "gap": gap,
                      "cur": cur, "S_ref": float(S[i_ref]), "n_shell_sites": int(len(sh)),
                      "beta_eff": beta_eff, "beta_resid": resid, "beta_bracketed": ok_beta,
                      "shell_levels": eps}

    R = np.array(cfg.ball_radii)
    area = 4.0 * math.pi * R ** 2
    vol = 4.0 / 3.0 * math.pi * R ** 3
    fits = {lab: (linear_fit(area, out[lab]["S"]), linear_fit(vol, out[lab]["S"])) for lab in out}
    dS_kerr = out["Kerr"]["S"] - out["static"]["S"]
    dS_static_uniform = out["static"]["S"] - out["uniform"]["S"]
    beta_curve = np.geomspace(0.05, 50.0, 80)
    S_kms_curve = np.array([kms_entropy_from_levels(out["Kerr"]["shell_levels"], b) for b in beta_curve])
    monotone = bool(np.all(np.diff(S_kms_curve) < 0.0))

    half = n_sites
    ok_half = all(out[lab]["n_occ"] == half for lab in out)
    Jk = out["Kerr"]["cur"]["J_phi"]
    Js = out["static"]["cur"]["J_phi"]
    Ju = out["uniform"]["cur"]["J_phi"]
    ok_cur = abs(Jk) > cfg.current_min and abs(Js) < cfg.tol_current_null and abs(Ju) < cfg.tol_current_null
    fa, fv = fits["Kerr"]
    ok_area = fa["r2"] > fv["r2"]
    bk = out["Kerr"]
    ok_beta_u = bool(bk["beta_bracketed"]) and bk["beta_eff"] > 0.0 \
        and bk["beta_resid"] < cfg.tol_beta_residual and monotone
    checks = {"half_filling_all_three": bool(ok_half),
              "frame_dragging_current_nonzero_and_null_zero": bool(ok_cur),
              "area_law_3d_kerr_preferred": bool(ok_area),
              "beta_eff_kerr_unique": bool(ok_beta_u)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    # nearest positive equatorial slice of the lattice sites (for the rainbow panel)
    z_vals = np.unique(pos[:, 2])
    z_eq = float(z_vals[np.argmin(np.abs(z_vals))])
    if z_eq < 0 and np.any(np.isclose(z_vals, -z_eq)):
        z_eq = -z_eq
    return {"R": R, "area": area, "vol": vol, "out": out, "fits": fits,
            "dS_kerr": dS_kerr, "dS_static_uniform": dS_static_uniform,
            "beta_curve": beta_curve, "S_kms_curve": S_kms_curve, "kms_monotone": monotone,
            "pos": pos, "z_eq_site": z_eq, "min_r": float(np.min(np.linalg.norm(pos, axis=1))),
            "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# Figures (written only on --run)
# ---------------------------------------------------------------------------
def doppler_shadow_image(contour: Dict[str, object], npix: int = 401, half: float = 8.0
                         ) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Simulated image: dark interior of the shadow contour, Doppler-beamed ring outside."""
    from matplotlib.path import Path as MplPath
    al = np.asarray(contour["alpha"])
    be = np.asarray(contour["beta"])
    poly = MplPath(np.stack([al, be], axis=1))
    g = np.linspace(-half, half, npix)
    A, B = np.meshgrid(g, g)
    pts = np.stack([A.ravel(), B.ravel()], axis=1)
    inside = poly.contains_points(pts).reshape(A.shape)
    # distance to the contour (approx.)
    d2 = np.full(A.size, np.inf)
    for k in range(len(al)):
        d2 = np.minimum(d2, (pts[:, 0] - al[k]) ** 2 + (pts[:, 1] - be[k]) ** 2)
    dist = np.sqrt(d2).reshape(A.shape)
    phi = np.arctan2(B, A)
    doppler = (1.0 - 0.6 * np.cos(phi)) ** 3       # approaching side brighter (left side)
    img = np.where(inside, 0.0, 0.15 + np.exp(-dist / 0.6) * doppler)
    return g, g, img, inside


def generate_figures(cfg: GG5Config, b1: Dict[str, object], b2: Dict[str, object],
                     b3: Dict[str, object]) -> Tuple[str, str]:
    M = cfg.M
    spins = np.array(cfg.spins)
    rows = b1["rows"]
    fig, axs = plt.subplots(2, 2, figsize=(13, 10))
    ax = axs[0, 0]
    ax.plot(spins, [r["r_plus"] for r in rows], "o-", label="r_+ (outer horizon)")
    ax.plot(spins, [r["r_minus"] for r in rows], "s-", label="r_- (inner horizon)")
    ax.plot(spins, [r["r_erg_eq"] for r in rows], "^-", label="r_erg(pi/2)")
    ax.plot(spins, [o["r_ph_minus"] for o in b2["orbits"]], "d--", label="r_ph^- (prograde)")
    ax.plot(spins, [o["r_ph_plus"] for o in b2["orbits"]], "v--", label="r_ph^+ (retrograde)")
    ax.set_xlabel("a_* = a / M")
    ax.set_ylabel("r / M")
    ax.set_title("Block 1-2: Kerr horizons, ergosphere, photon orbits")
    ax.legend(fontsize=7)

    ax = axs[0, 1]
    ax.plot(spins, [r["kappa"] for r in rows], "o-", label="kappa(a_*)")
    ax.plot(spins, [r["T_H"] for r in rows], "s-", label="T_H(a_*) = kappa / 2 pi")
    ax.axhline(0.0, color="gray", lw=0.5)
    ax.set_xlabel("a_* = a / M")
    ax.set_title("Block 1: surface gravity and Hawking temperature toward extremality")
    ax.legend(fontsize=7)

    ax = axs[1, 0]
    for a_star in cfg.spins:
        c = b2["shadows"][(90.0, a_star)]["contour"]
        al, be = np.asarray(c["alpha"]), np.asarray(c["beta"])
        ax.plot(np.append(al, al[0]), np.append(be, be[0]), label=f"a_* = {a_star}")
    ax.set_aspect("equal")
    ax.set_xlabel("alpha / M")
    ax.set_ylabel("beta / M")
    ax.set_title("Block 2: Bardeen shadow contours at i = 90 deg (a_* = 0: GG4 circle)")
    ax.legend(fontsize=7)

    ax = axs[1, 1]
    out = b3["out"]
    for lab, mk in (("Kerr", "o-"), ("static", "s--"), ("uniform", "^:")):
        ax.plot(b3["R"], out[lab]["S"], mk, label=f"S_ent(R), {lab}")
    ax.set_xlabel("R")
    ax.set_ylabel("S_ent")
    labels = ["Kerr", "static", "uniform"]
    axin = ax.inset_axes([0.62, 0.12, 0.34, 0.32])
    axin.bar(np.arange(3), [out[l]["cur"]["J_phi"] for l in labels], width=0.6,
             color=["tab:red", "tab:gray", "lightgray"])
    axin.axhline(0.0, color="k", lw=0.5)
    axin.set_xticks(np.arange(3))
    axin.set_xticklabels(labels, fontsize=6)
    axin.tick_params(labelsize=6)
    axin.set_title("J_phi", fontsize=7)
    ax.set_title("Block 3: 8^3 ball entanglement and azimuthal current J_phi")
    ax.legend(fontsize=7, loc="upper left")
    fig.tight_layout()
    p1 = os.path.join(HERE, cfg.fig_main_name)
    fig.savefig(p1, dpi=130)
    plt.close(fig)

    # ---------------- rainbow figure ----------------
    fig, axs = plt.subplots(2, 2, figsize=(13, 10))
    ax = axs[0, 0]
    pos = b3["pos"]
    z_eq = b3["z_eq_site"]
    sel = np.isclose(pos[:, 2], z_eq)
    tex = helical_bloch_point(pos[sel], cfg.gamma_hel_kerr)
    A = np.array([drag_vector_potential(p, cfg.phi_drag, cfg.r0_drag) for p in pos[sel]])
    sc = ax.scatter(pos[sel, 0], pos[sel, 1], c=tex[:, 2], cmap="rainbow", s=160, marker="s")
    ax.quiver(pos[sel, 0], pos[sel, 1], tex[:, 0], tex[:, 1], color="k", alpha=0.6)
    ax.quiver(pos[sel, 0], pos[sel, 1], A[:, 0], A[:, 1], color="white", edgecolor="blue", alpha=0.9)
    fig.colorbar(sc, ax=ax, label=f"n_z(x, y, z={z_eq:+.2f})")
    ax.set_aspect("equal")
    ax.set_title(f"Block 3: helical Bloch point (gamma = pi/3), slice z = {z_eq:+.2f}; "
                 "black: n, blue: A_drag")

    ax = axs[0, 1]
    cont = b2["shadows"][(90.0, 0.9)]["contour"]
    gx, gy, img, _ = doppler_shadow_image(cont)
    ax.pcolormesh(gx, gy, img, cmap="rainbow", shading="auto")
    phi = (np.arange(48) + 0.5) * 2.0 * math.pi / 48
    al, be = np.asarray(cont["alpha"]), np.asarray(cont["beta"])
    cphi = np.arctan2(be, al)
    order = np.argsort(cphi)
    rr_c = np.hypot(al, be)
    r_tick = np.interp(phi, cphi[order], rr_c[order], period=2.0 * math.pi) + 0.5
    chi = phi + cfg.gamma_hel_kerr
    ax.quiver(r_tick * np.cos(phi), r_tick * np.sin(phi), np.cos(chi), np.sin(chi),
              color="white", headwidth=0, headlength=0, headaxislength=0, pivot="middle", scale=25)
    ax.set_aspect("equal")
    ax.set_title("Block 2: Kerr shadow + Doppler ring, a_* = 0.9, i = 90 deg; spiral ticks (GG8)")

    ax = axs[1, 0]
    for inc, mk in ((90.0, "o-"), (17.0, "s--")):
        ax.plot(spins, [b2["shadows"][(inc, a)]["metrics"]["asymmetry"] for a in cfg.spins], mk,
                label=f"asymmetry, i = {inc:.0f} deg")
    ax.set_xlabel("a_*")
    ax.set_ylabel("asymmetry")
    ax3 = ax.twinx()
    for inc, mk in ((90.0, "d-"), (17.0, "v--")):
        ax3.plot(spins, [b2["shadows"][(inc, a)]["metrics"]["d_over_rg"] for a in cfg.spins], mk,
                 color="tab:green", alpha=0.7, label=f"d / r_g, i = {inc:.0f} deg")
    ax3.axhline(cfg.eht_d_lo, color="gray", ls=":")
    ax3.axhline(cfg.eht_d_hi, color="gray", ls=":")
    ax3.set_ylabel("d / r_g (green)")
    ax.set_title("Block 2: shadow asymmetry and d / r_g vs spin")
    ax.legend(fontsize=7, loc="upper left")

    ax = axs[1, 1]
    gs = [b["gamma_hel"] / math.pi for b in b2["beta2"]]
    ax.plot(gs, [b["abs"] for b in b2["beta2"]], "o-", label="|beta_2|")
    ax.plot(gs, [b["arg"] / math.pi for b in b2["beta2"]], "s--", label="arg(beta_2) / pi")
    ax.set_xlabel("gamma_hel / pi")
    ax.set_title("Block 2: azimuthal polarization mode beta_2 vs helicity")
    ax.legend(fontsize=7)
    fig.tight_layout()
    p2 = os.path.join(HERE, cfg.fig_rainbow_name)
    fig.savefig(p2, dpi=130)
    plt.close(fig)
    return p1, p2


# ---------------------------------------------------------------------------
# Plan / run / CLI
# ---------------------------------------------------------------------------
def describe_plan(cfg: GG5Config = GG5Config()) -> str:
    return "\n".join([
        "Bridge GG5 skeleton (prepared, NOT run).",
        f"Fixed: seed={cfg.seed}, M={cfg.M}, spins a_*={cfg.spins}, inclinations={cfg.inclinations_deg} deg, "
        f"helicities/pi={tuple(round(g / math.pi, 4) for g in cfg.helicities)}, L3={cfg.L3} "
        f"({cfg.L3 ** 3} sites, {2 * cfg.L3 ** 3} spin-orbital states), t={cfg.hopping_t}, "
        f"J_H={cfg.exchange_JH}, mu={cfg.chemical_potential}, gamma_hel(Kerr)=pi/3, "
        f"Phi_drag={cfg.phi_drag}, r0={cfg.r0_drag}.",
        "Block 1: helical Bloch point Q_BP under helicity; Kerr r_+-, r_erg(theta), omega, Omega_H, kappa, T_H; "
        "Schwarzschild limit a_* = 0; uniform null control.",
        "Block 2: prograde/retrograde photon orbits (bisection), Bardeen shadow contours, centroid shift, "
        "asymmetry, d / r_g, EHT window, beta_2 vs helicity (EHT pre-check for GG8).",
        f"Block 3: 3D balls R = {cfg.ball_radii}, Kerr vs static GG4 vs uniform, J_phi, area vs volume law, "
        f"Delta S_Kerr, shell KMS beta_eff at R_ref={cfg.R_ref}.",
        "Numerical blocks run only with --run (only after an explicit user green light).",
    ])


def run_experiment(cfg: GG5Config = GG5Config()) -> None:
    np.random.seed(cfg.seed)
    b1 = run_block1(cfg)
    b2 = run_block2(cfg)
    b3 = run_block3(cfg)
    L: List[str] = ["Bridge GG5 run (topological defect as a rotating Kerr black hole)"]
    L.append("Block 1 Q_BP by helicity (rows gamma_hel/pi, columns shells):")
    for g in cfg.helicities:
        L.append(f"  gamma/pi = {g / math.pi:.4f}: " + ", ".join(f"{q:+.7f}" for q in b1["Q_table"][g]))
    L.append(f"Block 1 max ||Q_BP| - 1| = {b1['max_Q_dev']:.2e}, max |Q(gamma) - Q(0)| = {b1['max_helicity_diff']:.2e}, "
             f"max ||B|r^2 - 1| (helical, diagnostic) = {b1['max_hel_inv_dev']:.2e}")
    L.append("Block 1 uniform null control: Q = " + ", ".join(f"{q:+.1e}" for q in b1["null_Q"])
             + "; max|B| = " + ", ".join(f"{b:.1e}" for b in b1["null_B"]))
    L.append("Block 1 Kerr table: a_*, r_+, r_-, r_erg(pi/2), r_erg(0), erg gap, Omega_H, omega(r_+), kappa, T_H")
    for r in b1["rows"]:
        L.append(f"  a_* = {r['a_star']:.2f}: r_+ = {r['r_plus']:.7f}, r_- = {r['r_minus']:.7f}, "
                 f"r_erg(pi/2) = {r['r_erg_eq']:.7f}, r_erg(0) = {r['r_erg_pole']:.7f}, gap = {r['erg_gap']:.7f}, "
                 f"Omega_H = {r['Omega_H']:.7f}, omega_eq(r_+) = {r['omega_horizon_eq']:.7f}, "
                 f"kappa = {r['kappa']:.7f}, T_H = {r['T_H']:.7f}")
    L.append("Block 1 checks: " + ", ".join(f"{k} = {v}" for k, v in b1["checks"].items()))
    L.append(f"Block 1 verdict: {b1['verdict']}")

    L.append("Block 2 photon orbits: " + "; ".join(
        f"a_* = {o['a_star']:.2f}: r_ph^- = {o['r_ph_minus']:.7f}, r_ph^+ = {o['r_ph_plus']:.7f}"
        for o in b2["orbits"]))
    for inc in cfg.inclinations_deg:
        for a in cfg.spins:
            m = b2["shadows"][(inc, a)]["metrics"]
            L.append(f"Block 2 shadow i = {inc:.0f} deg, a_* = {a:.2f}: shift = {m['centroid_shift']:+.6f}, "
                     f"width = {m['width']:.6f}, height = {m['height']:.6f}, asymmetry = {m['asymmetry']:.6f}, "
                     f"axis ratio = {m['axis_ratio']:.6f}, d / r_g (area) = {m['d_over_rg']:.5f}, "
                     f"width / r_g = {m['d_width_over_rg']:.5f}")
    L.append(f"Block 2 GG4 reference d / r_g = 6 sqrt3 = {b2['d_gg4']:.5f}")
    for b in b2["beta2"]:
        L.append(f"Block 2 beta_2: gamma/pi = {b['gamma_hel'] / math.pi:.4f}: beta_2 = {b['re']:+.7f} {b['im']:+.7f} i, "
                 f"|beta_2| = {b['abs']:.7f}, arg = {b['arg']:+.7f} (2 gamma = {2 * b['gamma_hel']:+.7f})")
    L.append("Block 2 checks: " + ", ".join(f"{k} = {v}" for k, v in b2["checks"].items()))
    L.append(f"Block 2 verdict: {b2['verdict']}")

    out = b3["out"]
    L.append(f"Block 3 lattice: min site r = {b3['min_r']:.5f}, nearest positive site plane z_eq = {b3['z_eq_site']:+.3f}")
    for lab in ("Kerr", "static", "uniform"):
        o = out[lab]
        L.append(f"Block 3 {lab}: N_occ = {o['n_occ']}, gap = {o['gap']:.5f}, J_phi = {o['cur']['J_phi']:+.6e} "
                 f"(band bonds = {o['cur']['n_band_bonds']}, |z_mid| = {o['cur']['z_eq_mid']:.3f}, "
                 f"max bond |J| = {o['cur']['max_abs_bond_current']:.3e}), S_ent(R_ref) = {o['S_ref']:.5f}, "
                 f"beta_eff = {o['beta_eff']:.6f}, residual = {o['beta_resid']:.2e}")
    L.append("Block 3 table: R, sites, S_Kerr, S_static, S_uniform, Delta S_Kerr")
    for k, R in enumerate(b3["R"]):
        L.append(f"  R = {R:.1f}: sites = {out['Kerr']['n_ball'][k]}, S_Kerr = {out['Kerr']['S'][k]:.5f}, "
                 f"S_static = {out['static']['S'][k]:.5f}, S_uniform = {out['uniform']['S'][k]:.5f}, "
                 f"Delta S_Kerr = {b3['dS_kerr'][k]:+.5f}")
    for lab in ("Kerr", "static", "uniform"):
        fa, fv = b3["fits"][lab]
        L.append(f"Block 3 {lab} fits: area R^2 = {fa['r2']:.5f}, volume R^2 = {fv['r2']:.5f}")
    L.append("Block 3 checks: " + ", ".join(f"{k} = {v}" for k, v in b3["checks"].items()))
    L.append(f"Block 3 verdict: {b3['verdict']}")

    verdicts = [b1["verdict"], b2["verdict"], b3["verdict"]]
    overall = PASS if all(v == PASS for v in verdicts) else (FAIL if all(v == FAIL for v in verdicts) else PARTIAL)
    L.append(f"Overall verdict: {overall} (Block 1 {verdicts[0]}, Block 2 {verdicts[1]}, Block 3 {verdicts[2]})")
    p1, p2 = generate_figures(cfg, b1, b2, b3)
    L.append(f"Figures: {os.path.basename(p1)}, {os.path.basename(p2)}")
    text = "\n".join(L)
    print(text)
    with open(os.path.join(HERE, cfg.log_name), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Bridge GG5 skeleton (prepared, not run).")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true", help="print the plan and fixed parameters only (default)")
    group.add_argument("--run", action="store_true", help="execute the numerical blocks (only after a green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment(GG5Config())
    else:
        print(describe_plan(GG5Config()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
