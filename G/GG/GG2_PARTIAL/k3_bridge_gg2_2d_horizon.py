#!/usr/bin/env python3
"""Bridge GG2 — topological defect as a 2D horizon and holographic entropy.

Hypothesis (prepared, NOT run): the Bloch point of the verified GG1 3D chiral
bobber is the tip of a 2D horizon — the surface n_z = 0 in the bulk. On every
horizontal slice z < z_BP this surface cuts the slice in a ring n_z(x, y; z) = 0
with radius R_H(z). A 2D-material slice (square tight-binding lattice with
exchange coupling to n and Rashba spin-orbit coupling) coupled to this texture
should carry a defect excess entanglement entropy localised at that ring, and
the reduced state of a disk bounded by the ring should be a modular KMS state
whose entanglement spectrum matches the 1D horizon-ring spectrum (holographic
boundary / area law, no fitted parameters).

Autonomous: imports only the standard library, numpy, scipy, matplotlib.
Nothing is imported from GG1 or any parent folder; the GG1 bobber
parametrization is reproduced here verbatim.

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
class GG2Config:
    """Fixed dimensionless canonical choices for Bridge GG2."""

    seed: int = 20261224
    # 2D-material slice: L x L square lattice, lattice spacing a = 1.
    L: int = 20
    # 3D grid for the bobber: same (x, y) as the slice, z in lattice units.
    n_z: int = 33
    z_min: float = -8.0
    z_max: float = 8.0
    z_bp: float = 0.0
    bobber_radius: float = 6.0          # GG1 radius, rescaled to lattice units
    bobber_chirality: int = +1          # as in GG1
    # 2D-material tight-binding parameters (dimensionless, t = 1 units).
    hopping_t: float = 1.0
    exchange_JH: float = 2.0
    rashba_SO: float = 0.5
    chemical_potential: float = 0.0     # half filling
    # Representative slices of the four regimes (z in lattice units).
    z_skyrmion: float = -6.0
    z_bloch: float = 0.0
    z_trivial: float = 6.0
    # Disk radii for the entanglement profile (centred on the defect core).
    radii: Tuple[float, ...] = (1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5,
                                6.0, 6.5, 7.0, 7.5, 8.0)
    fit_r_min: float = 2.0
    fit_r_max: float = 7.0
    # Inverse temperatures of the KMS diagnostic (fixed geometric grid).
    beta_grid: Tuple[float, ...] = (0.25, 0.5, 1.0, 2.0, 4.0)
    modular_beta: float = 1.0           # rho_A = exp(-H_mod) / Z is KMS at beta = 1
    ring_band: float = 1.0              # ring sites: |r - R_H| <= ring_band + a/2
    ldos_window: float = 0.5            # mid-gap window |E - mu| <= ldos_window
    # Tolerances / decision thresholds (fixed before any run).
    tol_charge: float = 0.05
    area_law_margin: float = 0.02       # R2_area >= R2_volume - margin
    excess_significance: float = 3.0    # |dS| must exceed 3x control drift
    spectrum_corr_pass: float = 0.9
    log_name: str = "bridge_gg2_run.txt"
    fig_main_name: str = "bridge_gg2_horizon_2d.png"
    fig_rainbow_name: str = "bridge_gg2_rainbow.png"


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
    """Clean control: uniform ferromagnet n = (0, 0, +1), no defect."""
    p = np.asarray(positions, dtype=float)
    out = np.zeros((len(p), 3))
    out[:, 2] = 1.0
    return out


def _solid_angle(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    """Signed solid angle of the spherical triangle (a, b, c)."""
    num = float(np.dot(a, np.cross(b, c)))
    den = 1.0 + float(np.dot(a, b)) + float(np.dot(b, c)) + float(np.dot(c, a))
    return 2.0 * math.atan2(num, den)


def _berg_luscher(n: np.ndarray) -> float:
    """Charge of a rectangular grid of unit vectors n[nx, ny, 3] / 4 pi."""
    nx, ny, _ = n.shape
    total = 0.0
    for i in range(nx - 1):
        for j in range(ny - 1):
            a, b, c, d = n[i, j], n[i + 1, j], n[i + 1, j + 1], n[i, j + 1]
            total += _solid_angle(a, b, c) + _solid_angle(a, c, d)
    return total / (4.0 * math.pi)


def bloch_point_charge(cfg: GG2Config, sphere_radius: float = 0.75,
                       n_theta: int = 24, n_phi: int = 48) -> float:
    """Berg-Luscher Q_BP on a small sphere around the Bloch point."""
    th = (np.arange(n_theta) + 0.5) * np.pi / n_theta
    ph = np.arange(n_phi) * 2.0 * np.pi / n_phi
    pts = [[math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t)]
           for t in th for f in ph]
    grid = np.vstack([np.array([[0.0, 0.0, 1.0]]), np.array(pts), np.array([[0.0, 0.0, -1.0]])])
    n = chiral_bobber_vectors(np.array([0.0, 0.0, cfg.z_bp])[None, :] + sphere_radius * grid,
                              cfg.z_bp, cfg.bobber_radius, cfg.bobber_chirality)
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


# ---------------------------------------------------------------------------
# Lattice geometry of the 2D-material slice
# ---------------------------------------------------------------------------
def slice_coords(cfg: GG2Config) -> Tuple[np.ndarray, np.ndarray]:
    """Site coordinates (x_i, y_i), centred so that the defect core is at 0."""
    ax = np.arange(cfg.L) - (cfg.L - 1) / 2.0
    gx, gy = np.meshgrid(ax, ax, indexing="ij")
    return gx.ravel(), gy.ravel()


def slice_texture(cfg: GG2Config, z: Optional[float], uniform: bool = False) -> np.ndarray:
    x, y = slice_coords(cfg)
    pts = np.stack([x, y, np.full_like(x, 0.0 if z is None else z)], axis=1)
    if uniform:
        return uniform_vectors(pts)
    return chiral_bobber_vectors(pts, cfg.z_bp, cfg.bobber_radius, cfg.bobber_chirality)


def z_grid(cfg: GG2Config) -> np.ndarray:
    return np.linspace(cfg.z_min, cfg.z_max, cfg.n_z)


# ---------------------------------------------------------------------------
# Block 1 — 3D chiral bobber and 2D horizon slicing
# ---------------------------------------------------------------------------
def horizon_radius(cfg: GG2Config, z: float) -> float:
    """Effective horizon radius R_H(z): radial zero of n_z on the slice.

    n_z = cos(pi exp(-(rho/scale)^2)) = 0  <=>  rho = scale * sqrt(ln 2),
    scale = radius * clip((z_bp - z)/radius, 0, 1) for z < z_bp, else 0.
    Measured independently from the discrete slice by linear interpolation of
    the angularly averaged radial profile (see horizon_radius_measured).
    """
    if z >= cfg.z_bp:
        return 0.0
    depth = min(max((cfg.z_bp - z) / cfg.bobber_radius, 0.0), 1.0)
    return cfg.bobber_radius * depth * math.sqrt(math.log(2.0))


def horizon_radius_measured(cfg: GG2Config, z: float, n_rho: int = 400) -> float:
    """Zero crossing of n_z(rho) along +x on the discrete slice (interpolation)."""
    rho = np.linspace(0.0, (cfg.L - 1) / 2.0, n_rho)
    pts = np.stack([rho, np.zeros_like(rho), np.full_like(rho, z)], axis=1)
    nz = chiral_bobber_vectors(pts, cfg.z_bp, cfg.bobber_radius, cfg.bobber_chirality)[:, 2]
    sign = np.where(np.diff(np.sign(nz)) != 0)[0]
    if len(sign) == 0:
        return 0.0
    k = sign[0]
    f = nz[k] / (nz[k] - nz[k + 1])
    return float(rho[k] + f * (rho[k + 1] - rho[k]))


def horizon_contour(cfg: GG2Config, z: float, n_ang: int = 360) -> np.ndarray:
    """Points of the 2D horizon contour n_z(x, y; z) = 0 (circle for the bobber)."""
    r = horizon_radius_measured(cfg, z)
    ang = np.arange(n_ang) * 2.0 * np.pi / n_ang
    return np.stack([r * np.cos(ang), r * np.sin(ang)], axis=1)


def contour_perimeter(contour: np.ndarray) -> float:
    if len(contour) == 0:
        return 0.0
    closed = np.vstack([contour, contour[:1]])
    return float(np.sum(np.linalg.norm(np.diff(closed, axis=0), axis=1)))


def horizon_surface_area(zs: np.ndarray, rs: np.ndarray) -> float:
    """Area of the 3D surface of revolution n_z = 0 around the Bloch point.

    A_H = integral 2 pi R_H(z) sqrt(1 + (dR_H/dz)^2) dz over z < z_BP.
    """
    area = 0.0
    for k in range(len(zs) - 1):
        dz = zs[k + 1] - zs[k]
        dr = rs[k + 1] - rs[k]
        area += 2.0 * math.pi * 0.5 * (rs[k] + rs[k + 1]) * math.hypot(dz, dr)
    return float(area)


def skyrmion_number_slice(cfg: GG2Config, z: float, n_grid: int = 161) -> float:
    half = (cfg.L - 1) / 2.0 + 1.0
    xs = np.linspace(-half, half, n_grid)
    gx, gy = np.meshgrid(xs, xs, indexing="ij")
    pts = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, z)], axis=1)
    n = chiral_bobber_vectors(pts, cfg.z_bp, cfg.bobber_radius, cfg.bobber_chirality)
    return _berg_luscher(n.reshape(n_grid, n_grid, 3))


def charge_density_slice(cfg: GG2Config, z: float) -> np.ndarray:
    """Topological charge density q(x, y) per plaquette on a slice (lattice sites)."""
    x, y = slice_coords(cfg)
    pts = np.stack([x, y, np.full_like(x, z)], axis=1)
    n = chiral_bobber_vectors(pts, cfg.z_bp, cfg.bobber_radius, cfg.bobber_chirality)
    n = n.reshape(cfg.L, cfg.L, 3)
    q = np.zeros((cfg.L - 1, cfg.L - 1))
    for i in range(cfg.L - 1):
        for j in range(cfg.L - 1):
            a, b, c, d = n[i, j], n[i + 1, j], n[i + 1, j + 1], n[i, j + 1]
            q[i, j] = (_solid_angle(a, b, c) + _solid_angle(a, c, d)) / (4.0 * math.pi)
    return q


def run_block1(cfg: GG2Config) -> Dict[str, object]:
    zs = z_grid(cfg)
    q_bp = bloch_point_charge(cfg)
    qsk = np.array([skyrmion_number_slice(cfg, float(z)) for z in zs])
    rh_analytic = np.array([horizon_radius(cfg, float(z)) for z in zs])
    rh_meas = np.array([horizon_radius_measured(cfg, float(z)) for z in zs])
    perim = np.array([contour_perimeter(horizon_contour(cfg, float(z))) for z in zs])
    below = zs < cfg.z_bp
    area = horizon_surface_area(zs[below], rh_meas[below])

    below_far = zs <= cfg.z_bp - 1.0
    above = zs > cfg.z_bp
    ok_bp = abs(q_bp + 1.0) < cfg.tol_charge
    ok_sk_below = bool(np.all(np.abs(qsk[below_far] + 1.0) < cfg.tol_charge))
    ok_sk_above = bool(np.all(np.abs(qsk[above]) < cfg.tol_charge))
    ok_ring = bool(np.all(rh_meas[below_far] > 0.0)) and bool(np.all(rh_meas[above] == 0.0))
    mono = bool(np.all(np.diff(rh_meas[below]) >= -1e-9))
    verdict = PASS if (ok_bp and ok_sk_below and ok_sk_above and ok_ring and mono) else (
        PARTIAL if (ok_bp and ok_sk_below and ok_sk_above) else FAIL)
    return {
        "zs": zs, "q_bp": q_bp, "qsk": qsk, "rh_analytic": rh_analytic,
        "rh_measured": rh_meas, "perimeter": perim, "area_H": area,
        "checks": {"Q_BP_is_-1": ok_bp, "Q_sk_below_-1": ok_sk_below,
                   "Q_sk_above_0": ok_sk_above, "ring_below_only": ok_ring,
                   "R_H_shrinks_to_BP": mono},
        "verdict": verdict,
    }


# ---------------------------------------------------------------------------
# Block 2 — 2D-material tight binding and entanglement entropy
# ---------------------------------------------------------------------------
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


def build_hamiltonian_2d(cfg: GG2Config, texture: np.ndarray) -> np.ndarray:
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


def ground_state_correlation(H: np.ndarray, mu: float) -> Tuple[np.ndarray, float, int]:
    """C = U_occ U_occ^dag for states with E < mu; returns C, gap at mu, N_occ."""
    E, U = np.linalg.eigh(H)
    occ = E < mu
    n_occ = int(np.sum(occ))
    gap = float(E[n_occ] - E[n_occ - 1]) if 0 < n_occ < len(E) else 0.0
    C = U[:, occ] @ U[:, occ].conj().T
    return C, gap, n_occ


def binary_entropy(nu: np.ndarray) -> float:
    nu = np.clip(np.real(nu), 0.0, 1.0)
    s = 0.0
    for v in nu:
        if 0.0 < v < 1.0:
            s += -(v * math.log(v) + (1.0 - v) * math.log(1.0 - v))
    return float(s)


def disk_indices(cfg: GG2Config, R: float) -> np.ndarray:
    x, y = slice_coords(cfg)
    sites = np.where(np.hypot(x, y) <= R + 1e-12)[0]
    return np.sort(np.concatenate([2 * sites, 2 * sites + 1]))


def reduced_spectrum(C: np.ndarray, idx: np.ndarray) -> np.ndarray:
    if len(idx) == 0:
        return np.zeros(0)
    return np.clip(np.real(np.linalg.eigvalsh(C[np.ix_(idx, idx)])), 0.0, 1.0)


def entanglement_profile(cfg: GG2Config, C: np.ndarray) -> np.ndarray:
    return np.array([binary_entropy(reduced_spectrum(C, disk_indices(cfg, R))) for R in cfg.radii])


def linear_fit(x: np.ndarray, y: np.ndarray) -> Dict[str, float]:
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    pred = A @ coef
    ss_res = float(np.sum((y - pred) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    return {"slope": float(coef[0]), "intercept": float(coef[1]), "r2": r2,
            "rms_residual": math.sqrt(ss_res / max(len(y), 1))}


def scaling_test(cfg: GG2Config, S: np.ndarray) -> Dict[str, Dict[str, float]]:
    R = np.array(cfg.radii)
    m = (R >= cfg.fit_r_min) & (R <= cfg.fit_r_max)
    area = linear_fit(2.0 * math.pi * R[m], S[m])
    volume = linear_fit(math.pi * R[m] ** 2, S[m])
    return {"area_law": area, "volume_law": volume}


def regimes(cfg: GG2Config) -> List[Tuple[str, Optional[float], bool]]:
    return [
        ("uniform_control", None, True),
        ("skyrmion_slice", cfg.z_skyrmion, False),
        ("bloch_point_slice", cfg.z_bloch, False),
        ("trivial_slice", cfg.z_trivial, False),
    ]


def run_block2(cfg: GG2Config) -> Dict[str, object]:
    data: Dict[str, Dict[str, object]] = {}
    for name, z, uni in regimes(cfg):
        tex = slice_texture(cfg, z, uniform=uni)
        H = build_hamiltonian_2d(cfg, tex)
        C, gap, n_occ = ground_state_correlation(H, cfg.chemical_potential)
        S = entanglement_profile(cfg, C)
        data[name] = {"z": z, "H": H, "C": C, "gap": gap, "n_occ": n_occ, "S": S,
                      "scaling": scaling_test(cfg, S), "R_H": 0.0 if uni or z is None
                      else horizon_radius_measured(cfg, z)}
    S0 = np.asarray(data["uniform_control"]["S"])
    for name in data:
        data[name]["dS"] = np.asarray(data[name]["S"]) - S0

    # z-profile of the excess entropy at R = R_H of the deep skyrmion slice
    # and at each slice's own horizon radius.
    zs = z_grid(cfg)
    dS_z_fixed, dS_z_local, rh_z = [], [], []
    R_ref = float(data["skyrmion_slice"]["R_H"])
    for z in zs:
        tex = slice_texture(cfg, float(z))
        H = build_hamiltonian_2d(cfg, tex)
        C, _, _ = ground_state_correlation(H, cfg.chemical_potential)
        r_loc = horizon_radius_measured(cfg, float(z))
        s_fix = binary_entropy(reduced_spectrum(C, disk_indices(cfg, R_ref)))
        s_loc = binary_entropy(reduced_spectrum(C, disk_indices(cfg, r_loc if r_loc > 0 else R_ref)))
        dS_z_fixed.append(s_fix)
        dS_z_local.append(s_loc)
        rh_z.append(r_loc)
    C0 = data["uniform_control"]["C"]
    s0_fix = binary_entropy(reduced_spectrum(C0, disk_indices(cfg, R_ref)))
    dS_z_fixed = np.array(dS_z_fixed) - s0_fix
    dS_loc_arr = []
    for k, z in enumerate(zs):
        r_loc = rh_z[k] if rh_z[k] > 0 else R_ref
        dS_loc_arr.append(dS_z_local[k] - binary_entropy(reduced_spectrum(C0, disk_indices(cfg, r_loc))))
    dS_z_local = np.array(dS_loc_arr)

    R = np.array(cfg.radii)
    sky = data["skyrmion_slice"]
    triv = data["trivial_slice"]
    sc = sky["scaling"]
    area_pref = sc["area_law"]["r2"] >= sc["volume_law"]["r2"] - cfg.area_law_margin
    # control drift: |dS| of the trivial slice (no defect, same background)
    drift = float(np.max(np.abs(np.asarray(triv["dS"]))))
    excess = float(np.max(np.abs(np.asarray(sky["dS"]))))
    excess_ok = excess > cfg.excess_significance * max(drift, 1e-12)
    half_fill_ok = all(int(d["n_occ"]) == cfg.L * cfg.L for d in data.values())
    if area_pref and excess_ok and half_fill_ok:
        verdict = PASS
    elif (excess_ok or area_pref) and half_fill_ok:
        verdict = PARTIAL
    else:
        verdict = FAIL
    return {"data": data, "R": R, "zs": zs, "R_ref": R_ref, "rh_z": np.array(rh_z),
            "dS_z_fixed": dS_z_fixed, "dS_z_local": dS_z_local,
            "checks": {"area_law_preferred_skyrmion": bool(area_pref),
                       "excess_entropy_significant": bool(excess_ok),
                       "half_filling_all_regimes": bool(half_fill_ok),
                       "max_abs_dS_skyrmion": excess, "max_abs_dS_trivial": drift},
            "verdict": verdict}


# ---------------------------------------------------------------------------
# Block 3 — modular Hamiltonian and 1D horizon-ring KMS state
# ---------------------------------------------------------------------------
def modular_spectrum(nu: np.ndarray) -> np.ndarray:
    nu = np.clip(np.real(nu), 1e-15, 1.0 - 1e-15)
    return np.log((1.0 - nu) / nu)


def ring_sites(cfg: GG2Config, R_H: float) -> np.ndarray:
    x, y = slice_coords(cfg)
    return np.where(np.abs(np.hypot(x, y) - R_H) <= cfg.ring_band + 0.5)[0]


def ring_hamiltonian(cfg: GG2Config, H: np.ndarray, sites: np.ndarray) -> np.ndarray:
    idx = np.sort(np.concatenate([2 * sites, 2 * sites + 1]))
    return H[np.ix_(idx, idx)]


def kms_entropy_from_levels(levels: np.ndarray, beta: float) -> float:
    """Thermal entropy of free fermions with single-particle levels (per mode)."""
    x = np.clip(beta * np.asarray(levels, dtype=float), -500, 500)
    f = 1.0 / (1.0 + np.exp(x))
    s = 0.0
    for v in f:
        if 0.0 < v < 1.0:
            s += -(v * math.log(v) + (1.0 - v) * math.log(1.0 - v))
    return float(s)


def midgap_ldos(H: np.ndarray, mu: float, window: float) -> np.ndarray:
    E, U = np.linalg.eigh(H)
    sel = np.abs(E - mu) <= window
    dens = np.sum(np.abs(U[:, sel]) ** 2, axis=1)
    return dens[0::2] + dens[1::2]


def run_block3(cfg: GG2Config, b2: Dict[str, object]) -> Dict[str, object]:
    data = b2["data"]
    out: Dict[str, object] = {}
    for name in ("skyrmion_slice", "bloch_point_slice"):
        d = data[name]
        R_H = float(d["R_H"]) if float(d["R_H"]) > 0 else float(b2["R_ref"])
        idx = disk_indices(cfg, R_H)
        nu = reduced_spectrum(d["C"], idx)
        xi = np.sort(modular_spectrum(nu))
        S_ent = binary_entropy(nu)
        sites = ring_sites(cfg, R_H)
        Hr = ring_hamiltonian(cfg, d["H"], sites)
        eps = np.sort(np.linalg.eigvalsh(Hr).real)
        betas = np.array(cfg.beta_grid)
        S_kms = np.array([kms_entropy_from_levels(eps - cfg.chemical_potential, b) for b in betas])
        S_kms_mod = kms_entropy_from_levels(eps - cfg.chemical_potential, cfg.modular_beta)
        # Shape comparison at the natural scale: the |xi| of entanglement modes
        # inside the disk vs |eps| of ring modes, lowest min(N) levels, no rescaling.
        k = min(len(xi), len(eps))
        a = np.sort(np.abs(xi))[:k]
        b = np.sort(np.abs(eps - cfg.chemical_potential))[:k]
        corr = float(np.corrcoef(a, b)[0, 1]) if k > 2 and np.std(a) > 0 and np.std(b) > 0 else 0.0
        ldos = midgap_ldos(d["H"], cfg.chemical_potential, cfg.ldos_window)
        x, y = slice_coords(cfg)
        r = np.hypot(x, y)
        on_ring = np.abs(r - R_H) <= cfg.ring_band + 0.5
        ring_w = float(np.mean(ldos[on_ring])) if on_ring.any() else 0.0
        bulk_w = float(np.mean(ldos[~on_ring])) if (~on_ring).any() else 0.0
        ldos0 = midgap_ldos(data["uniform_control"]["H"], cfg.chemical_potential, cfg.ldos_window)
        out[name] = {"R_H": R_H, "nu": nu, "xi": xi, "S_ent_RH": S_ent, "ring_levels": eps,
                     "betas": betas, "S_kms": S_kms, "S_kms_mod": S_kms_mod,
                     "spectrum_corr": corr, "ldos": ldos, "ldos_uniform": ldos0,
                     "ring_ldos_mean": ring_w, "bulk_ldos_mean": bulk_w,
                     "n_ring_sites": int(len(sites))}
    sky = out["skyrmion_slice"]
    loc = sky["ring_ldos_mean"] > sky["bulk_ldos_mean"]
    spec = sky["spectrum_corr"] >= cfg.spectrum_corr_pass
    if loc and spec:
        verdict = PASS
    elif loc or spec:
        verdict = PARTIAL
    else:
        verdict = FAIL
    out["checks"] = {"midgap_ldos_on_ring": bool(loc), "modular_vs_ring_shape_corr": bool(spec)}
    out["verdict"] = verdict
    return out


# ---------------------------------------------------------------------------
# Figures (written only on --run)
# ---------------------------------------------------------------------------
def generate_figures(cfg: GG2Config, b1: Dict[str, object], b2: Dict[str, object],
                     b3: Dict[str, object]) -> Tuple[str, str]:
    data = b2["data"]
    R = b2["R"]
    ext = [-(cfg.L - 1) / 2.0 - 0.5, (cfg.L - 1) / 2.0 + 0.5] * 2

    fig, ax = plt.subplots(2, 2, figsize=(12, 10))
    tex = slice_texture(cfg, cfg.z_skyrmion).reshape(cfg.L, cfg.L, 3)
    im = ax[0, 0].imshow(tex[:, :, 2].T, origin="lower", extent=ext, cmap="RdBu_r", vmin=-1, vmax=1)
    ax[0, 0].contour(tex[:, :, 2].T, levels=[0.0], origin="lower", extent=ext, colors="k")
    fig.colorbar(im, ax=ax[0, 0])
    ax[0, 0].set_title(f"(1) Skyrmion slice z = {cfg.z_skyrmion}: n_z, horizon ring n_z = 0")
    for name, d in data.items():
        ax[0, 1].plot(2.0 * math.pi * R, d["S"], "o-", label=name)
    ax[0, 1].set_xlabel("perimeter 2 pi R")
    ax[0, 1].set_ylabel("S_ent(R)")
    ax[0, 1].legend(fontsize=8)
    ax[0, 1].set_title("(2) Entanglement entropy vs disk perimeter")
    for name, d in data.items():
        if name != "uniform_control":
            ax[1, 0].plot(R, d["dS"], "o-", label=name)
    ax[1, 0].axhline(0.0, color="k", lw=0.5)
    ax[1, 0].set_xlabel("R")
    ax[1, 0].set_ylabel("Delta S_H(R)")
    ax[1, 0].legend(fontsize=8)
    ax[1, 0].set_title("(3) Defect excess horizon entropy")
    sky = b3["skyrmion_slice"]
    ax[1, 1].plot(np.sort(np.abs(sky["xi"])), ".", label="|xi_k| modular (disk R_H)")
    ax[1, 1].plot(np.sort(np.abs(sky["ring_levels"])), ".", label="|eps_k| horizon ring")
    ax[1, 1].set_yscale("log")
    ax[1, 1].legend(fontsize=8)
    ax[1, 1].set_title("(4) Modular spectrum vs 1D horizon-ring spectrum")
    fig.tight_layout()
    p1 = os.path.join(HERE, cfg.fig_main_name)
    fig.savefig(p1, dpi=130)
    plt.close(fig)

    fig, ax = plt.subplots(2, 2, figsize=(12, 10))
    q = charge_density_slice(cfg, cfg.z_bp - 0.25)
    ax[0, 0].imshow(q.T, origin="lower", cmap="magma")
    ax[0, 0].set_title("(1) Charge density q(x, y) on slice just below z_BP")
    ld = sky["ldos"].reshape(cfg.L, cfg.L)
    ax[0, 1].imshow(ld.T, origin="lower", extent=ext, cmap="viridis")
    cont = horizon_contour(cfg, cfg.z_skyrmion)
    ax[0, 1].plot(cont[:, 0], cont[:, 1], "w--", lw=1)
    ax[0, 1].set_title("(2) Mid-gap LDOS, skyrmion slice (ring n_z = 0 dashed)")
    zs = b1["zs"]
    ax[1, 0].plot(zs, b1["qsk"], "o-", label="Q_sk(z)")
    ax[1, 0].plot(zs, b1["rh_measured"], "s-", label="R_H(z)")
    ax[1, 0].plot(b2["zs"], b2["dS_z_local"], "^-", label="Delta S_H(z) at R_H(z)")
    ax[1, 0].axvline(cfg.z_bp, color="k", lw=0.5)
    ax[1, 0].legend(fontsize=8)
    ax[1, 0].set_xlabel("z")
    ax[1, 0].set_title("(3) z-profile")
    ax[1, 1].plot(sky["betas"], sky["S_kms"], "o-", label="S_KMS(beta), horizon ring")
    ax[1, 1].axhline(sky["S_ent_RH"], color="r", ls="--", label="S_ent(R_H)")
    ax[1, 1].axvline(cfg.modular_beta, color="k", lw=0.5)
    ax[1, 1].set_xscale("log")
    ax[1, 1].set_xlabel("beta")
    ax[1, 1].legend(fontsize=8)
    ax[1, 1].set_title("(4) KMS entropy of horizon ring vs S_ent(R_H)")
    fig.tight_layout()
    p2 = os.path.join(HERE, cfg.fig_rainbow_name)
    fig.savefig(p2, dpi=130)
    plt.close(fig)
    return p1, p2


# ---------------------------------------------------------------------------
# Plan / run
# ---------------------------------------------------------------------------
def describe_plan(cfg: GG2Config = GG2Config()) -> str:
    return "\n".join([
        "Bridge GG2 skeleton (prepared, NOT run).",
        f"Fixed: seed={cfg.seed}, L={cfg.L}, t={cfg.hopping_t}, J_H={cfg.exchange_JH}, "
        f"lambda_SO={cfg.rashba_SO}, mu={cfg.chemical_potential}, bobber_radius={cfg.bobber_radius}, "
        f"z_BP={cfg.z_bp}, slices skyrmion/BP/trivial = {cfg.z_skyrmion}/{cfg.z_bloch}/{cfg.z_trivial}.",
        "Block 1: 3D chiral bobber, Q_BP, Q_sk(z), horizon ring n_z = 0, R_H(z), L_H(z), A_H.",
        "Block 2: 2D-material H_2D(z), Peschel S_ent(R) in 4 regimes, Delta S_H, area- vs volume-law fits.",
        "Block 3: modular spectrum xi_k at R_H, horizon-ring LDOS, ring KMS entropy S_KMS(beta).",
        "Numerical blocks run only with --run (only after an explicit user green light).",
    ])


def run_experiment(cfg: GG2Config = GG2Config()) -> None:
    np.random.seed(cfg.seed)
    lines: List[str] = ["Bridge GG2 run (2D horizon and holographic entropy)"]
    b1 = run_block1(cfg)
    lines.append(f"Block 1: Q_BP = {b1['q_bp']:.6f}; A_H = {b1['area_H']:.6f}")
    for z, q, ra, rm, p in zip(b1["zs"], b1["qsk"], b1["rh_analytic"], b1["rh_measured"], b1["perimeter"]):
        lines.append(f"  z = {z:+.3f}: Q_sk = {q:+.4f}, R_H(analytic) = {ra:.4f}, "
                     f"R_H(measured) = {rm:.4f}, L_H = {p:.4f}")
    lines.append("Block 1 checks: " + ", ".join(f"{k} = {v}" for k, v in b1["checks"].items()))
    lines.append(f"Block 1 verdict: {b1['verdict']}")

    b2 = run_block2(cfg)
    for name, d in b2["data"].items():
        sc = d["scaling"]
        lines.append(f"Block 2 [{name}]: z = {d['z']}, gap = {d['gap']:.6f}, N_occ = {d['n_occ']}, "
                     f"R_H = {float(d['R_H']):.4f}")
        lines.append("  S_ent(R): " + ", ".join(f"({r:.1f}, {s:.5f})" for r, s in zip(b2["R"], d["S"])))
        lines.append("  Delta S_H(R): " + ", ".join(f"({r:.1f}, {s:+.5f})" for r, s in zip(b2["R"], d["dS"])))
        lines.append(f"  area law: slope = {sc['area_law']['slope']:.5f}, R2 = {sc['area_law']['r2']:.5f}, "
                     f"rms = {sc['area_law']['rms_residual']:.5f}; volume law: slope = "
                     f"{sc['volume_law']['slope']:.5f}, R2 = {sc['volume_law']['r2']:.5f}, "
                     f"rms = {sc['volume_law']['rms_residual']:.5f}")
    lines.append("Block 2 z-profile: " + ", ".join(
        f"({z:+.2f}, R_H={r:.3f}, dS_loc={a:+.5f}, dS_ref={b:+.5f})"
        for z, r, a, b in zip(b2["zs"], b2["rh_z"], b2["dS_z_local"], b2["dS_z_fixed"])))
    lines.append("Block 2 checks: " + ", ".join(f"{k} = {v}" for k, v in b2["checks"].items()))
    lines.append(f"Block 2 verdict: {b2['verdict']}")

    b3 = run_block3(cfg, b2)
    for name in ("skyrmion_slice", "bloch_point_slice"):
        s = b3[name]
        lines.append(f"Block 3 [{name}]: R_H = {s['R_H']:.4f}, S_ent(R_H) = {s['S_ent_RH']:.6f}, "
                     f"S_KMS(beta=1) = {s['S_kms_mod']:.6f}, ring sites = {s['n_ring_sites']}, "
                     f"spectrum corr = {s['spectrum_corr']:.4f}, mid-gap LDOS ring/bulk = "
                     f"{s['ring_ldos_mean']:.5f}/{s['bulk_ldos_mean']:.5f}")
        lines.append("  S_KMS(beta): " + ", ".join(f"({b:.2f}, {v:.5f})" for b, v in zip(s["betas"], s["S_kms"])))
        lines.append("  lowest |xi_k|: " + ", ".join(f"{v:.4f}" for v in np.sort(np.abs(s["xi"]))[:10]))
        lines.append("  lowest |eps_k|: " + ", ".join(f"{v:.4f}" for v in np.sort(np.abs(s["ring_levels"]))[:10]))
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
    parser = argparse.ArgumentParser(description="Bridge GG2 skeleton (prepared, not run).")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true", help="print the plan and fixed parameters only (default)")
    group.add_argument("--run", action="store_true", help="execute the numerical blocks (only after a green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment(GG2Config())
    else:
        print(describe_plan(GG2Config()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
