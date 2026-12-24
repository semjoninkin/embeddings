#!/usr/bin/env python3
"""Bridge GG3 — effective metric, surface gravity, and Hawking / KMS temperature T_H.

Hypothesis (prepared, NOT run): the 2D horizon ring n_z = 0 (theta = pi/2) of
radius R_H(z) verified in Bridge GG2 on the skyrmion slices z < z_BP of the GG1
3D chiral bobber is the causal horizon f = 0 of a Painleve-Gullstrand effective
(acoustic) metric whose radial flow velocity is set by the bobber polar angle,
v_r(r; z) = c_eff * theta(r; z) / (pi/2), with the fixed effective speed
c_eff = 2 t = 2.0 (lattice group-velocity scale of the 2D tight-binding band).
The surface gravity kappa(z) = c_eff |d theta / dr| at R_H gives the geometric
Hawking temperature T_H_geom(z) = kappa(z) / (2 pi). Bridge GG2 found that the
horizon entanglement entropy S_ent(R_H) equals the thermal KMS entropy of the
1D horizon ring at a non-trivial beta_eff in (2, 4), not at beta = 1. Bridge GG3
extracts that beta_eff(z) on every skyrmion slice by bisection and compares
T_KMS(z) = 1 / beta_eff(z) with T_H_geom(z), then tests the first law of horizon
thermodynamics dE = T_H dS_H and the thermal Fermi-Dirac / KMS occupation of the
horizon-ring eigenmodes.

Autonomous: imports only the standard library, numpy and matplotlib. Nothing is
imported from GG1 or GG2; the GG1 bobber parametrization and the GG2
2D-material Hamiltonian are reproduced here verbatim.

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
class GG3Config:
    """Fixed dimensionless canonical choices for Bridge GG3 (same as GG2)."""

    seed: int = 20261224
    # 2D-material slice: L x L square lattice, lattice spacing a = 1.
    L: int = 20
    z_bp: float = 0.0
    bobber_radius: float = 6.0          # GG1 radius, rescaled to lattice units
    bobber_chirality: int = +1          # as in GG1
    # 2D-material tight-binding parameters (dimensionless, t = 1 units).
    hopping_t: float = 1.0
    exchange_JH: float = 2.0
    rashba_SO: float = 0.5
    chemical_potential: float = 0.0     # half filling
    # Fixed effective (acoustic) speed: lattice group-velocity scale 2 t.
    c_eff: float = 2.0                  # = 2 * hopping_t
    # Slices for Block 1 (metric / surface gravity) and null controls.
    z_block1: Tuple[float, ...] = (-7.0, -6.0, -5.0, -4.0, -3.0, -2.0, -1.0, 0.0, 6.0)
    z_shrink: Tuple[float, ...] = (-5.0, -4.0, -3.0, -2.0, -1.0)   # R_H shrinks toward z_BP
    # Slices for Block 2 (KMS inverse temperature) and null control.
    z_block2: Tuple[float, ...] = (-7.0, -6.0, -5.0, -4.0, -3.0, -2.0)
    z_null: float = 6.0
    z_main: float = -6.0                # main skyrmion slice (GG2 reference)
    ring_band: float = 1.0              # ring sites: |r - R_H| <= ring_band + a/2 (as GG2)
    # Bisection bracket for beta_eff (S_KMS decreases monotonically with beta).
    beta_lo: float = 1e-3
    beta_hi: float = 1e3
    beta_tol: float = 1e-10
    # Diagnostic-only Fermi-Dirac fit bracket (Block 3).
    beta_fd_lo: float = 1e-3
    beta_fd_hi: float = 1e3
    # Decision thresholds (fixed before any run).
    tol_horizon: float = 1e-6           # |f(R_H)| < tol
    tol_null_kappa: float = 1e-12       # kappa = 0 on null controls
    tol_beta_residual: float = 1e-8     # |S_KMS(beta_eff) - S_ent| < tol
    kappa_inv_rh_corr_pass: float = 0.95
    t_track_corr_pass: float = 0.70
    ratio_lo: float = 0.1
    ratio_hi: float = 10.0
    first_law_r2_pass: float = 0.8
    fd_rms_pass: float = 0.15
    log_name: str = "bridge_gg3_run.txt"
    fig_main_name: str = "bridge_gg3_hawking_metric.png"
    fig_rainbow_name: str = "bridge_gg3_rainbow.png"


# ---------------------------------------------------------------------------
# 3D chiral bobber (GG1 parametrization, reproduced verbatim)
# ---------------------------------------------------------------------------
def chiral_bobber_vectors(
    positions: np.ndarray,
    z_bp: float,
    radius: float,
    chirality: int = +1,
) -> np.ndarray:
    """GG1 chiral bobber: skyrmion slices below z_bp shrinking to a Bloch point.

    Below z_bp: theta = pi * exp(-(rho / scale)^2) with
    scale = radius * clip((z_bp - z) / radius, 0, 1); n_z = cos(theta) (-1 in
    the core, +1 far away); azimuth phi + chirality * pi / 2 (Bloch type).
    At and above z_bp: uniform n = +z.
    """
    p = np.asarray(positions, dtype=float)
    rho = np.hypot(p[:, 0], p[:, 1])
    phi = np.arctan2(p[:, 1], p[:, 0])
    below = p[:, 2] < z_bp
    depth = np.clip((z_bp - p[:, 2]) / radius, 0.0, 1.0)
    scale = np.where(below, radius * np.maximum(depth, 1e-6), radius)
    theta = np.pi * np.exp(-((rho / scale) ** 2))
    nz = np.where(below, np.cos(theta), 1.0)
    nperp = np.where(below, np.sin(theta), 0.0)
    az = phi + chirality * np.pi / 2.0
    vec = np.stack([nperp * np.cos(az), nperp * np.sin(az), nz], axis=1)
    return vec / np.linalg.norm(vec, axis=1, keepdims=True)


def uniform_vectors(positions: np.ndarray) -> np.ndarray:
    p = np.asarray(positions, dtype=float)
    out = np.zeros((len(p), 3))
    out[:, 2] = 1.0
    return out


def slice_coords(cfg: GG3Config) -> Tuple[np.ndarray, np.ndarray]:
    ax = np.arange(cfg.L) - (cfg.L - 1) / 2.0
    gx, gy = np.meshgrid(ax, ax, indexing="ij")
    return gx.ravel(), gy.ravel()


def slice_texture(cfg: GG3Config, z: Optional[float], uniform: bool = False) -> np.ndarray:
    x, y = slice_coords(cfg)
    pts = np.stack([x, y, np.full_like(x, 0.0 if z is None else z)], axis=1)
    if uniform:
        return uniform_vectors(pts)
    return chiral_bobber_vectors(pts, cfg.z_bp, cfg.bobber_radius, cfg.bobber_chirality)


# ---------------------------------------------------------------------------
# Block 1 — effective metric and surface gravity
# ---------------------------------------------------------------------------
def bobber_scale(cfg: GG3Config, z: float) -> float:
    """s(z) = R_b * clip((z_bp - z) / R_b, 0, 1) for z < z_bp, else 0 (uniform)."""
    if z >= cfg.z_bp:
        return 0.0
    return cfg.bobber_radius * min(max((cfg.z_bp - z) / cfg.bobber_radius, 0.0), 1.0)


def theta_profile(cfg: GG3Config, r: np.ndarray, z: float) -> np.ndarray:
    """Polar angle theta(r; z): pi exp(-(r/s)^2) below z_bp, 0 at/above z_bp."""
    s = bobber_scale(cfg, z)
    r = np.asarray(r, dtype=float)
    if s <= 0.0:
        return np.zeros_like(r)
    return np.pi * np.exp(-((r / s) ** 2))


def theta_radial_derivative(cfg: GG3Config, r: float, z: float) -> float:
    """Analytic d theta / dr = -(2 r / s^2) theta."""
    s = bobber_scale(cfg, z)
    if s <= 0.0:
        return 0.0
    th = float(theta_profile(cfg, np.array([r]), z)[0])
    return -(2.0 * r / s ** 2) * th


def horizon_radius(cfg: GG3Config, z: float) -> float:
    """R_H(z) = s(z) sqrt(ln 2): radial zero of n_z (theta = pi/2)."""
    return bobber_scale(cfg, z) * math.sqrt(math.log(2.0))


def flow_velocity(cfg: GG3Config, r: np.ndarray, z: float) -> np.ndarray:
    """v_r(r; z) = c_eff * theta(r; z) / (pi/2)."""
    return cfg.c_eff * theta_profile(cfg, r, z) / (math.pi / 2.0)


def redshift(cfg: GG3Config, r: np.ndarray, z: float) -> np.ndarray:
    """f(r; z) = 1 - (v_r / c_eff)^2 = 1 - (theta / (pi/2))^2."""
    return 1.0 - (theta_profile(cfg, r, z) / (math.pi / 2.0)) ** 2


def surface_gravity_analytic(cfg: GG3Config, z: float) -> float:
    """kappa = 1/2 c_eff |d f / dr|_{R_H} = c_eff |d theta / dr|_{R_H} / (pi/2)
    = 2 c_eff ln 2 / R_H (Schwarzschild-like kappa ~ 1 / R_H)."""
    R = horizon_radius(cfg, z)
    if R <= 0.0:
        return 0.0
    return cfg.c_eff * abs(theta_radial_derivative(cfg, R, z)) / (math.pi / 2.0)


def surface_gravity_numeric(cfg: GG3Config, z: float, n_rho: int = 20001) -> float:
    """Finite-difference kappa from f(r) sampled on a dense radial grid."""
    R = horizon_radius(cfg, z)
    if R <= 0.0:
        return 0.0
    rho = np.linspace(0.0, (cfg.L - 1) / 2.0, n_rho)
    f = redshift(cfg, rho, z)
    dfdr = np.gradient(f, rho)
    return 0.5 * cfg.c_eff * abs(float(np.interp(R, rho, dfdr)))


def pearson(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    if len(a) < 3 or np.std(a) == 0.0 or np.std(b) == 0.0:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])


def run_block1(cfg: GG3Config) -> Dict[str, object]:
    rows: List[Dict[str, float]] = []
    for z in cfg.z_block1:
        R = horizon_radius(cfg, z)
        f_at_h = float(redshift(cfg, np.array([R]), z)[0]) if R > 0.0 else float("nan")
        k_an = surface_gravity_analytic(cfg, z)
        k_num = surface_gravity_numeric(cfg, z)
        t_geom = k_an / (2.0 * math.pi)
        beta_geom = (2.0 * math.pi / k_an) if k_an > 0.0 else float("inf")
        rows.append({"z": z, "R_H": R, "f_at_RH": f_at_h, "kappa_an": k_an,
                     "kappa_num": k_num, "T_H_geom": t_geom, "beta_H_geom": beta_geom})
    by_z = {row["z"]: row for row in rows}
    sky = [row for row in rows if row["z"] < cfg.z_bp and row["R_H"] > 0.0]
    null = [row for row in rows if row["z"] >= cfg.z_bp]

    # (a) horizon f(R_H) = 0 coincides with n_z = 0 ring on all skyrmion slices
    ok_horizon = all(abs(row["f_at_RH"]) < cfg.tol_horizon for row in sky)
    # (b) null controls z >= z_bp: kappa = 0 and T_H_geom = 0
    ok_null = all(row["kappa_an"] <= cfg.tol_null_kappa and row["kappa_num"] <= cfg.tol_null_kappa
                  and row["T_H_geom"] <= cfg.tol_null_kappa for row in null)
    # (c) as R_H shrinks (z = -5 -> -1) kappa must INCREASE: diff(kappa) > 0
    kappa_shrink = np.array([by_z[z]["kappa_an"] for z in cfg.z_shrink])
    rh_shrink = np.array([by_z[z]["R_H"] for z in cfg.z_shrink])
    rh_is_shrinking = bool(np.all(np.diff(rh_shrink) < 0.0))
    ok_mono = rh_is_shrinking and bool(np.all(np.diff(kappa_shrink) > 0.0))
    # (d) positive correlation of kappa with 1 / R_H
    k_sky = np.array([row["kappa_an"] for row in sky])
    inv_sky = np.array([1.0 / row["R_H"] for row in sky])
    corr_k = pearson(k_sky, inv_sky)
    ok_corr = corr_k > cfg.kappa_inv_rh_corr_pass
    # consistency of analytic and finite-difference kappa
    ok_num = all(abs(row["kappa_num"] - row["kappa_an"]) <= 1e-3 * max(row["kappa_an"], 1e-12)
                 for row in sky)

    checks = {"horizon_matches_nz0": bool(ok_horizon), "null_control_zero_kappa": bool(ok_null),
              "kappa_increases_as_RH_shrinks": bool(ok_mono),
              "kappa_scales_with_inv_RH": bool(ok_corr),
              "analytic_numeric_kappa_agree": bool(ok_num)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    return {"rows": rows, "corr_kappa_inv_RH": corr_k, "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# 2D-material tight-binding slice (GG2 Hamiltonian, reproduced verbatim)
# ---------------------------------------------------------------------------
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


def build_hamiltonian_2d(cfg: GG3Config, texture: np.ndarray) -> np.ndarray:
    """H_2D = -t sum_<ij> c_i^dag c_j + J_H sum_i c_i^dag (sigma . n_i) c_i
    + lambda_SO sum_<ij> c_i^dag (i sigma . (d_ij x z)) c_j  (ordered NN pairs)."""
    L = cfg.L
    n_sites = L * L
    H = np.zeros((2 * n_sites, 2 * n_sites), dtype=complex)
    for i in range(n_sites):
        n = texture[i]
        H[2 * i:2 * i + 2, 2 * i:2 * i + 2] += cfg.exchange_JH * (n[0] * SX + n[1] * SY + n[2] * SZ)

    def site(ix: int, iy: int) -> int:
        return ix * L + iy

    bonds: List[Tuple[int, int, float, float]] = []
    for ix in range(L):
        for iy in range(L):
            if ix + 1 < L:
                bonds.append((site(ix, iy), site(ix + 1, iy), 1.0, 0.0))
            if iy + 1 < L:
                bonds.append((site(ix, iy), site(ix, iy + 1), 0.0, 1.0))
    for i, j, dx, dy in bonds:
        for (a, b, vx, vy) in ((i, j, dx, dy), (j, i, -dx, -dy)):
            block = -cfg.hopping_t * np.eye(2)
            # d x z = (dy, -dx, 0)
            so = vy * SX - vx * SY
            block = block + cfg.rashba_SO * 1j * so
            H[2 * a:2 * a + 2, 2 * b:2 * b + 2] += block
    return 0.5 * (H + H.conj().T)


def ground_state(H: np.ndarray, mu: float) -> Tuple[np.ndarray, np.ndarray, float, int]:
    """C = U_occ U_occ^dag for E < mu; returns C, levels, gap at mu, N_occ."""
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


def disk_indices(cfg: GG3Config, R: float) -> np.ndarray:
    x, y = slice_coords(cfg)
    sites = np.where(np.hypot(x, y) <= R + 1e-12)[0]
    return np.sort(np.concatenate([2 * sites, 2 * sites + 1]))


def reduced_spectrum(C: np.ndarray, idx: np.ndarray) -> np.ndarray:
    if len(idx) == 0:
        return np.zeros(0)
    return np.clip(np.real(np.linalg.eigvalsh(C[np.ix_(idx, idx)])), 0.0, 1.0)


def ring_sites(cfg: GG3Config, R_H: float) -> np.ndarray:
    x, y = slice_coords(cfg)
    return np.where(np.abs(np.hypot(x, y) - R_H) <= cfg.ring_band + 0.5)[0]


def ring_indices(sites: np.ndarray) -> np.ndarray:
    return np.sort(np.concatenate([2 * sites, 2 * sites + 1]))


def fermi_dirac(E: np.ndarray, beta: float, mu: float = 0.0) -> np.ndarray:
    x = np.clip(beta * (np.asarray(E, dtype=float) - mu), -500, 500)
    return 1.0 / (1.0 + np.exp(x))


def kms_entropy_from_levels(levels: np.ndarray, beta: float) -> float:
    return binary_entropy(fermi_dirac(levels, beta))


def solve_beta_eff(levels: np.ndarray, target: float, cfg: GG3Config) -> Tuple[float, float, bool]:
    """Bisection for beta with S_KMS(beta) = target (S_KMS strictly decreasing)."""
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


def slice_solution(cfg: GG3Config, z: Optional[float], uniform: bool = False) -> Dict[str, object]:
    tex = slice_texture(cfg, z, uniform=uniform)
    H = build_hamiltonian_2d(cfg, tex)
    C, E, gap, n_occ = ground_state(H, cfg.chemical_potential)
    E0 = float(np.sum(E[E < cfg.chemical_potential]))
    return {"H": H, "C": C, "levels_2d": E, "gap": gap, "n_occ": n_occ, "E0": E0, "texture": tex}


# ---------------------------------------------------------------------------
# Block 2 — exact KMS inverse temperature beta_eff(z)
# ---------------------------------------------------------------------------
def run_block2(cfg: GG3Config, b1: Dict[str, object], slices: Dict[float, Dict[str, object]]
               ) -> Dict[str, object]:
    rows: List[Dict[str, float]] = []
    curves: Dict[float, Tuple[np.ndarray, np.ndarray]] = {}
    beta_curve = np.geomspace(0.2, 20.0, 60)
    zs = list(cfg.z_block2) + [cfg.z_null]
    for z in zs:
        d = slices[z]
        R = horizon_radius(cfg, z)
        kappa = surface_gravity_analytic(cfg, z)
        t_geom = kappa / (2.0 * math.pi)
        beta_geom = (2.0 * math.pi / kappa) if kappa > 0.0 else float("inf")
        if R > 0.0:
            S_ent = binary_entropy(reduced_spectrum(d["C"], disk_indices(cfg, R)))
            sites = ring_sites(cfg, R)
            idx = ring_indices(sites)
            eps = np.linalg.eigvalsh(d["H"][np.ix_(idx, idx)]).real - cfg.chemical_potential
            beta_eff, resid, ok = solve_beta_eff(eps, S_ent, cfg)
            curves[z] = (beta_curve, np.array([kms_entropy_from_levels(eps, b) for b in beta_curve]))
        else:
            S_ent, beta_eff, resid, ok = float("nan"), float("nan"), float("nan"), False
            sites = np.zeros(0)
        t_kms = 1.0 / beta_eff if (ok and beta_eff > 0.0) else float("nan")
        ratio = t_kms / t_geom if (t_geom > 0.0 and not math.isnan(t_kms)) else float("nan")
        rows.append({"z": z, "R_H": R, "kappa": kappa, "T_H_geom": t_geom, "beta_H_geom": beta_geom,
                     "S_ent_RH": S_ent, "beta_eff": beta_eff, "beta_residual": resid,
                     "beta_bracketed": ok, "T_KMS": t_kms, "ratio": ratio,
                     "n_ring_sites": int(len(sites))})
    sky = [r for r in rows if r["z"] < cfg.z_bp]
    ok_beta = all(r["beta_bracketed"] and r["beta_eff"] > 0.0
                  and r["beta_residual"] < cfg.tol_beta_residual for r in sky)
    t_kms_arr = np.array([r["T_KMS"] for r in sky])
    t_geom_arr = np.array([r["T_H_geom"] for r in sky])
    finite = np.isfinite(t_kms_arr)
    corr_t = pearson(t_kms_arr[finite], t_geom_arr[finite]) if finite.sum() >= 3 else 0.0
    ok_track = bool(finite.all()) and corr_t > cfg.t_track_corr_pass
    ratios = np.array([r["ratio"] for r in sky])
    med = float(np.median(ratios[np.isfinite(ratios)])) if np.isfinite(ratios).any() else float("nan")
    ok_ratio = (not math.isnan(med)) and cfg.ratio_lo <= med <= cfg.ratio_hi
    null = [r for r in rows if r["z"] >= cfg.z_bp]
    ok_null = all(r["R_H"] == 0.0 and r["kappa"] == 0.0 for r in null)
    checks = {"beta_eff_unique_positive": bool(ok_beta), "T_KMS_tracks_T_H": bool(ok_track),
              "ratio_order_unity": bool(ok_ratio), "null_control_no_horizon": bool(ok_null)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    return {"rows": rows, "curves": curves, "corr_T_KMS_T_H": corr_t, "median_ratio": med,
            "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# Block 3 — first law and horizon-ring occupation spectrum
# ---------------------------------------------------------------------------
def linear_fit(x: np.ndarray, y: np.ndarray) -> Dict[str, float]:
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    pred = A @ coef
    ss_res = float(np.sum((y - pred) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    return {"slope": float(coef[0]), "intercept": float(coef[1]), "r2": r2}


def fit_beta_fd(E: np.ndarray, n: np.ndarray, cfg: GG3Config) -> Tuple[float, float]:
    """Diagnostic-only single-parameter fit of n_k to f_FD(E_k; beta) (golden section in ln beta)."""
    def cost(lb: float) -> float:
        return float(np.mean((n - fermi_dirac(E, math.exp(lb), cfg.chemical_potential)) ** 2))

    a, b = math.log(cfg.beta_fd_lo), math.log(cfg.beta_fd_hi)
    g = (math.sqrt(5.0) - 1.0) / 2.0
    c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(200):
        if cost(c) < cost(d):
            b, d = d, c
            c = b - g * (b - a)
        else:
            a, c = c, d
            d = a + g * (b - a)
    lb = 0.5 * (a + b)
    return math.exp(lb), math.sqrt(cost(lb))


def run_block3(cfg: GG3Config, b2: Dict[str, object], slices: Dict[float, Dict[str, object]],
               uniform: Dict[str, object]) -> Dict[str, object]:
    sky = [r for r in b2["rows"] if r["z"] < cfg.z_bp]
    zs = np.array([r["z"] for r in sky])
    dE = np.array([float(slices[r["z"]]["E0"]) - float(uniform["E0"]) for r in sky])
    S = np.array([r["S_ent_RH"] for r in sky])
    fit = linear_fit(S, dE) if np.all(np.isfinite(S)) else {"slope": float("nan"), "intercept": float("nan"), "r2": 0.0}
    t_1st = fit["slope"]
    t_kms_med = float(np.median([r["T_KMS"] for r in sky if np.isfinite(r["T_KMS"])])) \
        if any(np.isfinite(r["T_KMS"]) for r in sky) else float("nan")
    t_geom_med = float(np.median([r["T_H_geom"] for r in sky]))

    # Horizon-ring occupation on the main skyrmion slice
    z = cfg.z_main
    d = slices[z]
    R = horizon_radius(cfg, z)
    idx = ring_indices(ring_sites(cfg, R))
    Hr = d["H"][np.ix_(idx, idx)]
    Ek, phi = np.linalg.eigh(Hr)
    C_ring = d["C"][np.ix_(idx, idx)]
    n_k = np.real(np.einsum("ik,ij,jk->k", phi.conj(), C_ring, phi))
    Ek_rel = Ek.real - cfg.chemical_potential
    beta_fd, rms_fd = fit_beta_fd(Ek_rel, n_k, cfg)
    row_main = [r for r in b2["rows"] if r["z"] == z][0]

    ok_lin = fit["r2"] >= cfg.first_law_r2_pass
    ok_pos = (not math.isnan(t_1st)) and t_1st > 0.0
    ok_fd = rms_fd <= cfg.fd_rms_pass
    checks = {"first_law_linear": bool(ok_lin), "first_law_slope_positive": bool(ok_pos),
              "ring_occupation_thermal_like": bool(ok_fd)}
    n_ok = sum(bool(v) for v in checks.values())
    verdict = PASS if n_ok == len(checks) else (FAIL if n_ok == 0 else PARTIAL)
    return {"zs": zs, "dE": dE, "S_ent": S, "fit": fit, "T_1st": t_1st,
            "T_KMS_median": t_kms_med, "T_H_geom_median": t_geom_med,
            "E_ring": Ek_rel, "n_ring": n_k, "beta_FD": beta_fd, "rms_FD": rms_fd,
            "beta_eff_main": row_main["beta_eff"], "beta_H_geom_main": row_main["beta_H_geom"],
            "checks": checks, "verdict": verdict}


# ---------------------------------------------------------------------------
# Figures (written only on --run)
# ---------------------------------------------------------------------------
def gradient_energy_density(cfg: GG3Config, z: float) -> np.ndarray:
    tex = slice_texture(cfg, z).reshape(cfg.L, cfg.L, 3)
    dens = np.zeros((cfg.L, cfg.L))
    for c in range(3):
        gx, gy = np.gradient(tex[:, :, c])
        dens += gx ** 2 + gy ** 2
    return 0.5 * dens


def generate_figures(cfg: GG3Config, b1: Dict[str, object], b2: Dict[str, object],
                     b3: Dict[str, object]) -> Tuple[str, str]:
    ext = [-(cfg.L - 1) / 2.0 - 0.5, (cfg.L - 1) / 2.0 + 0.5] * 2
    r1 = [row for row in b1["rows"] if row["R_H"] > 0.0]
    r2 = [row for row in b2["rows"] if row["z"] < cfg.z_bp]

    fig, ax = plt.subplots(2, 2, figsize=(12, 10))
    rr = np.linspace(0.0, (cfg.L - 1) / 2.0, 400)
    for row in r1:
        ax[0, 0].plot(rr, redshift(cfg, rr, row["z"]), label=f"z = {row['z']:+.0f}")
        ax[0, 0].plot([row["R_H"]], [0.0], "ko", ms=4)
    ax[0, 0].axhline(0.0, color="k", lw=0.5)
    ax[0, 0].set_xlabel("r")
    ax[0, 0].set_ylabel("f(r; z)")
    ax[0, 0].legend(fontsize=7)
    ax[0, 0].set_title("(1) Effective-metric redshift f(r); dots: f(R_H) = 0")
    inv = [1.0 / row["R_H"] for row in r1]
    ax[0, 1].plot(inv, [row["kappa_an"] for row in r1], "o-", label="kappa analytic")
    ax[0, 1].plot(inv, [row["kappa_num"] for row in r1], "x", label="kappa finite diff.")
    for row, iv in zip(r1, inv):
        ax[0, 1].annotate(f"{row['z']:+.0f}", (iv, row["kappa_an"]), fontsize=7)
    ax[0, 1].set_xlabel("1 / R_H(z)")
    ax[0, 1].set_ylabel("kappa(z)")
    ax[0, 1].legend(fontsize=8)
    ax[0, 1].set_title(f"(2) Surface gravity vs 1/R_H (corr = {b1['corr_kappa_inv_RH']:.4f})")
    ax[1, 0].plot([row["T_H_geom"] for row in r2], [row["T_KMS"] for row in r2], "o")
    for row in r2:
        ax[1, 0].annotate(f"{row['z']:+.0f}", (row["T_H_geom"], row["T_KMS"]), fontsize=7)
    ax[1, 0].set_xlabel("T_H_geom = kappa / (2 pi)")
    ax[1, 0].set_ylabel("T_KMS = 1 / beta_eff")
    ax[1, 0].set_title(f"(3) T_KMS vs T_H_geom (corr = {b2['corr_T_KMS_T_H']:.4f})")
    ax[1, 1].plot(b3["E_ring"], b3["n_ring"], ".", label="n_k ring modes")
    ee = np.linspace(float(np.min(b3["E_ring"])), float(np.max(b3["E_ring"])), 300)
    ax[1, 1].plot(ee, fermi_dirac(ee, b3["beta_FD"]), "-", label=f"FD fit beta_FD = {b3['beta_FD']:.3f}")
    if np.isfinite(b3["beta_eff_main"]):
        ax[1, 1].plot(ee, fermi_dirac(ee, b3["beta_eff_main"]), "--",
                      label=f"beta_eff = {b3['beta_eff_main']:.3f}")
    ax[1, 1].plot(ee, fermi_dirac(ee, b3["beta_H_geom_main"]), ":",
                  label=f"beta_H_geom = {b3['beta_H_geom_main']:.3f}")
    ax[1, 1].set_xlabel("E_k - mu")
    ax[1, 1].set_ylabel("n_k")
    ax[1, 1].legend(fontsize=8)
    ax[1, 1].set_title(f"(4) Horizon-ring occupation, z = {cfg.z_main}")
    fig.tight_layout()
    p1 = os.path.join(HERE, cfg.fig_main_name)
    fig.savefig(p1, dpi=130)
    plt.close(fig)

    fig, ax = plt.subplots(2, 2, figsize=(12, 10))
    x, y = slice_coords(cfg)
    gx = x.reshape(cfg.L, cfg.L)
    gy = y.reshape(cfg.L, cfg.L)
    f_map = redshift(cfg, np.hypot(gx, gy), cfg.z_main)
    im = ax[0, 0].imshow(f_map.T, origin="lower", extent=ext, cmap="RdBu_r", vmin=-3, vmax=1)
    ax[0, 0].contour(gx.T, gy.T, f_map.T, levels=[0.0], colors="k")
    fig.colorbar(im, ax=ax[0, 0])
    ax[0, 0].set_title(f"(1) Redshift map f(x, y), z = {cfg.z_main}; f = 0 horizon ring")
    gd = gradient_energy_density(cfg, cfg.z_main)
    im = ax[0, 1].imshow(gd.T, origin="lower", extent=ext, cmap="magma")
    ax[0, 1].contour(gx.T, gy.T, f_map.T, levels=[0.0], colors="w", linestyles="--")
    fig.colorbar(im, ax=ax[0, 1])
    ax[0, 1].set_title(f"(2) Gradient energy density 1/2 |grad n|^2, z = {cfg.z_main}")
    for row in r2:
        if row["z"] in b2["curves"]:
            bb, ss = b2["curves"][row["z"]]
            line, = ax[1, 0].plot(bb, ss, label=f"z = {row['z']:+.0f}")
            ax[1, 0].axhline(row["S_ent_RH"], color=line.get_color(), ls="--", lw=0.7)
            if np.isfinite(row["beta_eff"]):
                ax[1, 0].plot([row["beta_eff"]], [row["S_ent_RH"]], "o", color=line.get_color())
    ax[1, 0].set_xscale("log")
    ax[1, 0].set_xlabel("beta")
    ax[1, 0].set_ylabel("S_KMS(beta; z)")
    ax[1, 0].legend(fontsize=7)
    ax[1, 0].set_title("(3) Ring KMS entropy vs S_ent(R_H): intersections beta_eff(z)")
    ax[1, 1].plot(b3["S_ent"], b3["dE"], "o")
    for zz, s, e in zip(b3["zs"], b3["S_ent"], b3["dE"]):
        ax[1, 1].annotate(f"{zz:+.0f}", (s, e), fontsize=7)
    if np.isfinite(b3["T_1st"]):
        ss = np.linspace(float(np.min(b3["S_ent"])), float(np.max(b3["S_ent"])), 10)
        ax[1, 1].plot(ss, b3["fit"]["slope"] * ss + b3["fit"]["intercept"], "-",
                      label=f"T_1st = {b3['T_1st']:.4f}, R2 = {b3['fit']['r2']:.4f}")
        ax[1, 1].legend(fontsize=8)
    ax[1, 1].set_xlabel("S_ent(R_H(z))")
    ax[1, 1].set_ylabel("Delta E(z)")
    ax[1, 1].set_title("(4) First law: Delta E vs S_ent(R_H)")
    fig.tight_layout()
    p2 = os.path.join(HERE, cfg.fig_rainbow_name)
    fig.savefig(p2, dpi=130)
    plt.close(fig)
    return p1, p2


# ---------------------------------------------------------------------------
# Plan / run
# ---------------------------------------------------------------------------
def describe_plan(cfg: GG3Config = GG3Config()) -> str:
    return "\n".join([
        "Bridge GG3 skeleton (prepared, NOT run).",
        f"Fixed: seed={cfg.seed}, L={cfg.L}, t={cfg.hopping_t}, J_H={cfg.exchange_JH}, "
        f"lambda_SO={cfg.rashba_SO}, mu={cfg.chemical_potential}, c_eff={cfg.c_eff}, "
        f"bobber_radius={cfg.bobber_radius}, z_BP={cfg.z_bp}.",
        f"Block 1: effective PG metric, f(r; z), kappa(z) analytic/numeric, T_H_geom(z); slices {cfg.z_block1}.",
        f"Block 2: S_ent(R_H(z)), ring S_KMS(beta; z), bisection beta_eff(z), T_KMS vs T_H_geom; "
        f"slices {cfg.z_block2} + null {cfg.z_null}.",
        "Block 3: first law Delta E(z) vs S_ent(R_H(z)); ring occupation n_k vs FD/KMS (diagnostic beta_FD).",
        "Numerical blocks run only with --run (only after an explicit user green light).",
    ])


def run_experiment(cfg: GG3Config = GG3Config()) -> None:
    np.random.seed(cfg.seed)
    lines: List[str] = ["Bridge GG3 run (effective metric, surface gravity, Hawking / KMS temperature)"]
    b1 = run_block1(cfg)
    lines.append("Block 1 table: z, R_H, f(R_H), kappa_analytic, kappa_numeric, T_H_geom, beta_H_geom")
    for row in b1["rows"]:
        lines.append(f"  z = {row['z']:+.2f}: R_H = {row['R_H']:.4f}, f(R_H) = {row['f_at_RH']:.3e}, "
                     f"kappa_an = {row['kappa_an']:.6f}, kappa_num = {row['kappa_num']:.6f}, "
                     f"T_H_geom = {row['T_H_geom']:.6f}, beta_H_geom = {row['beta_H_geom']:.4f}")
    lines.append(f"Block 1 corr(kappa, 1/R_H) = {b1['corr_kappa_inv_RH']:.4f}")
    lines.append("Block 1 checks: " + ", ".join(f"{k} = {v}" for k, v in b1["checks"].items()))
    lines.append(f"Block 1 verdict: {b1['verdict']}")

    zs_needed = sorted(set(cfg.z_block2) | {cfg.z_null, cfg.z_main})
    slices = {z: slice_solution(cfg, z) for z in zs_needed}
    uniform = slice_solution(cfg, None, uniform=True)
    lines.append(f"Uniform control: E0 = {uniform['E0']:.6f}, N_occ = {uniform['n_occ']}")

    b2 = run_block2(cfg, b1, slices)
    lines.append("Block 2 table: z, R_H, kappa, T_H_geom, S_ent(R_H), beta_eff, T_KMS, T_KMS/T_H_geom, beta_H_geom")
    for row in b2["rows"]:
        lines.append(f"  z = {row['z']:+.2f}: R_H = {row['R_H']:.4f}, kappa = {row['kappa']:.6f}, "
                     f"T_H_geom = {row['T_H_geom']:.6f}, S_ent(R_H) = {row['S_ent_RH']:.6f}, "
                     f"beta_eff = {row['beta_eff']:.6f} (resid {row['beta_residual']:.2e}), "
                     f"T_KMS = {row['T_KMS']:.6f}, ratio = {row['ratio']:.4f}, "
                     f"beta_H_geom = {row['beta_H_geom']:.4f}, ring sites = {row['n_ring_sites']}")
    lines.append(f"Block 2 corr(T_KMS, T_H_geom) = {b2['corr_T_KMS_T_H']:.4f}, "
                 f"median ratio = {b2['median_ratio']:.4f}")
    lines.append("Block 2 checks: " + ", ".join(f"{k} = {v}" for k, v in b2["checks"].items()))
    lines.append(f"Block 2 verdict: {b2['verdict']}")

    b3 = run_block3(cfg, b2, slices, uniform)
    lines.append("Block 3 first law: " + ", ".join(
        f"(z={zz:+.0f}, S={s:.5f}, dE={e:+.5f})" for zz, s, e in zip(b3["zs"], b3["S_ent"], b3["dE"])))
    lines.append(f"Block 3 T_1st = {b3['T_1st']:.6f}, R2 = {b3['fit']['r2']:.5f}; "
                 f"median T_KMS = {b3['T_KMS_median']:.6f}, median T_H_geom = {b3['T_H_geom_median']:.6f}")
    lines.append(f"Block 3 ring occupation (z = {cfg.z_main}): beta_FD (diagnostic fit) = {b3['beta_FD']:.6f}, "
                 f"rms = {b3['rms_FD']:.5f}, beta_eff = {b3['beta_eff_main']:.6f}, "
                 f"beta_H_geom = {b3['beta_H_geom_main']:.6f}")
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
    parser = argparse.ArgumentParser(description="Bridge GG3 skeleton (prepared, not run).")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true", help="print the plan and fixed parameters only (default)")
    group.add_argument("--run", action="store_true", help="execute the numerical blocks (only after a green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment(GG3Config())
    else:
        print(describe_plan(GG3Config()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
