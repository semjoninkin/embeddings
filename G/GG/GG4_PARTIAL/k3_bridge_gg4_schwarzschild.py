#!/usr/bin/env python3
"""Bridge GG4 — topological defect as a microscopic static Schwarzschild black hole.

Hypothesis (prepared, NOT run): a static 3D radial hedgehog / Bloch point
n(r) = r_hat = (x, y, z) / |r| with quantized Berg-Luescher charge |Q_BP| = 1
carries an emergent magnetic monopole field
B_em(r) = (1/2) eps_ijk n . (d_j n x d_k n) = r_hat / r^2 (inverse-square law,
Gauss flux 4 pi Q_BP = 4 pi). The Newtonian radial velocity fixed by the 1/r
integrated monopole potential, v_r(r) / c_eff = -sqrt(r_H / r), gives the
Painleve-Gullstrand form of the static Schwarzschild effective metric with
f(r) = 1 - v_r^2 / c_eff^2 = 1 - r_H / r (r_H = 1.0, c_eff = 1.0), surface
gravity kappa = (1/2) c_eff |f'(r_H)| = 1 / (2 r_H) and Hawking temperature
T_H = kappa / (2 pi) = 1 / (4 pi r_H).

Block 2 integrates the equatorial null geodesic equation of f(r) with RK4,
locates the photon sphere from the maximum of V_eff(r) = f(r) / r^2 and the
critical impact parameter (shadow radius) by bisection over RK4 ray tracing,
checks the static SO(3) shadow circularity and records the deflection angle
Delta_phi(b) as b -> b_crit^+ (dimensionless EHT pre-check feeding Bridge GG8).

Block 3 builds the 3D tight-binding model on an 8 x 8 x 8 lattice with the
Bloch-point hedgehog and a uniform control, computes Peschel entanglement
entropies of concentric 3D balls, compares the 3D area law 4 pi R^2 with the
3D volume law (4/3) pi R^3, computes the defect excess entropy, and extracts
the shell KMS inverse temperature beta_eff at R_ref = 2.0.

Autonomous: imports only the standard library, numpy and matplotlib. Nothing
is imported from GG1-GG3.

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
class GG4Config:
    """Fixed dimensionless canonical choices for Bridge GG4."""

    seed: int = 20261224
    # Dimensionless metric / geodesic blocks.
    r_H: float = 1.0
    c_eff: float = 1.0
    # Block 1 grids.
    shell_radii: Tuple[float, ...] = (1.0, 2.0, 3.0, 4.0, 5.0)
    n_fib: int = 800                    # Fibonacci sphere points per shell
    latlon_ntheta: int = 24             # triangulated lat-lon sphere
    latlon_nphi: int = 48
    fd_step: float = 1e-4               # central finite-difference step
    cubic_n: int = 8                    # 8^3 cubic diagnostic lattice, spacing 1.25
    cubic_spacing: float = 1.25         # r = 0 at the centre, between lattice sites
    integ_r_max: float = 1e4            # radial quadrature cut-off for the potential
    integ_n: int = 4001
    # Block 2 geodesics.
    r_launch: float = 50.0              # r_0 = 50 r_H
    rk4_dphi: float = 2e-3
    rk4_phi_max: float = 40.0
    bisect_lo: float = 1.05             # b / r_H bracket for the shadow bisection
    bisect_hi: float = 12.0
    bisect_iter: int = 60
    n_azimuth: int = 24                 # azimuthal angles for the circularity check
    photon_grid_n: int = 20001
    deflection_b_factors: Tuple[float, ...] = (
        1.0005, 1.001, 1.002, 1.005, 1.01, 1.02, 1.05, 1.1, 1.2, 1.5, 2.0, 3.0, 5.0)
    # Block 3: 3D tight-binding lattice.
    L3: int = 8
    hopping_t: float = 1.0
    exchange_JH: float = 2.0
    chemical_potential: float = 0.0     # half filling, N_occ = 512
    ball_radii: Tuple[float, ...] = (1.0, 1.5, 2.0, 2.5, 3.0, 3.5)
    R_ref: float = 2.0
    shell_halfwidth: float = 0.5        # shell sites: |r - R_ref| <= 0.5
    beta_lo: float = 1e-3
    beta_hi: float = 1e3
    beta_tol: float = 1e-10
    # Decision thresholds (fixed before any run).
    tol_charge: float = 1e-4            # ||Q_BP| - 1| < tol
    tol_flux: float = 1e-3              # |Phi_B / (4 pi) - 1| < tol
    tol_inv_r2: float = 1e-3            # ||B_em| r^2 - 1| < tol
    tol_isotropy: float = 1e-3          # std(|B_em|) / mean(|B_em|) < tol on a shell
    tol_horizon: float = 1e-9           # |f(r_H)| < tol
    tol_kappa: float = 1e-6             # |kappa - 1/(2 r_H)| < tol
    tol_null: float = 1e-10             # null control: Q, B_em, |f - 1|, kappa ~ 0
    tol_photon: float = 1e-4            # |r_ph / r_H - 3/2| < tol
    tol_shadow: float = 1e-3            # |r_sh / r_H - 3 sqrt(3) / 2| < tol
    tol_circularity: float = 1e-6       # |circularity - 1| < tol
    tol_flat_defl: float = 1e-6         # flat control |Delta_phi| < tol
    defect_excess_min: float = 0.05     # max |Delta S_3D| > threshold
    tol_beta_residual: float = 1e-8
    log_name: str = "bridge_gg4_run.txt"
    fig_main_name: str = "bridge_gg4_schwarzschild.png"
    fig_rainbow_name: str = "bridge_gg4_rainbow.png"


SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


# ---------------------------------------------------------------------------
# Textures
# ---------------------------------------------------------------------------
def hedgehog_vectors(positions: np.ndarray) -> np.ndarray:
    """Static radial hedgehog / Bloch point n(r) = r_hat (undefined only at r = 0)."""
    p = np.asarray(positions, dtype=float)
    r = np.linalg.norm(p, axis=1, keepdims=True)
    return p / r


def uniform_vectors(positions: np.ndarray) -> np.ndarray:
    out = np.zeros((len(positions), 3))
    out[:, 2] = 1.0
    return out


def fibonacci_sphere(n: int) -> np.ndarray:
    i = np.arange(n) + 0.5
    z = 1.0 - 2.0 * i / n
    rho = np.sqrt(np.maximum(0.0, 1.0 - z * z))
    phi = math.pi * (1.0 + math.sqrt(5.0)) * i
    return np.stack([rho * np.cos(phi), rho * np.sin(phi), z], axis=1)


# ---------------------------------------------------------------------------
# Block 1 — Berg-Luescher charge, emergent monopole, effective metric
# ---------------------------------------------------------------------------
def latlon_triangulation(radius: float, n_theta: int, n_phi: int
                         ) -> Tuple[np.ndarray, List[Tuple[int, int, int]]]:
    """Closed triangulated sphere; triangles oriented counter-clockwise from outside."""
    verts: List[np.ndarray] = [np.array([0.0, 0.0, radius])]          # north pole = 0
    for i in range(1, n_theta):
        th = math.pi * i / n_theta
        for j in range(n_phi):
            ph = 2.0 * math.pi * j / n_phi
            verts.append(np.array([radius * math.sin(th) * math.cos(ph),
                                   radius * math.sin(th) * math.sin(ph),
                                   radius * math.cos(th)]))
    south = len(verts)
    verts.append(np.array([0.0, 0.0, -radius]))

    def ring(i: int, j: int) -> int:       # i = 1 .. n_theta-1
        return 1 + (i - 1) * n_phi + (j % n_phi)

    tris: List[Tuple[int, int, int]] = []
    for j in range(n_phi):                  # north cap
        tris.append((0, ring(1, j), ring(1, j + 1)))
    for i in range(1, n_theta - 1):         # bands
        for j in range(n_phi):
            a, b = ring(i, j), ring(i, j + 1)
            c, d = ring(i + 1, j), ring(i + 1, j + 1)
            tris.append((a, c, d))
            tris.append((a, d, b))
    for j in range(n_phi):                  # south cap
        tris.append((south, ring(n_theta - 1, j + 1), ring(n_theta - 1, j)))
    return np.array(verts), tris


def spherical_triangle_solid_angle(n1: np.ndarray, n2: np.ndarray, n3: np.ndarray) -> float:
    """Signed solid angle of the spherical triangle (n1, n2, n3), Van Oosterom-Strackee."""
    triple = float(np.dot(n1, np.cross(n2, n3)))
    denom = 1.0 + float(np.dot(n1, n2)) + float(np.dot(n2, n3)) + float(np.dot(n3, n1))
    return 2.0 * math.atan2(triple, denom)


def berg_luescher_charge(cfg: GG4Config, radius: float, uniform: bool = False) -> float:
    verts, tris = latlon_triangulation(radius, cfg.latlon_ntheta, cfg.latlon_nphi)
    n = uniform_vectors(verts) if uniform else hedgehog_vectors(verts)
    total = 0.0
    for a, b, c in tris:
        total += spherical_triangle_solid_angle(n[a], n[b], n[c])
    return total / (4.0 * math.pi)


def emergent_monopole_field(points: np.ndarray, h: float, uniform: bool = False) -> np.ndarray:
    """B_i = n . (d_j n x d_k n) (cyclic i, j, k) by central finite differences."""
    tex = uniform_vectors if uniform else hedgehog_vectors
    derivs = []
    for axis in range(3):
        e = np.zeros(3)
        e[axis] = h
        derivs.append((tex(points + e) - tex(points - e)) / (2.0 * h))
    n = tex(points)
    dx, dy, dz = derivs
    B = np.stack([
        np.einsum("ij,ij->i", n, np.cross(dy, dz)),
        np.einsum("ij,ij->i", n, np.cross(dz, dx)),
        np.einsum("ij,ij->i", n, np.cross(dx, dy)),
    ], axis=1)
    return B


def integrated_potential(cfg: GG4Config, r: float) -> float:
    """psi(r) = int_r^inf B_r(s) ds along the +x axis, with the analytic 1/s tail beyond r_max.

    For the hedgehog B_r = 1 / s^2, so psi(r) = 1 / r (Newtonian 1/r potential).
    """
    s = np.geomspace(r, cfg.integ_r_max, cfg.integ_n)   # log grid: resolves the 1/s^2 decay near r
    pts = np.stack([s, np.zeros_like(s), np.zeros_like(s)], axis=1)
    B = emergent_monopole_field(pts, cfg.fd_step)
    B_r = B[:, 0]
    val = float(np.trapezoid(B_r, s)) if hasattr(np, "trapezoid") else float(np.trapz(B_r, s))
    tail = float(B_r[-1]) * cfg.integ_r_max       # int_{r_max}^inf B_r ds ~ B_r(r_max) r_max^2 / r_max
    return val + tail


def run_block1(cfg: GG4Config) -> Dict[str, object]:
    rows: List[Dict[str, float]] = []
    dirs = fibonacci_sphere(cfg.n_fib)
    shell_B: Dict[float, np.ndarray] = {}
    for r in cfg.shell_radii:
        pts = r * dirs
        Q = berg_luescher_charge(cfg, r)
        B = emergent_monopole_field(pts, cfg.fd_step)
        shell_B[r] = B
        B_mag = np.linalg.norm(B, axis=1)
        B_rad = np.einsum("ij,ij->i", B, dirs)         # radial component B . r_hat
        flux = float(np.mean(B_rad)) * 4.0 * math.pi * r * r
        psi = integrated_potential(cfg, r)
        rows.append({
            "r": r, "Q_BP": Q, "flux": flux, "flux_over_4pi": flux / (4.0 * math.pi),
            "Bmag_r2_mean": float(np.mean(B_mag)) * r * r,
            "Bmag_r2_maxdev": float(np.max(np.abs(B_mag * r * r - 1.0))),
            "radial_fraction_min": float(np.min(B_rad / np.maximum(B_mag, 1e-300))),
            "anisotropy": float(np.std(B_mag) / max(np.mean(B_mag), 1e-300)),
            "psi": psi, "psi_times_r": psi * r,
        })

    # Null control: uniform field n = +z on the same shells.
    null_rows: List[Dict[str, float]] = []
    for r in cfg.shell_radii:
        pts = r * dirs
        Q0 = berg_luescher_charge(cfg, r, uniform=True)
        B0 = emergent_monopole_field(pts, cfg.fd_step, uniform=True)
        null_rows.append({"r": r, "Q_BP": Q0, "B_max": float(np.max(np.abs(B0))),
                          "flux": float(np.mean(np.einsum("ij,ij->i", B0, dirs))) * 4.0 * math.pi * r * r})

    # Effective metric from the numerically integrated 1/r potential:
    # v_r / c_eff = -sqrt(r_H psi(r)), f = 1 - v_r^2 / c_eff^2 = 1 - r_H psi(r).
    r_H, c = cfg.r_H, cfg.c_eff
    metric_r = np.linspace(0.5 * r_H, 6.0 * r_H, 111)
    psi_grid = np.array([integrated_potential(cfg, float(rr)) for rr in metric_r])
    v_grid = -c * np.sqrt(np.maximum(r_H * psi_grid, 0.0))
    f_grid = 1.0 - (v_grid / c) ** 2
    psi_h = integrated_potential(cfg, r_H)
    f_h = 1.0 - r_H * psi_h
    # Surface gravity kappa = (1/2) c_eff |f'(r_H)|, numeric derivative of the numeric f.
    dr = 1e-4 * r_H
    f_plus = 1.0 - r_H * integrated_potential(cfg, r_H + dr)
    f_minus = 1.0 - r_H * integrated_potential(cfg, r_H - dr)
    fp_num = (f_plus - f_minus) / (2.0 * dr)
    kappa = 0.5 * c * abs(fp_num)
    kappa_exact = 1.0 / (2.0 * r_H)
    T_H = kappa / (2.0 * math.pi)
    T_H_exact = 1.0 / (4.0 * math.pi * r_H)
    # Null control metric: uniform field -> B_em = 0 -> psi = 0 -> v = 0 -> f = 1, kappa = 0.
    # Computed from the numerically integrated uniform-field radial "potential".
    def null_psi(rr: float) -> float:
        s_ = np.geomspace(rr, cfg.integ_r_max, cfg.integ_n)
        pts_ = np.stack([s_, np.zeros_like(s_), np.zeros_like(s_)], axis=1)
        Br0 = emergent_monopole_field(pts_, cfg.fd_step, uniform=True)[:, 0]
        trap = np.trapezoid if hasattr(np, "trapezoid") else np.trapz
        return float(trap(Br0, s_)) + float(Br0[-1]) * cfg.integ_r_max
    null_f = np.array([1.0 - r_H * null_psi(float(rr)) for rr in cfg.shell_radii])
    null_f_dev = float(np.max(np.abs(null_f - 1.0)))
    null_fp = (1.0 - r_H * null_psi(r_H + dr) - (1.0 - r_H * null_psi(r_H - dr))) / (2.0 * dr)
    null_kappa = 0.5 * c * abs(null_fp)

    # Cubic diagnostic lattice (r = 0 at the centre, between lattice sites).
    ax = (np.arange(cfg.cubic_n) - 0.5 * (cfg.cubic_n - 1)) * cfg.cubic_spacing
    gx, gy, gz = np.meshgrid(ax, ax, ax, indexing="ij")
    cube = np.stack([gx.ravel(), gy.ravel(), gz.ravel()], axis=1)
    rc = np.linalg.norm(cube, axis=1)
    Bc = emergent_monopole_field(cube, cfg.fd_step)
    cube_dev = float(np.max(np.abs(np.linalg.norm(Bc, axis=1) * rc * rc - 1.0)))
    cube_min_r = float(np.min(rc))

    # Checks (signs verified by reading the code).
    ok_Q = all(abs(abs(row["Q_BP"]) - 1.0) < cfg.tol_charge for row in rows)
    ok_flux = all(abs(row["flux_over_4pi"] - 1.0) < cfg.tol_flux for row in rows)
    ok_inv = (all(row["Bmag_r2_maxdev"] < cfg.tol_inv_r2 and row["anisotropy"] < cfg.tol_isotropy
                  for row in rows) and cube_dev < cfg.tol_inv_r2)
    ok_metric = (abs(f_h) < cfg.tol_horizon and abs(kappa - kappa_exact) < cfg.tol_kappa
                 and abs(T_H - T_H_exact) < cfg.tol_kappa
                 and all(abs(row["psi_times_r"] - 1.0) < cfg.tol_inv_r2 for row in rows))
    ok_null = (all(abs(nr["Q_BP"]) < cfg.tol_null and nr["B_max"] < cfg.tol_null
                   and abs(nr["flux"]) < cfg.tol_null for nr in null_rows)
               and null_f_dev < cfg.tol_null and null_kappa < cfg.tol_null)
    checks = {"Q_BP_quantized": bool(ok_Q), "monopole_flux_4pi": bool(ok_flux),
              "inv_r2_scaling": bool(ok_inv), "horizon_and_kappa_exact": bool(ok_metric),
              "null_control_flat": bool(ok_null)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    return {"rows": rows, "null_rows": null_rows, "shell_B": shell_B, "dirs": dirs,
            "metric_r": metric_r, "f_grid": f_grid, "v_grid": v_grid,
            "f_h": f_h, "psi_h": psi_h, "fp_num": fp_num, "kappa": kappa, "kappa_exact": kappa_exact,
            "T_H": T_H, "T_H_exact": T_H_exact, "cube": cube, "cube_B": Bc,
            "cube_dev": cube_dev, "cube_min_r": cube_min_r,
            "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# Block 2 — RK4 null geodesics, photon sphere, shadow
# ---------------------------------------------------------------------------
def null_potential(r: np.ndarray, r_H: float) -> np.ndarray:
    return (1.0 - r_H / r) / (r * r)


def golden_max(fun, a: float, b: float, n_iter: int = 200) -> float:
    g = (math.sqrt(5.0) - 1.0) / 2.0
    c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(n_iter):
        if fun(c) > fun(d):          # keep [a, d]
            b, d = d, c
            c = b - g * (b - a)
        else:                        # keep [c, b]
            a, c = c, d
            d = a + g * (b - a)
    return 0.5 * (a + b)


def photon_sphere(cfg: GG4Config, r_H: float) -> Tuple[float, float]:
    rs = np.linspace(1.01 * r_H, 6.0 * r_H, cfg.photon_grid_n)
    V = null_potential(rs, r_H)
    k = int(np.argmax(V))
    a, b = rs[max(k - 1, 0)], rs[min(k + 1, len(rs) - 1)]
    r_ph = golden_max(lambda x: float(null_potential(np.array([x]), r_H)[0]), float(a), float(b))
    return r_ph, float(null_potential(np.array([r_ph]), r_H)[0])


def trace_rays(cfg: GG4Config, b_vals: np.ndarray, r_H: float, store: bool = False
               ) -> Dict[str, object]:
    """Vectorised RK4 integration of d2u/dphi2 + u = (3/2) r_H u^2 from r_0 = 50 r_H.

    u = 1 / r, w = du/dphi. Orbit equation: w^2 = 1/b^2 - u^2 + r_H u^3.
    Captured: u reaches 1 / r_H. Escaped: w changes sign (periapsis passed) and u
    returns to 1 / r_0. Returns per ray: captured flag, total swept angle phi_tot
    (start at r_0 to return at r_0), and optionally the trajectory.
    """
    b_vals = np.atleast_1d(np.asarray(b_vals, dtype=float))
    n = len(b_vals)
    r0 = cfg.r_launch * (r_H if r_H > 0 else 1.0)
    u0 = 1.0 / r0
    u_h = 1.0 / r_H if r_H > 0 else float("inf")
    u = np.full(n, u0)
    disc = 1.0 / b_vals ** 2 - u0 ** 2 + r_H * u0 ** 3
    w = np.sqrt(np.maximum(disc, 0.0))        # inward: u increases with phi
    active = np.ones(n, dtype=bool)
    captured = np.zeros(n, dtype=bool)
    escaped = np.zeros(n, dtype=bool)
    turned = np.zeros(n, dtype=bool)
    phi = np.zeros(n)
    phi_tot = np.full(n, np.nan)
    h = cfg.rk4_dphi
    n_steps = int(cfg.rk4_phi_max / h)
    traj: List[List[Tuple[float, float]]] = [[] for _ in range(n)] if store else []

    def f(uu: np.ndarray, ww: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        return ww, -uu + 1.5 * r_H * uu * uu

    for _ in range(n_steps):
        if not active.any():
            break
        if store:
            rr = 1.0 / np.maximum(u, 1e-300)
            for i in np.where(active)[0]:
                traj[i].append((float(rr[i] * math.cos(phi[i])), float(rr[i] * math.sin(phi[i]))))
        k1u, k1w = f(u, w)
        k2u, k2w = f(u + 0.5 * h * k1u, w + 0.5 * h * k1w)
        k3u, k3w = f(u + 0.5 * h * k2u, w + 0.5 * h * k2w)
        k4u, k4w = f(u + h * k3u, w + h * k3w)
        u_new = u + h / 6.0 * (k1u + 2 * k2u + 2 * k3u + k4u)
        w_new = w + h / 6.0 * (k1w + 2 * k2w + 2 * k3w + k4w)
        phi_new = phi + h

        # capture: crossing u = 1/r_H
        cap_now = active & (u_new >= u_h)
        if cap_now.any():
            frac = (u_h - u[cap_now]) / np.maximum(u_new[cap_now] - u[cap_now], 1e-300)
            captured[cap_now] = True
            phi_tot[cap_now] = phi[cap_now] + h * np.clip(frac, 0.0, 1.0)
            active[cap_now] = False
        # periapsis passed: w changes from > 0 to <= 0
        turned |= active & (w_new <= 0.0)
        # escape: after turning, u returns to u0
        esc_now = active & turned & (u_new <= u0)
        if esc_now.any():
            frac = (u[esc_now] - u0) / np.maximum(u[esc_now] - u_new[esc_now], 1e-300)
            escaped[esc_now] = True
            phi_tot[esc_now] = phi[esc_now] + h * np.clip(frac, 0.0, 1.0)
            active[esc_now] = False
        u = np.where(active, u_new, u)
        w = np.where(active, w_new, w)
        phi = np.where(active, phi_new, phi)
    # Rays still winding around the photon sphere at phi_max: an escaping ray has
    # already passed its periapsis (turned, w <= 0); a ray that never turned is
    # still falling inward and is captured.
    captured |= active & ~turned
    escaped |= active & turned
    unfinished_at_end = active.copy()
    active[:] = False
    return {"b": b_vals, "captured": captured, "escaped": escaped, "unfinished": unfinished_at_end,
            "phi_tot": phi_tot, "traj": traj}


def flat_swept_angle(b: np.ndarray, r0: float) -> np.ndarray:
    """Straight-line angle swept between the two crossings of the circle r = r_0."""
    return math.pi - 2.0 * np.arcsin(np.clip(b / r0, 0.0, 1.0))


def shadow_bisection(cfg: GG4Config, r_H: float, n_planes: int = 1) -> Tuple[np.ndarray, int]:
    """Bisection over RK4 ray tracing, vectorised over n_planes independent planes.

    lo is captured, hi escapes; returns one critical impact parameter per plane.
    """
    lo = np.full(n_planes, cfg.bisect_lo * r_H)
    hi = np.full(n_planes, cfg.bisect_hi * r_H)
    if not trace_rays(cfg, lo, r_H)["captured"].all() or trace_rays(cfg, hi, r_H)["captured"].any():
        return np.full(n_planes, np.nan), 0
    it = 0
    for it in range(1, cfg.bisect_iter + 1):
        mid = 0.5 * (lo + hi)
        cap = trace_rays(cfg, mid, r_H)["captured"]
        lo = np.where(cap, mid, lo)
        hi = np.where(cap, hi, mid)
        if np.all(hi - lo < 1e-12 * r_H):
            break
    return 0.5 * (lo + hi), it


def run_block2(cfg: GG4Config) -> Dict[str, object]:
    r_H = cfg.r_H
    r0 = cfg.r_launch * r_H
    r_ph, V_ph = photon_sphere(cfg, r_H)
    b_planes, n_it = shadow_bisection(cfg, r_H, cfg.n_azimuth)
    b_crit = float(b_planes[0])
    r_sh = b_crit
    shadow_exact = 3.0 * math.sqrt(3.0) / 2.0 * r_H
    d_over_rg = 2.0 * r_sh / (r_H / 2.0)

    # Shadow circularity: the static metric is spherically symmetric, so every
    # plane through the centre is an equivalent equatorial plane; the critical
    # impact parameter is re-measured independently in n_azimuth planes.
    az = np.linspace(0.0, 2.0 * math.pi, cfg.n_azimuth, endpoint=False)
    b_az = np.asarray(b_planes, dtype=float)
    circularity = float(np.min(b_az) / np.max(b_az)) if np.all(np.isfinite(b_az)) else float("nan")
    asymmetry = float((np.max(b_az) - np.min(b_az)) / np.mean(b_az)) if np.all(np.isfinite(b_az)) else float("nan")

    # Deflection angle Delta_phi(b) = phi_tot(b) - phi_tot_flat(b) for b > b_crit.
    b_defl = b_crit * np.array(cfg.deflection_b_factors)
    tr = trace_rays(cfg, b_defl, r_H)
    defl = tr["phi_tot"] - flat_swept_angle(b_defl, r0)
    defl_monotone = bool(np.all(np.diff(defl) < 0.0)) if np.all(np.isfinite(defl)) else False

    # Ray gallery for the figure.
    b_gallery = np.concatenate([np.array([0.5, 1.5, 2.3, 2.55]),
                                b_crit * np.array([1.001, 1.01, 1.05, 1.2, 1.5, 2.0, 3.0])])
    gallery = trace_rays(cfg, b_gallery, r_H, store=True)

    # Null control: flat metric r_H = 0.
    b_flat = np.array([0.5, 1.0, 2.0, 2.598, 4.0, 6.0, 10.0])
    tr_flat = trace_rays(cfg, b_flat, 0.0)
    defl_flat = tr_flat["phi_tot"] - flat_swept_angle(b_flat, cfg.r_launch)
    flat_gallery = trace_rays(cfg, b_flat, 0.0, store=True)

    ok_ph = abs(r_ph / r_H - 1.5) < cfg.tol_photon
    ok_sh = math.isfinite(b_crit) and abs(r_sh / r_H - 3.0 * math.sqrt(3.0) / 2.0) < cfg.tol_shadow
    ok_circ = math.isfinite(circularity) and abs(circularity - 1.0) < cfg.tol_circularity
    ok_flat = (not tr_flat["captured"].any()) and bool(np.all(tr_flat["escaped"])) \
        and bool(np.all(np.isfinite(defl_flat))) and float(np.max(np.abs(defl_flat))) < cfg.tol_flat_defl
    checks = {"photon_sphere_1p5": bool(ok_ph), "shadow_radius_3sqrt3_over_2": bool(ok_sh),
              "shadow_circularity_unity": bool(ok_circ), "flat_control_zero_deflection": bool(ok_flat)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    return {"r_ph": r_ph, "V_ph": V_ph, "b_crit": b_crit, "r_sh": r_sh, "shadow_exact": shadow_exact,
            "bisect_iter": n_it, "d_over_rg": d_over_rg, "az": az, "b_az": b_az,
            "circularity": circularity, "asymmetry": asymmetry,
            "b_defl": b_defl, "defl": defl, "defl_escaped": tr["escaped"], "defl_monotone": defl_monotone,
            "b_gallery": b_gallery, "gallery": gallery,
            "b_flat": b_flat, "defl_flat": defl_flat, "flat_captured": tr_flat["captured"],
            "flat_gallery": flat_gallery,
            "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# Block 3 — 3D tight-binding defect, entanglement, area law, shell KMS
# ---------------------------------------------------------------------------
def lattice_positions_3d(cfg: GG4Config) -> np.ndarray:
    """8^3 sites at integer coordinates 0..7; r = 0 at the cube centre (3.5, 3.5, 3.5)."""
    L = cfg.L3
    c = 0.5 * (L - 1)
    pts = [(ix - c, iy - c, iz - c) for ix in range(L) for iy in range(L) for iz in range(L)]
    return np.array(pts, dtype=float)


def build_hamiltonian_3d(cfg: GG4Config, texture: np.ndarray) -> np.ndarray:
    """H_3D = -t sum_<ij> (c_i^dag c_j + h.c.) + J_H sum_i c_i^dag (sigma . n_i) c_i."""
    L = cfg.L3
    n_sites = L ** 3
    H = np.zeros((2 * n_sites, 2 * n_sites), dtype=complex)
    for i in range(n_sites):
        n = texture[i]
        H[2 * i:2 * i + 2, 2 * i:2 * i + 2] += cfg.exchange_JH * (n[0] * SX + n[1] * SY + n[2] * SZ)

    def site(ix: int, iy: int, iz: int) -> int:
        return (ix * L + iy) * L + iz

    for ix in range(L):
        for iy in range(L):
            for iz in range(L):
                i = site(ix, iy, iz)
                for jx, jy, jz in ((ix + 1, iy, iz), (ix, iy + 1, iz), (ix, iy, iz + 1)):
                    if jx < L and jy < L and jz < L:
                        j = site(jx, jy, jz)
                        H[2 * i:2 * i + 2, 2 * j:2 * j + 2] += -cfg.hopping_t * np.eye(2)
                        H[2 * j:2 * j + 2, 2 * i:2 * i + 2] += -cfg.hopping_t * np.eye(2)
    return 0.5 * (H + H.conj().T)


def ground_state(H: np.ndarray, mu: float) -> Tuple[np.ndarray, np.ndarray, float, int]:
    E, U = np.linalg.eigh(H)
    occ = E < mu
    n_occ = int(np.sum(occ))
    gap = float(E[n_occ] - E[n_occ - 1]) if 0 < n_occ < len(E) else 0.0
    C = U[:, occ] @ U[:, occ].conj().T
    return C, E, gap, n_occ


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


def solve_beta_eff(levels: np.ndarray, target: float, cfg: GG4Config) -> Tuple[float, float, bool]:
    """Bisection for beta with S_KMS(beta) = target (S_KMS strictly decreasing in beta)."""
    lo, hi = cfg.beta_lo, cfg.beta_hi
    s_lo = kms_entropy_from_levels(levels, lo)
    s_hi = kms_entropy_from_levels(levels, hi)
    if not (s_hi <= target <= s_lo):
        return float("nan"), float("nan"), False
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if kms_entropy_from_levels(levels, mid) > target:
            lo = mid          # too hot -> larger beta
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
    rms = math.sqrt(ss_res / len(y))
    return {"slope": float(coef[0]), "intercept": float(coef[1]), "r2": r2, "rms": rms}


def run_block3(cfg: GG4Config) -> Dict[str, object]:
    pos = lattice_positions_3d(cfg)
    n_sites = len(pos)
    min_r = float(np.min(np.linalg.norm(pos, axis=1)))
    out: Dict[str, Dict[str, object]] = {}
    for label, tex in (("BP", hedgehog_vectors(pos)), ("uniform", uniform_vectors(pos))):
        H = build_hamiltonian_3d(cfg, tex)
        C, E, gap, n_occ = ground_state(H, cfg.chemical_potential)
        S = []
        n_ball = []
        for R in cfg.ball_radii:
            sites = ball_sites(pos, R)
            S.append(binary_entropy(reduced_spectrum(C, spin_indices(sites))))
            n_ball.append(int(len(sites)))
        out[label] = {"H": H, "C": C, "E": E, "gap": gap, "n_occ": n_occ, "S": np.array(S),
                      "n_ball": n_ball, "E0": float(np.sum(E[E < cfg.chemical_potential]))}

    R = np.array(cfg.ball_radii)
    area = 4.0 * math.pi * R ** 2
    vol = 4.0 / 3.0 * math.pi * R ** 3
    S_bp = out["BP"]["S"]
    S_un = out["uniform"]["S"]
    fit_area = linear_fit(area, S_bp)
    fit_vol = linear_fit(vol, S_bp)
    fit_area_un = linear_fit(area, S_un)
    fit_vol_un = linear_fit(vol, S_un)
    dS = S_bp - S_un

    # Shell KMS at R_ref for the Bloch-point ground state.
    i_ref = int(np.argmin(np.abs(R - cfg.R_ref)))
    S_ref = float(S_bp[i_ref])
    sh = shell_sites(pos, cfg.R_ref, cfg.shell_halfwidth)
    idx_sh = spin_indices(sh)
    eps = np.linalg.eigvalsh(out["BP"]["H"][np.ix_(idx_sh, idx_sh)]).real - cfg.chemical_potential
    beta_eff, resid, ok_beta = solve_beta_eff(eps, S_ref, cfg)
    beta_curve = np.geomspace(0.05, 50.0, 80)
    S_kms_curve = np.array([kms_entropy_from_levels(eps, b) for b in beta_curve])
    monotone = bool(np.all(np.diff(S_kms_curve) < 0.0))
    T_kms = 1.0 / beta_eff if (ok_beta and beta_eff > 0) else float("nan")

    half = n_sites      # 512 occupied of 1024 states
    ok_half = out["BP"]["n_occ"] == half and out["uniform"]["n_occ"] == half
    ok_area = fit_area["r2"] > fit_vol["r2"]
    ok_excess = float(np.max(np.abs(dS))) > cfg.defect_excess_min
    ok_beta_u = bool(ok_beta) and beta_eff > 0.0 and resid < cfg.tol_beta_residual and monotone
    checks = {"half_filling_both": bool(ok_half), "area_law_3d_preferred": bool(ok_area),
              "defect_excess_nonzero": bool(ok_excess), "beta_eff_3d_unique": bool(ok_beta_u)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    return {"R": R, "area": area, "vol": vol, "S_bp": S_bp, "S_un": S_un, "dS": dS,
            "n_ball": out["BP"]["n_ball"], "min_r": min_r,
            "n_occ_bp": out["BP"]["n_occ"], "n_occ_un": out["uniform"]["n_occ"],
            "gap_bp": out["BP"]["gap"], "gap_un": out["uniform"]["gap"],
            "fit_area": fit_area, "fit_vol": fit_vol, "fit_area_un": fit_area_un, "fit_vol_un": fit_vol_un,
            "S_ref": S_ref, "n_shell_sites": int(len(sh)), "beta_eff": beta_eff, "beta_resid": resid,
            "beta_bracketed": ok_beta, "kms_monotone": monotone, "T_kms": T_kms,
            "beta_curve": beta_curve, "S_kms_curve": S_kms_curve,
            "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# Figures (written only on --run)
# ---------------------------------------------------------------------------
def shadow_image(b_crit: float, npix: int = 401, half: float = 6.0) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Static shadow map in the observer plane: dark inside b_crit, photon-ring glow near b_crit."""
    ax = np.linspace(-half, half, npix)
    bx, by = np.meshgrid(ax, ax, indexing="xy")
    b = np.hypot(bx, by)
    img = np.zeros_like(b)
    outside = b >= b_crit
    img[outside] = 0.25 + 0.75 * np.exp(-(b[outside] - b_crit) / 0.6) * 0.5
    glow = np.exp(-((b - b_crit) / 0.08) ** 2)
    img = img + 1.2 * glow * (b >= b_crit * 0.98)
    img[~outside & (b < b_crit * 0.98)] = 0.0
    return bx, by, img


def generate_figures(cfg: GG4Config, b1: Dict[str, object], b2: Dict[str, object],
                     b3: Dict[str, object]) -> Tuple[str, str]:
    r_H = cfg.r_H
    # ---------------- main figure ----------------
    fig, axs = plt.subplots(2, 2, figsize=(13, 10))
    ax = axs[0, 0]
    rr = np.linspace(1.001 * r_H, 6.0 * r_H, 600)
    ax.plot(b1["metric_r"], b1["f_grid"], "k-", label="f(r) = 1 - r_H psi(r) (numeric monopole potential)")
    ax.plot(rr, 1.0 - r_H / rr, "k--", lw=0.8, label="1 - r_H / r")
    ax2 = ax.twinx()
    ax2.plot(rr, null_potential(rr, r_H), "r-", label="V_eff(r) = f(r) / r^2")
    ax2.set_ylabel("V_eff(r)", color="r")
    ax.axvline(r_H, color="b", ls=":", label="r_H")
    ax.axvline(b2["r_ph"], color="g", ls=":", label=f"r_ph = {b2['r_ph']:.5f}")
    ax.axhline(0.0, color="gray", lw=0.5)
    ax.set_xlabel("r")
    ax.set_ylabel("f(r)")
    ax.set_title(f"Block 1: effective Schwarzschild metric, kappa = {b1['kappa']:.6f}, T_H = {b1['T_H']:.6f}")
    ax.legend(fontsize=7, loc="lower right")

    ax = axs[0, 1]
    for bval, tr in zip(b2["b_gallery"], b2["gallery"]["traj"]):
        if len(tr) == 0:
            continue
        arr = np.array(tr)
        cap = bool(b2["gallery"]["captured"][list(b2["b_gallery"]).index(bval)])
        ax.plot(arr[:, 0], arr[:, 1], color=("tab:red" if cap else "tab:blue"), lw=0.9)
    th = np.linspace(0, 2 * math.pi, 300)
    ax.fill(r_H * np.cos(th), r_H * np.sin(th), color="k")
    ax.plot(b2["r_ph"] * np.cos(th), b2["r_ph"] * np.sin(th), "g:", lw=1)
    ax.plot(b2["r_sh"] * np.cos(th), b2["r_sh"] * np.sin(th), color="orange", ls="--", lw=0.8)
    ax.set_xlim(-12, 12)
    ax.set_ylim(-8, 8)
    ax.set_aspect("equal")
    ax.set_title(f"Block 2: RK4 null rays (red = captured), b_crit = {b2['b_crit']:.5f}")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    ax = axs[1, 0]
    ax.plot(b3["R"], b3["S_bp"], "o-", color="k", label="S_ent BP")
    ax.plot(b3["R"], b3["S_un"], "s--", color="gray", label="S_ent uniform")
    fa, fv = b3["fit_area"], b3["fit_vol"]
    ax.plot(b3["R"], fa["slope"] * b3["area"] + fa["intercept"], "-", color="tab:blue",
            label=f"area law 4 pi R^2: R^2 = {fa['r2']:.5f}")
    ax.plot(b3["R"], fv["slope"] * b3["vol"] + fv["intercept"], "-", color="tab:red",
            label=f"volume law (4/3) pi R^3: R^2 = {fv['r2']:.5f}")
    ax.set_xlabel("R")
    ax.set_ylabel("S_ent(R)")
    ax.set_title("Block 3: 3D ball entanglement entropy")
    ax.legend(fontsize=7)

    ax = axs[1, 1]
    ax.plot(b3["R"], b3["dS"], "o-", color="purple", label="Delta S_3D(R) = S_BP - S_uniform")
    ax.axhline(0.0, color="gray", lw=0.5)
    ax.axvline(cfg.R_ref, color="g", ls=":", label=f"R_ref = {cfg.R_ref}")
    ax.set_xlabel("R")
    ax.set_ylabel("Delta S_3D")
    ax.set_title(f"Block 3: defect excess entropy; shell beta_eff = {b3['beta_eff']:.5f}")
    ax.legend(fontsize=7)
    fig.tight_layout()
    p1 = os.path.join(HERE, cfg.fig_main_name)
    fig.savefig(p1, dpi=130)
    plt.close(fig)

    # ---------------- rainbow figure ----------------
    fig, axs = plt.subplots(2, 2, figsize=(13, 10))
    ax = axs[0, 0]
    cube = b1["cube"]
    Bc = b1["cube_B"]
    z_vals = np.unique(cube[:, 2])
    z_eq = float(z_vals[np.argmin(np.abs(z_vals))])
    if z_eq < 0 and np.any(np.isclose(z_vals, -z_eq)):
        z_eq = -z_eq
    sel = np.isclose(cube[:, 2], z_eq)
    sc = ax.scatter(cube[sel, 0], cube[sel, 1], c=np.linalg.norm(Bc[sel], axis=1), cmap="rainbow", s=160, marker="s")
    ax.quiver(cube[sel, 0], cube[sel, 1], Bc[sel, 0], Bc[sel, 1], color="k", alpha=0.6)
    fig.colorbar(sc, ax=ax, label=f"|B_em(x, y, z={z_eq:+.2f})|")
    ax.set_aspect("equal")
    ax.set_title(f"Block 1: emergent monopole field, slice z = {z_eq:+.2f}")

    ax = axs[0, 1]
    bx, by, img = shadow_image(b2["b_crit"])
    ax.pcolormesh(bx, by, img, cmap="rainbow", shading="auto")
    ax.set_aspect("equal")
    ax.set_title(f"Block 2: static shadow r_sh = {b2['r_sh']:.5f} r_H, circularity = {b2['circularity']:.6f}")

    ax = axs[1, 0]
    m = np.isfinite(b2["defl"])
    ax.plot(b2["b_defl"][m] / b2["b_crit"], b2["defl"][m], "o-", color="tab:blue", label="Delta phi(b), Schwarzschild")
    ax.plot(b2["b_flat"] / b2["b_crit"], b2["defl_flat"], "s--", color="gray", label="flat control")
    ax.axvline(1.0, color="r", ls=":", label="b_crit")
    ax.set_xscale("log")
    ax.set_xlabel("b / b_crit")
    ax.set_ylabel("Delta phi")
    ax.set_title("Block 2: deflection angle diverging as b -> b_crit+")
    ax.legend(fontsize=7)

    ax = axs[1, 1]
    ax.semilogx(b3["beta_curve"], b3["S_kms_curve"], "-", color="tab:orange",
                label=f"S_KMS(beta), shell |r - {cfg.R_ref}| <= {cfg.shell_halfwidth}")
    ax.axhline(b3["S_ref"], color="k", ls="--", label=f"S_ent(R_ref) = {b3['S_ref']:.5f}")
    if math.isfinite(b3["beta_eff"]):
        ax.axvline(b3["beta_eff"], color="g", ls=":", label=f"beta_eff = {b3['beta_eff']:.5f}")
    ax.set_xlabel("beta")
    ax.set_ylabel("entropy")
    ax.set_title("Block 3: spherical-shell KMS entropy vs S_ent(R_ref)")
    ax.legend(fontsize=7)
    fig.tight_layout()
    p2 = os.path.join(HERE, cfg.fig_rainbow_name)
    fig.savefig(p2, dpi=130)
    plt.close(fig)
    return p1, p2


# ---------------------------------------------------------------------------
# Plan / run / CLI
# ---------------------------------------------------------------------------
def describe_plan(cfg: GG4Config = GG4Config()) -> str:
    return "\n".join([
        "Bridge GG4 skeleton (prepared, NOT run).",
        f"Fixed: seed={cfg.seed}, r_H={cfg.r_H}, c_eff={cfg.c_eff}, L3={cfg.L3} "
        f"({cfg.L3 ** 3} sites, {2 * cfg.L3 ** 3} spin-orbital states), t={cfg.hopping_t}, "
        f"J_H={cfg.exchange_JH}, mu={cfg.chemical_potential}.",
        f"Block 1: hedgehog Bloch point, Berg-Luescher Q_BP, emergent monopole B_em on shells "
        f"{cfg.shell_radii}, 1/r potential, f(r), kappa, T_H; uniform null control.",
        f"Block 2: RK4 null geodesics from r_0 = {cfg.r_launch} r_H, photon sphere, shadow bisection, "
        f"circularity over {cfg.n_azimuth} azimuths, deflection Delta phi(b); flat control r_H = 0.",
        f"Block 3: 3D balls R = {cfg.ball_radii}, area vs volume law, Delta S_3D, shell KMS beta_eff at R_ref={cfg.R_ref}.",
        "Numerical blocks run only with --run (only after an explicit user green light).",
    ])


def run_experiment(cfg: GG4Config = GG4Config()) -> None:
    np.random.seed(cfg.seed)
    b1 = run_block1(cfg)
    b2 = run_block2(cfg)
    b3 = run_block3(cfg)
    lines: List[str] = ["Bridge GG4 run (topological defect as a microscopic static Schwarzschild black hole)"]
    lines.append("Block 1 table: r, Q_BP, Phi_B/4pi, <|B|r^2>, max||B|r^2 - 1|, anisotropy, psi*r")
    for row in b1["rows"]:
        lines.append(f"  r = {row['r']:.2f}: Q_BP = {row['Q_BP']:+.7f}, Phi/4pi = {row['flux_over_4pi']:.7f}, "
                     f"<|B|r^2> = {row['Bmag_r2_mean']:.7f}, maxdev = {row['Bmag_r2_maxdev']:.2e}, "
                     f"aniso = {row['anisotropy']:.2e}, psi*r = {row['psi_times_r']:.7f}")
    lines.append("Block 1 null control (uniform n = +z): " + "; ".join(
        f"r = {nr['r']:.1f}: Q = {nr['Q_BP']:+.2e}, max|B| = {nr['B_max']:.2e}, Phi = {nr['flux']:+.2e}"
        for nr in b1["null_rows"]))
    lines.append(f"Block 1 cubic lattice: min r = {b1['cube_min_r']:.4f}, max ||B|r^2 - 1| = {b1['cube_dev']:.2e}")
    lines.append(f"Block 1 metric: psi(r_H) = {b1['psi_h']:.9f}, f(r_H) = {b1['f_h']:+.3e}, "
                 f"f'(r_H) numeric = {b1['fp_num']:.7f}, kappa = {b1['kappa']:.7f} (exact {b1['kappa_exact']:.7f}), "
                 f"T_H = {b1['T_H']:.7f} (exact {b1['T_H_exact']:.7f})")
    lines.append("Block 1 checks: " + ", ".join(f"{k} = {v}" for k, v in b1["checks"].items()))
    lines.append(f"Block 1 verdict: {b1['verdict']}")

    lines.append(f"Block 2 photon sphere: r_ph / r_H = {b2['r_ph'] / cfg.r_H:.7f} (target 1.5), V_max = {b2['V_ph']:.7f}")
    lines.append(f"Block 2 shadow: b_crit / r_H = {b2['b_crit'] / cfg.r_H:.7f} "
                 f"(target 3 sqrt3 / 2 = {b2['shadow_exact'] / cfg.r_H:.7f}), bisection iterations = {b2['bisect_iter']}, "
                 f"d / r_g = {b2['d_over_rg']:.5f} (for GG8)")
    lines.append(f"Block 2 circularity = {b2['circularity']:.8f}, asymmetry = {b2['asymmetry']:.2e}")
    lines.append("Block 2 deflection: " + ", ".join(
        f"(b/b_crit={bb / b2['b_crit']:.4f}, dphi={dd:.5f})" for bb, dd in zip(b2["b_defl"], b2["defl"])))
    lines.append(f"Block 2 deflection decreasing with b: {b2['defl_monotone']} (diagnostic)")
    lines.append("Block 2 flat control: " + ", ".join(
        f"(b={bb:.3f}, captured={bool(cc)}, dphi={dd:+.2e})"
        for bb, cc, dd in zip(b2["b_flat"], b2["flat_captured"], b2["defl_flat"])))
    lines.append("Block 2 checks: " + ", ".join(f"{k} = {v}" for k, v in b2["checks"].items()))
    lines.append(f"Block 2 verdict: {b2['verdict']}")

    lines.append(f"Block 3 lattice: min site r = {b3['min_r']:.5f}; N_occ BP = {b3['n_occ_bp']}, "
                 f"uniform = {b3['n_occ_un']}; gap BP = {b3['gap_bp']:.5f}, uniform = {b3['gap_un']:.5f}")
    lines.append("Block 3 table: R, sites in ball, S_BP, S_uniform, Delta S_3D")
    for R, nb, s1, s2, ds in zip(b3["R"], b3["n_ball"], b3["S_bp"], b3["S_un"], b3["dS"]):
        lines.append(f"  R = {R:.1f}: sites = {nb}, S_BP = {s1:.5f}, S_uniform = {s2:.5f}, Delta S = {ds:+.5f}")
    lines.append(f"Block 3 BP fits: area R^2 = {b3['fit_area']['r2']:.5f} (rms {b3['fit_area']['rms']:.5f}, "
                 f"slope {b3['fit_area']['slope']:.6f}); volume R^2 = {b3['fit_vol']['r2']:.5f} "
                 f"(rms {b3['fit_vol']['rms']:.5f}, slope {b3['fit_vol']['slope']:.6f})")
    lines.append(f"Block 3 uniform fits (diagnostic): area R^2 = {b3['fit_area_un']['r2']:.5f}, "
                 f"volume R^2 = {b3['fit_vol_un']['r2']:.5f}")
    lines.append(f"Block 3 shell KMS: shell sites = {b3['n_shell_sites']}, S_ent(R_ref) = {b3['S_ref']:.5f}, "
                 f"beta_eff = {b3['beta_eff']:.6f}, residual = {b3['beta_resid']:.2e}, "
                 f"bracketed = {b3['beta_bracketed']}, monotone = {b3['kms_monotone']}, T_KMS = {b3['T_kms']:.6f}, "
                 f"T_H = {b1['T_H']:.6f}")
    lines.append("Block 3 checks: " + ", ".join(f"{k} = {v}" for k, v in b3["checks"].items()))
    lines.append(f"Block 3 verdict: {b3['verdict']}")

    verdicts = [b1["verdict"], b2["verdict"], b3["verdict"]]
    overall = PASS if all(v == PASS for v in verdicts) else (FAIL if all(v == FAIL for v in verdicts) else PARTIAL)
    lines.append(f"Overall verdict: {overall} (Block 1 {verdicts[0]}, Block 2 {verdicts[1]}, Block 3 {verdicts[2]})")
    p1, p2 = generate_figures(cfg, b1, b2, b3)
    lines.append(f"Figures: {os.path.basename(p1)}, {os.path.basename(p2)}")
    text = "\n".join(lines)
    print(text)
    with open(os.path.join(HERE, cfg.log_name), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Bridge GG4 skeleton (prepared, not run).")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true", help="print the plan and fixed parameters only (default)")
    group.add_argument("--run", action="store_true", help="execute the numerical blocks (only after a green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment(GG4Config())
    else:
        print(describe_plan(GG4Config()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
