#!/usr/bin/env python3
"""Full Bridge JXP1 numerical run: pillowcase geometry, Berry curvature, parities, Arf.

Uses only permutation-with-phase C_2 / C_2T operators. No dense Kronecker SVD.
"""

import math
import os
import time
from multiprocessing import Pool

import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))

N_SHELL = 6
GRIDS = (24, 36)
DELTA_LIST = (0.0, 15.0)

# Declared before the run. Arf rule (Atiyah 1971 correspondence, fixed discrete form):
# encode xi = +1 as bit 0 and xi = -1 as bit 1 at the four TRIM points
# Gamma, M_1, M_2, M_3, written (b_Gamma, b_M1, b_M2, b_M3).
# The spin structure / theta characteristic is the pair
#   a = b_M1 + b_Gamma (mod 2),   b = b_M2 + b_Gamma (mod 2),
# and Arf(q) = a * b in {0, 1}.
# The rule is applied only when every xi_i is a well-defined eigenvalue +/-1
# and b_M3 = b_Gamma + b_M1 + b_M2 (mod 2); otherwise Arf is not assigned.
ARF_RULE = (
    "bits b_i = 0 if xi_i = +1 and 1 if xi_i = -1; "
    "a = b_M1 + b_Gamma mod 2, b = b_M2 + b_Gamma mod 2; "
    "Arf = a*b, only if b_M3 = b_Gamma + b_M1 + b_M2 mod 2 and every xi_i = +/-1"
)

EVEN_TOL = 1e-8
C3_TOL = 1e-6


def _cases():
    from k3_bridge_jx1_real_graphene import alpha_to_theta_deg
    alphas = (0.5856635584, 2.2211821738, 3.7514055591)
    out = []
    for i, a in enumerate(alphas, 1):
        out.append((f"chiral alpha_{i}", alpha_to_theta_deg(a), 0.0, a))
    out.append(("JX1 benchmark", 1.07647, 0.75, None))
    return out


def _k_of(s, t, gamma, B1, B2):
    return gamma + s * B1 + t * B2


def _worker(task):
    """Diagonalize one chunk of grid points. Returns energies and flat-band vectors."""
    label, theta, kappa, delta, n_grid, indices = task
    import sys
    sys.path.insert(0, HERE)
    from k3_bridge_i1_defect_configuration import B1, B2
    from k3_bridge_jx1_real_graphene import GAMMA_M
    from k3_bridge_jxy1_topological_insulator import build_sites_cache, build_tbg_hbn_hamiltonian

    cache = build_sites_cache(N_SHELL)
    N = len(cache[0])
    mid = 2 * N
    dim = 4 * N
    gamma = np.asarray(GAMMA_M, dtype=float)
    rows = []
    for i, j in indices:
        s = i / n_grid
        t = j / n_grid
        k = _k_of(s, t, gamma, B1, B2)
        H = build_tbg_hbn_hamiltonian(k, theta, kappa, delta, cache, mode="top")
        ev, evec = np.linalg.eigh(H)
        rows.append((
            i, j,
            float(ev[mid - 2]), float(ev[mid - 1]), float(ev[mid]), float(ev[mid + 1]),
            evec[:, mid - 1].copy(), evec[:, mid].copy(),
        ))
    return rows


def evaluate_grid(label, theta, kappa, delta, n_grid, pool):
    idx = [(i, j) for i in range(n_grid) for j in range(n_grid)]
    nproc = pool._processes
    chunks = [idx[p::nproc * 2] for p in range(nproc * 2)]
    tasks = [(label, theta, kappa, delta, n_grid, ch) for ch in chunks if ch]
    parts = pool.map(_worker, tasks)
    import sys
    sys.path.insert(0, HERE)
    from k3_bridge_jxy1_topological_insulator import build_sites_cache, build_reciprocal_shift_maps, compute_fhs_berry_and_chern
    cache = build_sites_cache(N_SHELL)
    N = len(cache[0])
    dim = 4 * N
    e_lo = np.zeros((n_grid, n_grid))
    e_m = np.zeros((n_grid, n_grid))
    e_p = np.zeros((n_grid, n_grid))
    e_hi = np.zeros((n_grid, n_grid))
    u_m = np.zeros((n_grid, n_grid, dim), dtype=np.complex128)
    u_p = np.zeros((n_grid, n_grid, dim), dtype=np.complex128)
    for part in parts:
        for i, j, elo, em, ep, ehi, vm, vp in part:
            e_lo[i, j] = elo
            e_m[i, j] = em
            e_p[i, j] = ep
            e_hi[i, j] = ehi
            u_m[i, j] = vm
            u_p[i, j] = vp
    shift_b1, shift_b2 = build_reciprocal_shift_maps(cache[0], cache[1])
    om_m, c_m = compute_fhs_berry_and_chern(u_m, shift_b1, shift_b2)
    om_p, c_p = compute_fhs_berry_and_chern(u_p, shift_b1, shift_b2)
    # Non-Abelian plaquette curvature of the two-flat-band subspace (trace).
    om_sub = _subspace_fhs(u_m, u_p, shift_b1, shift_b2)
    direct_flat = float(np.min(e_p - e_m))
    gap_below = float(np.min(e_m) - np.max(e_lo))
    gap_above = float(np.min(e_hi) - np.max(e_p))
    remote_gap = min(gap_below, gap_above)
    return dict(
        n_grid=n_grid, e_lo=e_lo, e_m=e_m, e_p=e_p, e_hi=e_hi,
        omega_minus=om_m, omega_plus=om_p, omega_sub=om_sub,
        C_minus=c_m, C_plus=c_p, C_sub=float(np.sum(om_sub) / (2.0 * math.pi)),
        direct_flat_gap=direct_flat, remote_gap=remote_gap,
        gap_below=gap_below, gap_above=gap_above,
    )


def _subspace_fhs(u_m, u_p, shift_b1, shift_b2):
    from k3_bridge_jxy1_topological_insulator import apply_shift
    n = u_m.shape[0]

    def frame(i, j):
        ii, jj = i % n, j % n
        a = u_m[ii, jj]
        b = u_p[ii, jj]
        if i >= n:
            a = apply_shift(a, shift_b1)
            b = apply_shift(b, shift_b1)
        if j >= n:
            a = apply_shift(a, shift_b2)
            b = apply_shift(b, shift_b2)
        return np.column_stack([a, b])

    def link(i1, j1, i2, j2):
        M = frame(i1, j1).conj().T @ frame(i2, j2)
        det = np.linalg.det(M)
        if abs(det) < 1e-14:
            return 1.0 + 0.0j
        return det / abs(det)

    om = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            z = link(i, j, i + 1, j) * link(i + 1, j, i + 1, j + 1) * link(i + 1, j + 1, i, j + 1) * link(i, j + 1, i, j)
            om[i, j] = float(np.angle(z))
    return om


def _invert_index(n):
    """Plaquette index of the inversion (s, t) -> (-s, -t) about Gamma_m.

    FHS curvature omega[i, j] belongs to the plaquette whose lower-left corner is (i, j).
    Inversion sends that plaquette to the plaquette whose lower-left corner is (-i-1, -j-1).
    """
    return [(-i - 1) % n for i in range(n)]


def evenness_residual(omega):
    n = omega.shape[0]
    inv = _invert_index(n)
    flipped = omega[np.ix_(inv, inv)]
    denom = max(float(np.max(np.abs(omega))), 1e-30)
    return float(np.max(np.abs(omega - flipped)) / denom), float(np.max(np.abs(omega - flipped)))


def trim_indices(n):
    # fractional (s, t) from Gamma_m
    def ij(s, t):
        return (int(round(s * n)) % n, int(round(t * n)) % n)
    return {
        "Gamma": ij(0.0, 0.0),
        "M_1": ij(0.5, 0.0),
        "M_2": ij(0.0, 0.5),
        "M_3": ij(0.5, 0.5),
    }


def c3_residual(omega):
    n = omega.shape[0]
    ids = trim_indices(n)
    vals = [float(omega[ids[name]]) for name in ("M_1", "M_2", "M_3")]
    return vals, float(max(vals) - min(vals))


def localization(omega):
    n = omega.shape[0]
    ids = trim_indices(n)
    abs_om = np.abs(omega)
    mx = float(np.max(abs_om))
    # all grid maxima within a small relative tolerance of the global max
    mask = abs_om >= mx * (1.0 - 1e-8) - 1e-15
    locs = list(zip(*np.where(mask)))
    trim_set = set(ids.values())
    at_trim = all((int(i), int(j)) in trim_set for i, j in locs)
    where = []
    inv_ids = {v: k for k, v in ids.items()}
    for i, j in locs:
        where.append(inv_ids.get((int(i), int(j)), f"({i},{j})"))
    # Voronoi fractions by nearest TRIM in fractional Euclidean metric on the torus, descriptive only
    fracs = {name: 0.0 for name in ids}
    total = float(np.sum(abs_om))
    trim_frac = [(0.0, 0.0, "Gamma"), (0.5, 0.0, "M_1"), (0.0, 0.5, "M_2"), (0.5, 0.5, "M_3")]
    for i in range(n):
        for j in range(n):
            s, t = i / n, j / n
            best = None
            bestd = 1e9
            for ts, tt, name in trim_frac:
                ds = abs(s - ts)
                dt = abs(t - tt)
                ds = min(ds, 1.0 - ds)
                dt = min(dt, 1.0 - dt)
                d = ds * ds + dt * dt
                if d < bestd - 1e-15:
                    bestd = d
                    best = name
            fracs[best] += abs_om[i, j]
    if total > 0:
        fracs = {k: v / total for k, v in fracs.items()}
    return dict(max_abs=mx, locations=where, at_trim=at_trim, fracs=fracs, n_max=len(locs))


def geometry_check():
    import sys
    sys.path.insert(0, HERE)
    from k3_bridge_i1_defect_configuration import B1, B2
    from k3_bridge_jx1_real_graphene import GAMMA_M
    gamma = np.asarray(GAMMA_M, float)
    B = np.vstack([B1, B2]).T
    Binv = np.linalg.inv(B)

    def frac_from_gamma(k):
        return Binv @ (np.asarray(k, float) - gamma)

    trims = {
        "Gamma": gamma,
        "M_1": gamma + 0.5 * B1,
        "M_2": gamma + 0.5 * B2,
        "M_3": gamma + 0.5 * (B1 + B2),
    }
    fixed = []
    for a in range(0, 2):
        for b in range(0, 2):
            fixed.append(gamma + 0.5 * (a * B1 + b * B2))
    def key(k):
        f = frac_from_gamma(k)
        f = f - np.floor(f + 1e-12)
        return (round(float(f[0]), 8), round(float(f[1]), 8))
    fixed_keys = sorted(key(k) for k in fixed)
    trim_keys = sorted(key(k) for k in trims.values())
    km = np.array([0.0, 0.0])
    kmp = (B1 + B2) / 3.0
    km_is_fixed = key(km) in set(fixed_keys)
    kmp_is_fixed = key(kmp) in set(fixed_keys)
    ok = (len(set(fixed_keys)) == 4 and fixed_keys == trim_keys and not km_is_fixed and not kmp_is_fixed)
    return dict(ok=ok, fixed=fixed_keys, trim=trim_keys, km=key(km), kmp=key(kmp),
                km_is_fixed=km_is_fixed, kmp_is_fixed=kmp_is_fixed)


def parity_analysis(theta, kappa, delta):
    """C_2 parities at the 4 pillowcase TRIM points, using permutation-with-phase operators only."""
    import sys
    sys.path.insert(0, HERE)
    from k3_bridge_i1_defect_configuration import B1, B2
    from k3_bridge_jx1_real_graphene import GAMMA_M
    from k3_bridge_jxy1_topological_insulator import build_sites_cache, build_tbg_hbn_hamiltonian
    from k3_bridge_jxp1_pillowcase import apply_c2_perm_phase, apply_c2t_perm_phase

    cache = build_sites_cache(N_SHELL)
    N = len(cache[0])
    mid = 2 * N
    gamma = np.asarray(GAMMA_M, float)
    points = {
        "Gamma": gamma,
        "M_1": gamma + 0.5 * B1,
        "M_2": gamma + 0.5 * B2,
        "M_3": gamma + 0.5 * (B1 + B2),
    }

    def hk(k):
        return build_tbg_hbn_hamiltonian(np.asarray(k, float), theta, kappa, delta, cache, mode="top")

    def hkp(k):
        return hk(-np.asarray(k, float)).conj()

    def h2(k):
        d = 4 * N
        out = np.zeros((2 * d, 2 * d), dtype=np.complex128)
        out[:d, :d] = hk(k)
        out[d:, d:] = hkp(k)
        return out

    rows = []
    for name, k in points.items():
        k = np.asarray(k, float)
        k_inv_gamma = 2.0 * gamma - k
        k_minus = -k
        H = hk(k)
        # Does inversion about Gamma_m return the same momentum modulo the reciprocal lattice,
        # and does the two-valley C_2 map k to itself?
        same_gamma = float(np.linalg.norm(k_inv_gamma - k))
        # distance of -k to k modulo reciprocal lattice
        B = np.vstack([B1, B2]).T
        def torus_dist(a, b):
            f = np.linalg.inv(B) @ (a - b)
            f = f - np.round(f)
            return float(np.linalg.norm(B @ f))
        dist_minus = torus_dist(k_minus, k)
        dist_gamma = torus_dist(k_inv_gamma, k)

        H2 = h2(k)
        # residual of two-valley C_2 as a symmetry at this momentum, for both momentum maps
        def residual(H_from, H_to):
            d2 = H_from.shape[0]
            cols = np.eye(d2, dtype=np.complex128)
            U = apply_c2_perm_phase(cols, N)
            UA = apply_c2_perm_phase(H_from, N)
            return float(np.linalg.norm(UA - H_to @ U) / max(np.linalg.norm(H_from), 1e-30))

        r_gamma = residual(H2, h2(k_inv_gamma))
        r_minus = residual(H2, h2(k_minus))

        # C_2T residual on single valley (k -> k)
        cols = np.eye(4 * N, dtype=np.complex128)
        U = apply_c2t_perm_phase(cols, N)
        UA = apply_c2t_perm_phase(H.conj(), N)
        r_c2t = float(np.linalg.norm(UA - H @ U) / max(np.linalg.norm(H), 1e-30))

        ev, evec = np.linalg.eigh(H)
        # isolation of flat bands at this TRIM
        flat_split = float(ev[mid] - ev[mid - 1])
        remote = float(min(ev[mid - 1] - ev[mid - 2], ev[mid + 1] - ev[mid]))

        xi = None
        defined = False
        reason = ""
        # Parity requires a unitary C_2 that preserves the momentum (fixed point) and the Hamiltonian.
        if dist_gamma > 1e-8:
            reason = "point is not fixed by inversion about Gamma_m"
        elif r_gamma > 1e-8:
            reason = "two-valley C_2 does not preserve H at inversion about Gamma_m"
        else:
            # eigenvalue of C_2 on the flat-band subspace
            defined = True
        rows.append(dict(
            name=name, dist_gamma=dist_gamma, dist_minus=dist_minus,
            r_gamma=r_gamma, r_minus=r_minus, r_c2t=r_c2t,
            flat_split=flat_split, remote=remote,
            xi=xi, defined=defined, reason=reason,
            e_minus=float(ev[mid - 1]), e_plus=float(ev[mid]),
        ))
    return rows


def arf_from_parities(xis):
    if any(x is None for x in xis) or any(abs(abs(x) - 1.0) > 1e-6 for x in xis):
        return None, "not assigned: parities are not all well-defined +/-1"
    bits = [0 if x > 0 else 1 for x in xis]
    bG, b1, b2, b3 = bits
    if b3 != ((bG + b1 + b2) % 2):
        return None, "not assigned: TRIM bits violate b_M3 = b_Gamma + b_M1 + b_M2 mod 2"
    a = (b1 + bG) % 2
    b = (b2 + bG) % 2
    return int(a * b), "assigned"


def run_full():
    t0 = time.perf_counter()
    print("Bridge JXP1: full numerical run")
    print(f"N_shell = {N_SHELL}, grids = {GRIDS}, B_ext = 0, zero fitting parameters")
    print("Symmetry operators: permutation-with-phase only; no dense Kronecker SVD")
    print(f"Arf rule fixed before evaluation: {ARF_RULE}")
    print()

    geo = geometry_check()
    print("[C1] Fixed points of inversion about Gamma_m")
    print(f"  fixed-point fractional coordinates from Gamma_m: {geo['fixed']}")
    print(f"  TRIM fractional coordinates: {geo['trim']}")
    print(f"  K_m fractional: {geo['km']}  is fixed: {geo['km_is_fixed']}")
    print(f"  K_m' fractional: {geo['kmp']}  is fixed: {geo['kmp_is_fixed']}")
    print(f"  C1: {'PASS' if geo['ok'] else 'FAIL'}")
    print()

    cases = _cases()
    nproc = min(8, os.cpu_count() or 1)
    results = {}
    with Pool(nproc) as pool:
        for label, theta, kappa, alpha in cases:
            for delta in DELTA_LIST:
                for n_grid in GRIDS:
                    t1 = time.perf_counter()
                    res = evaluate_grid(label, theta, kappa, delta, n_grid, pool)
                    res["time"] = time.perf_counter() - t1
                    results[(label, delta, n_grid)] = res
                    print(f"  grid done: {label}, theta={theta:.5f} deg, kappa={kappa}, Delta={delta} meV, {n_grid}x{n_grid}, {res['time']:.1f} s")

    print()
    print("[Berry] Flat-band gaps, Chern numbers, C2-evenness, C3, localization")
    print("  case | Delta | grid | flat direct gap | remote gap | C_- | C_+ | C_sub | evenness rel (Omega_-) | even abs | C3 spread Omega_- at M | max |Omega_-| at | C4 | time s")
    summary = []
    for label, theta, kappa, alpha in cases:
        for delta in DELTA_LIST:
            for n_grid in GRIDS:
                r = results[(label, delta, n_grid)]
                ev_rel, ev_abs = evenness_residual(r["omega_minus"])
                ev_rel_p, ev_abs_p = evenness_residual(r["omega_plus"])
                ev_rel_s, ev_abs_s = evenness_residual(r["omega_sub"])
                mvals, c3 = c3_residual(r["omega_minus"])
                loc = localization(r["omega_minus"])
                loc_p = localization(r["omega_plus"])
                row = dict(label=label, delta=delta, n_grid=n_grid, r=r,
                           ev_rel=ev_rel, ev_abs=ev_abs, ev_rel_p=ev_rel_p, ev_rel_s=ev_rel_s,
                           mvals=mvals, c3=c3, loc=loc, loc_p=loc_p)
                summary.append(row)
                print(
                    f"  {label:16s} | {delta:5.1f} | {n_grid:2d} | {r['direct_flat_gap']:.6e} | {r['remote_gap']:.6e} | "
                    f"{r['C_minus']:+.6f} | {r['C_plus']:+.6f} | {r['C_sub']:+.6f} | "
                    f"{ev_rel:.6e} | {ev_abs:.6e} | {c3:.6e} | {','.join(loc['locations'])} | "
                    f"{'yes' if loc['at_trim'] else 'no'} | {r['time']:.1f}"
                )
                print(
                    f"      Omega_+ evenness rel {ev_rel_p:.6e}; subspace Omega evenness rel {ev_rel_s:.6e}; "
                    f"M values {mvals[0]:+.6e}, {mvals[1]:+.6e}, {mvals[2]:+.6e}; "
                    f"Voronoi |Omega_-| fractions "
                    + ", ".join(f"{k}={v:.4f}" for k, v in loc["fracs"].items())
                    + f"; Omega_+ maxima at {','.join(loc_p['locations'])}"
                )

    print()
    print("[C5] Inversion parities at the 4 pillowcase TRIM points (N_shell = 6)")
    parity_rows = []
    for label, theta, kappa, alpha in cases:
        for delta in DELTA_LIST:
            rows = parity_analysis(theta, kappa, delta)
            print(f"  {label}, Delta_hBN = {delta} meV")
            for row in rows:
                print(
                    f"    {row['name']:6s} dist_to_fixed_Gamma={row['dist_gamma']:.3e} dist(-k,k)={row['dist_minus']:.3e} "
                    f"C2 residual Gamma-map={row['r_gamma']:.6e} C2 residual minus-map={row['r_minus']:.6e} "
                    f"C2T residual={row['r_c2t']:.6e} flat split={row['flat_split']:.6e} remote={row['remote']:.6e} "
                    f"xi={'undefined' if not row['defined'] else row['xi']} ({row['reason'] or 'defined'})"
                )
            xis = [row["xi"] if row["defined"] else None for row in rows]
            if delta != 0.0:
                arf, why = None, "not applicable: Delta_hBN = 15 meV breaks C_2z"
            else:
                arf, why = arf_from_parities(xis)
            prod = None
            if all(row["defined"] for row in rows):
                prod = float(np.prod([row["xi"] for row in rows]))
            print(f"    parity product: {prod if prod is not None else 'undefined'}; Arf: {arf if arf is not None else 'not assigned'} ({why})")
            parity_rows.append(dict(label=label, delta=delta, rows=rows, arf=arf, why=why, prod=prod))

    # Verdict
    c1 = geo["ok"]
    # C2: Delta=0, Omega even under inversion about Gamma_m, on both grids, all cases. Use Omega_- and require relative residual <= EVEN_TOL
    c2_fail = []
    c3_fail = []
    c4_fail = []
    isolated_fail = []
    for row in summary:
        if row["delta"] != 0.0:
            continue
        if row["ev_rel"] > EVEN_TOL:
            c2_fail.append((row["label"], row["n_grid"], row["ev_rel"]))
        if row["c3"] > C3_TOL:
            c3_fail.append((row["label"], row["n_grid"], row["c3"]))
        if not row["loc"]["at_trim"]:
            c4_fail.append((row["label"], row["n_grid"], row["loc"]["locations"]))
        if row["r"]["remote_gap"] <= 0.0:
            isolated_fail.append((row["label"], row["n_grid"], row["r"]["remote_gap"]))
    c2 = len(c2_fail) == 0
    c3 = len(c3_fail) == 0
    c4 = len(c4_fail) == 0
    c5 = all(p["arf"] is not None for p in parity_rows if p["delta"] == 0.0)

    if (not c1) or (not c2) or (not c3) or (not c4):
        verdict = "FAIL"
    elif not c5 or isolated_fail:
        verdict = "PARTIAL"
    else:
        verdict = "PASS"

    print()
    print("[Verdict]")
    print(f"  C1 geometry: {'PASS' if c1 else 'FAIL'}")
    print(f"  C2 Omega C2-even at Delta=0: {'PASS' if c2 else 'FAIL'}  failures={c2_fail}")
    print(f"  C3 Omega(M1)=Omega(M2)=Omega(M3): {'PASS' if c3 else 'FAIL'}  failures={c3_fail}")
    print(f"  C4 |Omega| maxima at TRIM: {'PASS' if c4 else 'FAIL'}  failures={c4_fail}")
    print(f"  C5 parities and Arf: {'PASS' if c5 else 'NOT SATISFIED'}")
    print(f"  remote isolation issues: {isolated_fail}")
    print(f"  VERDICT: {verdict}")

    plot_main(summary, parity_rows, verdict)
    plot_rainbow(summary, verdict)
    dt = time.perf_counter() - t0
    print(f"Total wall time of --run: {dt:.2f} s")
    print(f"VERDICT: {verdict}")
    return 0


def plot_main(summary, parity_rows, verdict):
    fig, axes = plt.subplots(2, 2, figsize=(13.6, 10.2), dpi=160)
    fig.suptitle(
        f"Bridge JXP1 — Pillowcase T^2/Z_2 diagnostics (N_shell = {N_SHELL}, B_ext = 0) — verdict {verdict}",
        fontsize=12, fontweight="bold",
    )
    # Panel 1: evenness residual
    ax = axes[0, 0]
    labels = []
    vals = []
    colors = []
    for row in summary:
        if row["n_grid"] != 36:
            continue
        labels.append(f"{row['label']}\nD={row['delta']:.0f}")
        vals.append(max(row["ev_rel"], 1e-16))
        colors.append("#1f77b4" if row["delta"] == 0 else "#d62728")
    ax.bar(range(len(vals)), vals, color=colors)
    ax.set_yscale("log")
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=7.5)
    ax.axhline(EVEN_TOL, color="black", ls="--", lw=1, label=f"C2 tolerance {EVEN_TOL:.0e}")
    ax.set_ylabel("Relative C2-evenness residual of Omega_-")
    ax.set_title("1. Descent test: Omega(k) vs Omega(2 Gamma_m - k), 36x36")
    ax.legend(fontsize=8)

    # Panel 2: C3 spread
    ax = axes[0, 1]
    labels, vals, colors = [], [], []
    for row in summary:
        if row["n_grid"] != 36:
            continue
        labels.append(f"{row['label']}\nD={row['delta']:.0f}")
        vals.append(max(row["c3"], 1e-16))
        colors.append("#2ca02c" if row["delta"] == 0 else "#ff7f0e")
    ax.bar(range(len(vals)), vals, color=colors)
    ax.set_yscale("log")
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=7.5)
    ax.axhline(C3_TOL, color="black", ls="--", lw=1, label=f"C3 tolerance {C3_TOL:.0e}")
    ax.set_ylabel("max Omega_-(M) - min Omega_-(M)")
    ax.set_title("2. C3 consistency at M_1, M_2, M_3, 36x36")
    ax.legend(fontsize=8)

    # Panel 3: Chern numbers
    ax = axes[1, 0]
    xs = np.arange(len(labels))
    cm, cp = [], []
    labels = []
    for row in summary:
        if row["n_grid"] != 36:
            continue
        labels.append(f"{row['label']}\nD={row['delta']:.0f}")
        cm.append(row["r"]["C_minus"])
        cp.append(row["r"]["C_plus"])
    xs = np.arange(len(labels))
    ax.bar(xs - 0.18, cm, width=0.36, label="C_-", color="#4c78a8")
    ax.bar(xs + 0.18, cp, width=0.36, label="C_+", color="#f58518")
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=7.5)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_ylabel("Chern number")
    ax.set_title("3. Flat-band Chern numbers, 36x36")
    ax.legend(fontsize=8)

    # Panel 4: parity residuals
    ax = axes[1, 1]
    names = []
    rg, rm = [], []
    for p in parity_rows:
        for row in p["rows"]:
            names.append(f"{p['label'].replace('chiral ', '')}\n{row['name']}\nD={p['delta']:.0f}")
            rg.append(max(row["r_gamma"], 1e-16))
            rm.append(max(row["r_minus"], 1e-16))
    xs = np.arange(len(names))
    ax.bar(xs - 0.18, rg, width=0.36, label="C2 residual, inversion about Gamma_m", color="#9467bd")
    ax.bar(xs + 0.18, rm, width=0.36, label="C2 residual, inversion about K_m", color="#8c564b")
    ax.set_yscale("log")
    ax.set_xticks(xs)
    ax.set_xticklabels(names, fontsize=5.5)
    ax.set_ylabel("Relative intertwining residual")
    ax.set_title("4. Two-valley C2 residual at the 4 TRIM points")
    ax.legend(fontsize=7.5)

    fig.tight_layout(rect=[0, 0, 1, 0.96])
    path = os.path.join(HERE, "bridge_jxp1_pillowcase.png")
    fig.savefig(path, dpi=160)
    plt.close(fig)
    print(f"Wrote {path}")


def plot_rainbow(summary, verdict):
    # Choose JX1 benchmark, Delta=0, 36x36 as the geometry panel, plus chiral alpha_1 and Delta=15.
    def pick(label, delta, n=36):
        for row in summary:
            if row["label"] == label and row["delta"] == delta and row["n_grid"] == n:
                return row
        raise KeyError(label)

    panels = [
        (pick("JX1 benchmark", 0.0), "JX1 benchmark, Delta_hBN = 0"),
        (pick("JX1 benchmark", 15.0), "JX1 benchmark, Delta_hBN = 15 meV"),
        (pick("chiral alpha_1", 0.0), "chiral alpha_1, Delta_hBN = 0"),
        (pick("chiral alpha_1", 15.0), "chiral alpha_1, Delta_hBN = 15 meV"),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(14.4, 10.8), dpi=180)
    fig.suptitle(
        f"Bridge JXP1 — 2D Rainbow Diagnostics: Berry curvature on the pillowcase T^2/Z_2 and its 4 TRIM nodes (B_ext = 0) — {verdict}",
        fontsize=11.6, fontweight="bold", y=0.985,
    )
    trim_xy = {"Gamma": (0.0, 0.0), "M_1": (0.5, 0.0), "M_2": (0.0, 0.5), "M_3": (0.5, 0.5)}
    for ax, (row, title) in zip(axes.ravel(), panels):
        om = row["r"]["omega_minus"]
        n = om.shape[0]
        norm = om / (2.0 * math.pi / (n * n))
        # periodic display including the far edge
        im = ax.imshow(
            norm.T, origin="lower", extent=[0.0, 1.0, 0.0, 1.0],
            cmap="turbo", aspect="equal", interpolation="nearest",
        )
        # Voronoi boundaries of the 4 TRIM points in fractional coordinates: lines s=1/4, 3/4 and t=1/4, 3/4
        for v in (0.25, 0.75):
            ax.axvline(v, color="white", lw=0.8, ls="--", alpha=0.85)
            ax.axhline(v, color="white", lw=0.8, ls="--", alpha=0.85)
        for name, (s, t) in trim_xy.items():
            ax.plot(s, t, marker="o", ms=8, mfc="white", mec="black", mew=1.2)
            ax.text(s + 0.02, t + 0.02, name, color="white", fontsize=9, fontweight="bold")
        # mark maxima
        loc = row["loc"]
        cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        cb.set_label("Normalized Omega_-(k) [mean = C_-]", fontsize=9)
        ax.set_xlabel("Fractional s from Gamma_m (k = Gamma_m + s B_1 + t B_2)", fontsize=8.6)
        ax.set_ylabel("Fractional t from Gamma_m", fontsize=9)
        ax.set_title(
            f"{title}\nC_- = {row['r']['C_minus']:+.4f}, evenness rel = {row['ev_rel']:.2e}, maxima: {', '.join(loc['locations'])}",
            fontsize=9.4, fontweight="bold",
        )
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
    fig.tight_layout(rect=[0, 0, 1, 0.955])
    path = os.path.join(HERE, "bridge_jxp1_rainbow.png")
    fig.savefig(path, dpi=180)
    plt.close(fig)
    print(f"Wrote {path}")
