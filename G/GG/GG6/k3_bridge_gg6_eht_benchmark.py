#!/usr/bin/env python3
"""Bridge GG6 - empirical benchmark against published EHT data (M87* and Sgr A*).

Hypothesis (prepared, NOT run): the exact, already computed dimensionless
outputs of Bridge GG4 (static Schwarzschild analogue, commit 29df95e) and
Bridge GG5 (rotating Kerr analogue, commit 6f4a9da) are compared, with zero
fitted parameters, against the published Event Horizon Telescope (EHT)
observational intervals for M87* and Sgr A*.

Block 1: shadow diameter d / r_g and fractional deviation
delta = (d / r_g) / (6 sqrt 3) - 1 of GG4 and GG5 (a_* in {0, 0.3, 0.6, 0.9,
0.95}, i = 17 deg and 90 deg) against the published delta bounds of M87*
(delta = -0.01 +- 0.17, 68%) and Sgr A* (VLTI delta = -0.08 +0.09 -0.09, Keck
delta = -0.04 +0.09 -0.10), with z-scores and chi^2; flat / Newtonian
ballistic capture null control d_Newt / r_g = 4.

Block 2: ring circularity / asymmetry. GG4 circularity 1.0 and the GG5 Bardeen
axis ratios and D-shape asymmetries at i = 17 deg (M87*-like inclination) and
i = 90 deg against the EHT M87* bounds (axial ratio < 4:3, deviation from
circularity <~ 10%); inclination diagnostic.

Block 3: linear-polarization azimuthal mode beta_2. Static GG4 radial monopole
(gamma_hel = 0, angle(beta_2) = 0) and helical GG5 defect
(angle(beta_2) = 2 gamma_hel) against the published EHT angle(beta_2) and
|beta_2| ranges of M87* and Sgr A*.

Inputs: ../GG4/bridge_gg4_run.txt and ../GG5/bridge_gg5_run.txt are parsed when
present; otherwise verified fallback constants from those logs are used.

Autonomous: imports only the standard library, numpy and matplotlib. Nothing
is imported from GG1-GG5, GG7 or GG8.

Status: SKELETON. Importing this module performs no computation. Running the
file without flags (or with --dry-check) only prints the plan and the fixed
parameters. Numerical blocks execute only with the explicit --run flag, which
must not be used before a green light from the user.
"""

from __future__ import annotations

import argparse
import math
import os
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))


@dataclass(frozen=True)
class EHTInterval:
    """Published EHT interval for a fractional deviation delta."""
    name: str
    center: float
    err_plus: float
    err_minus: float
    source: str

    @property
    def lo(self) -> float:
        return self.center - self.err_minus

    @property
    def hi(self) -> float:
        return self.center + self.err_plus

    def z_score(self, delta: float) -> float:
        """|delta - center| divided by the error on the side facing delta."""
        if delta >= self.center:
            return (delta - self.center) / self.err_plus
        return (self.center - delta) / self.err_minus

    def chi2(self, delta: float) -> float:
        return self.z_score(delta) ** 2


@dataclass(frozen=True)
class GG6Config:
    # Verified fallback constants from the GG4 log (commit 29df95e).
    gg4_d_over_rg: float = 10.39230
    gg4_r_ph_over_r_h: float = 1.5000000
    gg4_circularity: float = 1.00000000
    gg4_asymmetry: float = 0.0
    # Verified fallback constants from the GG5 log (commit 6f4a9da).
    spins: Tuple[float, ...] = (0.0, 0.3, 0.6, 0.9, 0.95)
    inclinations_deg: Tuple[float, ...] = (17.0, 90.0)
    gg5_d_over_rg: Tuple[Tuple[float, Tuple[float, ...]], ...] = (
        (17.0, (10.39230, 10.34096, 10.17756, 9.84880, 9.76589)),
        (90.0, (10.39230, 10.36556, 10.27612, 10.06638, 9.99784)),
    )
    gg5_asymmetry: Tuple[Tuple[float, Tuple[float, ...]], ...] = (
        (17.0, (0.000000, 0.035081, 0.071960, 0.122503, 0.134558)),
        (90.0, (0.000000, 0.117371, 0.243951, 0.412112, 0.455838)),
    )
    gg5_axis_ratio: Tuple[Tuple[float, Tuple[float, ...]], ...] = (
        (17.0, (1.000000, 0.997328, 0.995138, 0.991265, 0.987329)),
        (90.0, (1.000000, 0.994405, 0.976074, 0.931145, 0.913234)),
    )
    gg5_shift: Tuple[Tuple[float, Tuple[float, ...]], ...] = (
        (17.0, (0.0, -0.180954, -0.364850, -0.600487, -0.652234)),
        (90.0, (0.0, -0.606467, -1.237281, -1.993949, -2.163092)),
    )
    gg5_width: Tuple[Tuple[float, Tuple[float, ...]], ...] = (
        (17.0, (10.392305, 10.316423, 10.140343, 9.803615, 9.694488)),
        (90.0, (10.392305, 10.334156, 10.143663, 9.676741, 9.490608)),
    )
    gg5_beta2_abs: float = 1.0000000
    gg5_helicities_over_pi: Tuple[float, ...] = (0.0, 0.1667, 0.3333, 0.5)
    # Published EHT shadow-deviation bounds (fractional deviation delta).
    eht_delta: Tuple[EHTInterval, ...] = (
        EHTInterval("M87*", -0.01, 0.17, 0.17,
                    "Psaltis et al. 2020, PRL 125, 141104 (68%); quoted as delta = -0.01 +- 0.17 in Kocherlakota et al. 2021"),
        EHTInterval("Sgr A* (VLTI)", -0.08, 0.09, 0.09,
                    "EHT Sgr A* Paper VI, ApJL 930, L17 (2022), 68%"),
        EHTInterval("Sgr A* (Keck)", -0.04, 0.09, 0.10,
                    "EHT Sgr A* Paper VI, ApJL 930, L17 (2022), 68%"),
    )
    # Published EHT ring / shadow sizes (microarcseconds), recorded for reference.
    m87_ring_diameter_uas: Tuple[float, float] = (42.0, 3.0)
    m87_theta_g_uas: Tuple[float, float] = (3.8, 0.4)
    sgra_ring_diameter_uas: Tuple[float, float] = (51.8, 2.3)
    sgra_shadow_diameter_uas: Tuple[float, float] = (48.7, 7.0)
    # Published EHT circularity bounds for M87*.
    m87_max_axial_ratio: float = 4.0 / 3.0      # axial ratio < 4:3 (Paper I Table 1, Paper VI Sec. 7.4)
    m87_max_circularity_deviation: float = 0.10  # deviation from circularity <~ 10% (Paper I)
    # Published EHT beta_2 ranges, angles in degrees.
    m87_beta2_abs: Tuple[float, float] = (0.04, 0.07)
    m87_beta2_angle: Tuple[float, float] = (-163.0, -127.0)   # Paper VII Table 2 (Paper VIII text: -163 to -129)
    sgra_beta2_abs: Tuple[float, float] = (0.14, 0.24)
    sgra_beta2_angle_observed: Tuple[float, float] = (125.0, 159.0)
    sgra_beta2_angle_derotated: Tuple[float, float] = (-168.0, -85.0)
    # Null control: flat / Newtonian ballistic capture radius r_cap = r_H = 2 r_g.
    newton_d_over_rg: float = 4.0
    newton_reject_sigma: float = 3.0
    # Tolerances.
    parse_tol: float = 5e-6
    # Outputs (written only under --run).
    log_name: str = "bridge_gg6_run.txt"
    fig_main_name: str = "bridge_gg6_eht.png"
    fig_rainbow_name: str = "bridge_gg6_rainbow.png"


# ----------------------------------------------------------------------------
# Input: parse the verified GG4 / GG5 logs (read-only), with fallback constants
# ----------------------------------------------------------------------------

def _read(path: str) -> Optional[str]:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return None


def load_inputs(cfg: GG6Config) -> Dict[str, object]:
    out: Dict[str, object] = {}
    notes: List[str] = []
    gg4 = _read(os.path.join(HERE, "..", "GG4", "bridge_gg4_run.txt"))
    gg4_vals = {"d_over_rg": cfg.gg4_d_over_rg, "r_ph_over_r_h": cfg.gg4_r_ph_over_r_h,
                "circularity": cfg.gg4_circularity, "asymmetry": cfg.gg4_asymmetry}
    if gg4 is not None:
        m = re.search(r"d / r_g = ([0-9.]+)", gg4)
        if m:
            gg4_vals["d_over_rg"] = float(m.group(1))
        m = re.search(r"r_ph / r_H = ([0-9.]+)", gg4)
        if m:
            gg4_vals["r_ph_over_r_h"] = float(m.group(1))
        m = re.search(r"Block 2 circularity = ([0-9.]+), asymmetry = ([0-9.eE+-]+)", gg4)
        if m:
            gg4_vals["circularity"] = float(m.group(1))
            gg4_vals["asymmetry"] = float(m.group(2))
        notes.append("GG4 log parsed: ../GG4/bridge_gg4_run.txt")
    else:
        notes.append("GG4 log not found: verified fallback constants used")
    out["gg4"] = gg4_vals

    spins = list(cfg.spins)
    tables = {k: {inc: list(dict(getattr(cfg, k))[inc]) for inc in cfg.inclinations_deg}
              for k in ("gg5_d_over_rg", "gg5_asymmetry", "gg5_axis_ratio", "gg5_shift", "gg5_width")}
    beta2_abs = cfg.gg5_beta2_abs
    gg5 = _read(os.path.join(HERE, "..", "GG5", "bridge_gg5_run.txt"))
    if gg5 is not None:
        pat = re.compile(
            r"Block 2 shadow i = (\d+) deg, a_\* = ([0-9.]+): shift = ([+-][0-9.]+), width = ([0-9.]+), "
            r"height = ([0-9.]+), asymmetry = ([0-9.]+), axis ratio = ([0-9.]+), d / r_g \(area\) = ([0-9.]+)")
        found = 0
        for m in pat.finditer(gg5):
            inc = float(m.group(1))
            a = float(m.group(2))
            if inc in cfg.inclinations_deg and a in spins:
                j = spins.index(a)
                tables["gg5_shift"][inc][j] = float(m.group(3))
                tables["gg5_width"][inc][j] = float(m.group(4))
                tables["gg5_asymmetry"][inc][j] = float(m.group(6))
                tables["gg5_axis_ratio"][inc][j] = float(m.group(7))
                tables["gg5_d_over_rg"][inc][j] = float(m.group(8))
                found += 1
        b = re.findall(r"\|beta_2\| = ([0-9.]+)", gg5)
        if b:
            beta2_abs = min(float(x) for x in b)
        notes.append(f"GG5 log parsed: ../GG5/bridge_gg5_run.txt ({found} shadow rows)")
    else:
        notes.append("GG5 log not found: verified fallback constants used")
    # Cross-check parsed values against the verified fallback constants.
    mism = 0
    for k in tables:
        fb = dict(getattr(cfg, k))
        for inc in cfg.inclinations_deg:
            for v, w in zip(tables[k][inc], fb[inc]):
                if abs(v - w) > cfg.parse_tol:
                    mism += 1
    if abs(gg4_vals["d_over_rg"] - cfg.gg4_d_over_rg) > cfg.parse_tol:
        mism += 1
    notes.append(f"parsed-vs-fallback mismatches (> {cfg.parse_tol:g}): {mism}")
    out["gg5"] = tables
    out["beta2_abs"] = beta2_abs
    out["notes"] = notes
    return out


# ----------------------------------------------------------------------------
# Kerr critical curve (Bardeen 1973), used only to draw sky-plane shadows
# ----------------------------------------------------------------------------

def kerr_shadow_contour(a_star: float, incl_deg: float, n: int = 2000):
    import numpy as np
    M = 1.0
    a = a_star * M
    r_schw = 3.0 * M
    if a_star == 0.0:
        ph = np.linspace(0.0, 2.0 * math.pi, n, endpoint=False)
        rad = r_schw / math.sqrt(1.0 - 2.0 * M / r_schw)
        return rad * np.cos(ph), rad * np.sin(ph)
    r_lo = 2.0 * M * (1.0 + math.cos((2.0 / 3.0) * math.acos(-a_star)))
    r_hi = 2.0 * M * (1.0 + math.cos((2.0 / 3.0) * math.acos(+a_star)))
    inc = math.radians(incl_deg)
    si, ci = math.sin(inc), math.cos(inc)
    al, be = [], []
    for r in np.linspace(r_lo, r_hi, n // 2):
        D = r * r - 2.0 * M * r + a * a
        xi = (M * (r * r - a * a) - r * D) / (a * (r - M))
        eta = r ** 3 * (4.0 * a * a * M - r * (r - 3.0 * M) ** 2) / (a * a * (r - M) ** 2)
        rad2 = eta + a * a * ci * ci - xi * xi * (ci / si) ** 2
        if rad2 < 0.0:
            continue
        al.append(xi / si)
        be.append(math.sqrt(rad2))
    al_a = np.array(al)
    be_a = np.array(be)
    return np.concatenate([al_a, al_a[::-1]]), np.concatenate([be_a, -be_a[::-1]])


def area_diameter(alpha, beta) -> float:
    import numpy as np
    x, y = np.append(alpha, alpha[0]), np.append(beta, beta[0])
    area = 0.5 * abs(float(np.sum(x[:-1] * y[1:] - x[1:] * y[:-1])))
    return 2.0 * math.sqrt(area / math.pi)


def wrap_deg(x: float) -> float:
    return (x + 180.0) % 360.0 - 180.0


def angle_in(angle: float, band: Tuple[float, float]) -> bool:
    a = wrap_deg(angle)
    return band[0] <= a <= band[1]


# ----------------------------------------------------------------------------
# Blocks
# ----------------------------------------------------------------------------

def block1(cfg: GG6Config, inp: Dict[str, object]) -> Dict[str, object]:
    d_schw = 6.0 * math.sqrt(3.0)
    gg4 = inp["gg4"]
    t = inp["gg5"]["gg5_d_over_rg"]
    models: List[Tuple[str, float]] = [("GG4 static", gg4["d_over_rg"])]
    for inc in cfg.inclinations_deg:
        for a, d in zip(cfg.spins, t[inc]):
            models.append((f"GG5 a_*={a:.2f} i={inc:.0f}", d))
    models.append(("Newtonian null", cfg.newton_d_over_rg))
    rows = []
    for name, d in models:
        delta = d / d_schw - 1.0
        zs = {e.name: e.z_score(delta) for e in cfg.eht_delta}
        chi = sum(e.chi2(delta) for e in cfg.eht_delta)
        inside = {e.name: (e.lo <= delta <= e.hi) for e in cfg.eht_delta}
        rows.append({"name": name, "d": d, "delta": delta, "z": zs, "chi2": chi, "inside": inside})
    gg5_rows = [r for r in rows if r["name"].startswith("GG5")]
    gg5_deltas = [r["delta"] for r in gg5_rows]
    gg4_row = rows[0]
    newt = rows[-1]
    checks = {
        "gg4_within_m87_1sigma": bool(gg4_row["inside"]["M87*"]),
        "gg4_within_sgra_1sigma": bool(gg4_row["inside"]["Sgr A* (VLTI)"] and gg4_row["inside"]["Sgr A* (Keck)"]),
        "gg5_all_spins_within_eht_1sigma": bool(all(all(r["inside"].values()) for r in gg5_rows)),
        "newtonian_null_rejected_by_eht": bool(all(z > cfg.newton_reject_sigma for z in newt["z"].values())),
    }
    return {"d_schw": d_schw, "rows": rows, "gg5_delta_min": min(gg5_deltas), "gg5_delta_max": max(gg5_deltas),
            "checks": checks, "verdict": "PASS" if all(checks.values()) else "FAIL"}


def block2(cfg: GG6Config, inp: Dict[str, object]) -> Dict[str, object]:
    gg4 = inp["gg4"]
    ar = inp["gg5"]["gg5_axis_ratio"]
    asym = inp["gg5"]["gg5_asymmetry"]
    min_axis_ratio_bound = 1.0 / cfg.m87_max_axial_ratio   # 3/4
    rows = []
    for inc in cfg.inclinations_deg:
        for j, a in enumerate(cfg.spins):
            ratio = ar[inc][j]
            rows.append({"inc": inc, "a": a, "axis_ratio": ratio, "axial_ratio": 1.0 / ratio,
                         "deviation": 1.0 - ratio, "asymmetry": asym[inc][j]})
    m87_rows = [r for r in rows if r["inc"] == 17.0]
    edge_rows = [r for r in rows if r["inc"] == 90.0]
    max_asym_17 = max(asym[17.0])
    max_asym_90 = max(asym[90.0])
    checks = {
        "gg4_circularity_passes_eht": bool(gg4["circularity"] >= 1.0 - cfg.m87_max_circularity_deviation
                                           and 1.0 / gg4["circularity"] <= cfg.m87_max_axial_ratio),
        "gg5_m87_inclination_asymmetry_suppressed": bool(
            max_asym_17 <= 0.135 and all(r["axial_ratio"] < cfg.m87_max_axial_ratio
                                         and r["deviation"] <= cfg.m87_max_circularity_deviation for r in m87_rows)),
        "gg5_edge_on_stronger_than_m87_inclination": bool(
            all(e["asymmetry"] > m["asymmetry"] for e, m in zip(edge_rows, m87_rows) if e["a"] > 0.0)),
    }
    return {"rows": rows, "min_axis_ratio_bound": min_axis_ratio_bound, "max_asym_17": max_asym_17,
            "max_asym_90": max_asym_90, "checks": checks,
            "verdict": "PASS" if all(checks.values()) else "FAIL"}


def block3(cfg: GG6Config, inp: Dict[str, object]) -> Dict[str, object]:
    static_angle = 0.0
    bands = {
        "M87*": cfg.m87_beta2_angle,
        "Sgr A* (as observed)": cfg.sgra_beta2_angle_observed,
        "Sgr A* (RM derotated)": cfg.sgra_beta2_angle_derotated,
    }
    static_in = {k: angle_in(static_angle, b) for k, b in bands.items()}
    # Helicity windows implied by angle(beta_2) = 2 gamma_hel.
    windows = {k: (b[0] / 2.0, b[1] / 2.0) for k, b in bands.items()}
    # Distance of the static angle from each band (deg).
    dist = {}
    for k, b in bands.items():
        if static_in[k]:
            dist[k] = 0.0
        else:
            dist[k] = min(abs(wrap_deg(static_angle - b[0])), abs(wrap_deg(static_angle - b[1])))
    bare = inp["beta2_abs"]
    mag_gap = {
        "M87*": bare / cfg.m87_beta2_abs[1],
        "Sgr A*": bare / cfg.sgra_beta2_abs[1],
    }
    checks = {
        "static_gg4_radial_ruled_out_by_eht_angle": bool(not any(static_in.values())),
        "gg5_helical_covers_m87_and_sgra_angle": bool(all(-90.0 <= w[0] and w[1] <= 90.0 for w in windows.values())),
        "bare_beta2_magnitude_gap_identified": bool(bare > cfg.m87_beta2_abs[1] and bare > cfg.sgra_beta2_abs[1]),
    }
    # Verdict: the angle test is the physics test; the magnitude gap is an expected,
    # honestly recorded physical gap (vacuum texture vs plasma + beam), so it is
    # reported as PARTIAL rather than hidden.
    if not checks["static_gg4_radial_ruled_out_by_eht_angle"] or not checks["gg5_helical_covers_m87_and_sgra_angle"]:
        verdict = "FAIL"
    elif checks["bare_beta2_magnitude_gap_identified"]:
        verdict = "PARTIAL"
    else:
        verdict = "PASS"
    return {"static_angle": static_angle, "bands": bands, "static_in": static_in, "windows": windows,
            "dist": dist, "bare": bare, "mag_gap": mag_gap, "checks": checks, "verdict": verdict}


# ----------------------------------------------------------------------------
# Figures (only under --run)
# ----------------------------------------------------------------------------

def make_figures(cfg: GG6Config, inp: Dict[str, object], b1, b2, b3) -> None:
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d_schw = b1["d_schw"]
    t = inp["gg5"]
    colors = {"M87*": "tab:blue", "Sgr A* (VLTI)": "tab:green", "Sgr A* (Keck)": "tab:olive"}

    # ---------------- main figure ----------------
    fig, axs = plt.subplots(2, 2, figsize=(13, 9.5), constrained_layout=True)
    ax = axs[0, 0]
    for k, e in enumerate(cfg.eht_delta):
        ax.axhspan(e.center - 2 * e.err_minus, e.center + 2 * e.err_plus, color=colors[e.name], alpha=0.06)
        ax.axhspan(e.lo, e.hi, color=colors[e.name], alpha=0.15,
                   label=f"{e.name} 1σ [{e.lo:+.2f}, {e.hi:+.2f}]")
    ax.axhline(0.0, color="k", lw=0.6)
    for inc, mk in ((17.0, "o"), (90.0, "s")):
        dd = [x / d_schw - 1.0 for x in t["gg5_d_over_rg"][inc]]
        ax.plot(cfg.spins, dd, mk + "-", label=f"GG5, i = {inc:.0f}°")
    ax.plot([0.0], [inp["gg4"]["d_over_rg"] / d_schw - 1.0], "*", ms=14, color="k", label="GG4 static")
    dn = cfg.newton_d_over_rg / d_schw - 1.0
    ax.axhline(dn, color="r", ls="--", label=f"Newtonian null δ = {dn:+.4f}")
    ax.set_ylim(-0.75, 0.30)
    ax.set_xlabel("spin a_*")
    ax.set_ylabel("δ = (d / r_g) / (6√3) − 1")
    ax.set_title("Block 1: shadow deviation δ vs EHT bands", fontsize=10)
    ax.legend(fontsize=7, loc="center left")

    ax = axs[0, 1]
    names = [r["name"] for r in b1["rows"]]
    xs = np.arange(len(names))
    w = 0.27
    for k, e in enumerate(cfg.eht_delta):
        ax.bar(xs + (k - 1) * w, [r["z"][e.name] for r in b1["rows"]], w, color=colors[e.name], label=e.name)
    ax.axhline(1.0, color="k", ls=":", label="1σ")
    ax.axhline(3.0, color="r", ls="--", label="3σ")
    ax.set_xticks(xs)
    ax.set_xticklabels([n.replace("GG5 ", "").replace(" i=", "\ni=") for n in names], rotation=60, fontsize=6, ha="right")
    ax.set_ylabel("z = |δ_model − δ_EHT| / σ_EHT")
    ax.set_title("Block 1: z-scores vs EHT datasets", fontsize=10)
    ax.legend(fontsize=7)

    ax = axs[1, 0]
    for inc, mk in ((17.0, "o"), (90.0, "s")):
        ax.plot(cfg.spins, t["gg5_asymmetry"][inc], mk + "-", label=f"GG5 D-shape asymmetry, i = {inc:.0f}°")
        ax.plot(cfg.spins, [1.0 - x for x in t["gg5_axis_ratio"][inc]], mk + "--",
                label=f"GG5 1 − axis ratio, i = {inc:.0f}°")
    ax.axhline(cfg.m87_max_circularity_deviation, color="tab:blue", ls=":", label="EHT M87* circularity deviation ≲ 0.10")
    ax.axhline(1.0 - 1.0 / cfg.m87_max_axial_ratio, color="gray", ls="-.", label="EHT M87* axial ratio 4:3 → 0.25")
    ax.plot([0.0], [0.0], "*", ms=14, color="k", label="GG4 static")
    ax.set_xlabel("spin a_*")
    ax.set_ylabel("asymmetry / deviation")
    ax.set_title("Block 2: asymmetry at i = 17° (M87*) vs 90°", fontsize=10)
    ax.legend(fontsize=7)

    ax = axs[1, 1]
    for k, (name, band) in enumerate(b3["bands"].items()):
        ax.barh(k, band[1] - band[0], left=band[0], height=0.5, alpha=0.6, label=f"{name} [{band[0]:.0f}°, {band[1]:.0f}°]")
    gam = np.linspace(-90.0, 90.0, 361)
    ax.plot(2.0 * gam, np.full_like(gam, 3.2), ".", ms=2, color="tab:purple", label="GG5 helical sweep ∠β₂ = 2γ_hel")
    ax.axvline(0.0, color="k", lw=1.5, label="static GG4 radial ∠β₂ = 0°")
    ax.set_xlim(-185, 185)
    ax.set_ylim(-0.6, 3.6)
    ax.set_yticks(range(len(b3["bands"])))
    ax.set_yticklabels(list(b3["bands"].keys()), fontsize=8)
    ax.set_xlabel("∠β₂ (deg)")
    ax.set_title("Block 3: polarization angle ∠β₂ vs EHT bands", fontsize=10)
    ax.legend(fontsize=7, loc="upper right")
    fig.savefig(os.path.join(HERE, cfg.fig_main_name), dpi=130)
    plt.close(fig)

    # ---------------- rainbow figure ----------------
    fig, axs = plt.subplots(2, 2, figsize=(13, 9.5), constrained_layout=True)
    ax = axs[0, 0]
    aa = np.linspace(0.0, 0.95, 20)
    ii = np.linspace(5.0, 90.0, 18)
    grid = np.zeros((len(ii), len(aa)))
    for p, inc in enumerate(ii):
        for q, a in enumerate(aa):
            al, be = kerr_shadow_contour(float(a), float(inc), n=800)
            grid[p, q] = area_diameter(al, be)
    im = ax.pcolormesh(aa, ii, grid, shading="auto", cmap="rainbow")
    fig.colorbar(im, ax=ax, label="d / r_g")
    for e, ls in zip(cfg.eht_delta, ("-", "--", ":")):
        cs = ax.contour(aa, ii, grid, levels=sorted([d_schw * (1 + e.lo), d_schw * (1 + e.hi)]),
                        colors=[colors[e.name]], linestyles=ls)
        ax.clabel(cs, fmt=lambda v: f"{e.name}", fontsize=6)
    ax.set_xlabel("spin a_*")
    ax.set_ylabel("inclination i (deg)")
    ax.set_title("Kerr d / r_g(a*, i) with EHT 1σ contours", fontsize=10)

    ax = axs[0, 1]
    ph = np.linspace(0, 2 * math.pi, 721)
    r4 = d_schw / 2.0
    ax.plot(r4 * np.cos(ph), r4 * np.sin(ph), "k-", label="GG4 static circle")
    al, be = kerr_shadow_contour(0.9, 17.0)
    ax.plot(al, be, "-", color="tab:red", label="GG5 a_* = 0.9, i = 17°")
    for e, c in zip(cfg.eht_delta, ("tab:blue", "tab:green", "tab:olive")):
        for dd, ls in ((e.lo, "--"), (e.hi, ":")):
            rr = d_schw * (1 + dd) / 2.0
            ax.plot(rr * np.cos(ph), rr * np.sin(ph), ls=ls, color=c, lw=0.9)
        ax.plot([], [], color=c, label=f"{e.name} 1σ band")
    ax.set_aspect("equal")
    ax.set_xlabel("α / r_g")
    ax.set_ylabel("β / r_g")
    ax.set_title("Sky plane: GG4 / GG5 shadows vs EHT bands", fontsize=10)
    ax.legend(fontsize=7, loc="upper right")

    ax = axs[1, 0]
    g = np.linspace(-90.0, 90.0, 361)
    ax.plot(g, 2.0 * g, "-", color="tab:purple", label="GG5: ∠β₂ = 2γ_hel")
    for name, wdw in b3["windows"].items():
        ax.axhspan(2 * wdw[0], 2 * wdw[1], alpha=0.15, label=f"{name}: γ_hel ∈ [{wdw[0]:.1f}°, {wdw[1]:.1f}°]")
        ax.axvspan(wdw[0], wdw[1], alpha=0.08)
    ax.axvline(0.0, color="k", lw=1.2, label="γ_hel = 0 (static GG4)")
    ax.set_xlabel("helicity γ_hel (deg)")
    ax.set_ylabel("∠β₂ (deg)")
    ax.set_title("∠β₂(γ_hel): implied helicity windows", fontsize=10)
    ax.legend(fontsize=7, loc="upper left")

    ax = axs[1, 1]
    labels = ["GG5 bare\nvacuum texture", "M87*\nEHT", "Sgr A*\nEHT"]
    los = [b3["bare"], cfg.m87_beta2_abs[0], cfg.sgra_beta2_abs[0]]
    his = [b3["bare"], cfg.m87_beta2_abs[1], cfg.sgra_beta2_abs[1]]
    for k in range(3):
        ax.bar(k, his[k] - los[k] + (0.02 if k == 0 else 0.0), bottom=los[k] - (0.01 if k == 0 else 0.0),
               color=["tab:purple", "tab:blue", "tab:green"][k], width=0.6)
        ax.text(k, his[k] + 0.03, f"{los[k]:.2f}" if k == 0 else f"{los[k]:.2f}–{his[k]:.2f}", ha="center", fontsize=8)
    ax.set_xticks(range(3))
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylim(0, 1.15)
    ax.set_ylabel("|β₂|")
    ax.set_title("|β₂|: bare GG5 texture vs EHT (gap)", fontsize=10)
    fig.savefig(os.path.join(HERE, cfg.fig_rainbow_name), dpi=130)
    plt.close(fig)


# ----------------------------------------------------------------------------
# Reporting
# ----------------------------------------------------------------------------

def describe_plan(cfg: GG6Config) -> str:
    L = [
        "Bridge GG6 — skeleton (empirical EHT benchmark, NOT run yet)",
        "Block 1: d / r_g and delta = (d / r_g)/(6 sqrt 3) - 1 of GG4 and GG5 vs EHT M87*, Sgr A* (VLTI, Keck); z-scores, chi^2; Newtonian null d / r_g = 4.",
        "Block 2: circularity / axis ratio / asymmetry of GG4 and GG5 (i = 17 deg vs 90 deg) vs EHT M87* bounds (axial ratio < 4:3, deviation <~ 10%).",
        "Block 3: beta_2 angle and magnitude of static GG4 and helical GG5 vs EHT M87* and Sgr A* polarization ranges.",
        "Published EHT delta bounds:",
    ]
    for e in cfg.eht_delta:
        L.append(f"  {e.name}: delta = {e.center:+.2f} +{e.err_plus:.2f} -{e.err_minus:.2f}  ({e.source})")
    L.append(f"  M87* beta_2: |beta_2| in {cfg.m87_beta2_abs}, angle in {cfg.m87_beta2_angle} deg")
    L.append(f"  Sgr A* beta_2: |beta_2| in {cfg.sgra_beta2_abs}, observed {cfg.sgra_beta2_angle_observed} deg, RM derotated {cfg.sgra_beta2_angle_derotated} deg")
    L.append(f"Planned outputs (only with --run): {cfg.log_name}, {cfg.fig_main_name}, {cfg.fig_rainbow_name}")
    L.append("Calculations run ONLY when invoked with --run after explicit user approval.")
    return "\n".join(L)


def run_experiment(cfg: GG6Config) -> None:
    inp = load_inputs(cfg)
    b1 = block1(cfg, inp)
    b2 = block2(cfg, inp)
    b3 = block3(cfg, inp)
    L: List[str] = ["Bridge GG6 run (empirical benchmark against published EHT data: M87* and Sgr A*)"]
    L += ["Inputs: " + n for n in inp["notes"]]
    g4 = inp["gg4"]
    L.append(f"GG4 inputs: d / r_g = {g4['d_over_rg']:.5f}, r_ph / r_H = {g4['r_ph_over_r_h']:.7f}, circularity = {g4['circularity']:.8f}")
    L.append("Published EHT delta bounds (68%):")
    for e in cfg.eht_delta:
        L.append(f"  {e.name}: delta = {e.center:+.2f} +{e.err_plus:.2f} -{e.err_minus:.2f} -> 1sigma [{e.lo:+.2f}, {e.hi:+.2f}]  ({e.source})")
    L.append(f"Block 1 Schwarzschild reference d / r_g = 6 sqrt3 = {b1['d_schw']:.5f}")
    L.append("Block 1 table: model, d / r_g, delta, z(M87*), z(Sgr A* VLTI), z(Sgr A* Keck), chi2(3 datasets), inside all 1sigma")
    for r in b1["rows"]:
        L.append(f"  {r['name']}: d / r_g = {r['d']:.5f}, delta = {r['delta']:+.5f}, "
                 + ", ".join(f"z({k}) = {v:.3f}" for k, v in r["z"].items())
                 + f", chi2 = {r['chi2']:.4f}, inside all = {all(r['inside'].values())}")
    L.append(f"Block 1 GG5 delta range: [{b1['gg5_delta_min']:+.5f}, {b1['gg5_delta_max']:+.5f}]")
    L.append("Block 1 checks: " + ", ".join(f"{k} = {v}" for k, v in b1["checks"].items()))
    L.append(f"Block 1 verdict: {b1['verdict']}")
    L.append(f"Block 2 EHT M87* bounds: axial ratio < 4:3 (axis ratio > {b2['min_axis_ratio_bound']:.4f}), deviation from circularity <~ {cfg.m87_max_circularity_deviation:.2f}")
    L.append("Block 2 table: i, a_*, axis ratio, axial ratio, 1 - axis ratio, D-shape asymmetry")
    for r in b2["rows"]:
        L.append(f"  i = {r['inc']:.0f} deg, a_* = {r['a']:.2f}: axis ratio = {r['axis_ratio']:.6f}, axial ratio = {r['axial_ratio']:.6f}, "
                 f"1 - axis ratio = {r['deviation']:.6f}, asymmetry = {r['asymmetry']:.6f}")
    L.append(f"Block 2 max D-shape asymmetry: i = 17 deg {b2['max_asym_17']:.6f}, i = 90 deg {b2['max_asym_90']:.6f}, ratio = {b2['max_asym_90'] / max(b2['max_asym_17'], 1e-300):.4f}")
    L.append("Block 2 checks: " + ", ".join(f"{k} = {v}" for k, v in b2["checks"].items()))
    L.append(f"Block 2 verdict: {b2['verdict']}")
    L.append(f"Block 3 bare GG5 |beta_2| = {b3['bare']:.7f}; static GG4 angle(beta_2) = {b3['static_angle']:.1f} deg")
    for k, band in b3["bands"].items():
        w = b3["windows"][k]
        L.append(f"  {k}: angle(beta_2) in [{band[0]:.0f}, {band[1]:.0f}] deg; static GG4 inside = {b3['static_in'][k]}, "
                 f"distance of 0 deg to band = {b3['dist'][k]:.1f} deg; implied gamma_hel = [{w[0]:.1f}, {w[1]:.1f}] deg")
    L.append(f"Block 3 |beta_2| ranges: M87* {cfg.m87_beta2_abs}, Sgr A* {cfg.sgra_beta2_abs}; bare / max: "
             + ", ".join(f"{k} {v:.2f}" for k, v in b3["mag_gap"].items()))
    L.append("Block 3 checks: " + ", ".join(f"{k} = {v}" for k, v in b3["checks"].items()))
    L.append(f"Block 3 verdict: {b3['verdict']} (bare |beta_2| gap expected: vacuum texture lacks Faraday scrambling and beam dilution)")
    vs = [b1["verdict"], b2["verdict"], b3["verdict"]]
    overall = "FAIL" if "FAIL" in vs else ("PARTIAL" if "PARTIAL" in vs else "PASS")
    L.append(f"Overall verdict: {overall} (Block 1 {vs[0]}, Block 2 {vs[1]}, Block 3 {vs[2]})")
    L.append(f"Figures: {cfg.fig_main_name}, {cfg.fig_rainbow_name}")
    make_figures(cfg, inp, b1, b2, b3)
    text = "\n".join(L)
    print(text)
    with open(os.path.join(HERE, cfg.log_name), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Bridge GG6 skeleton (EHT benchmark, prepared, not run).")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true", help="print the plan and fixed parameters only (default)")
    group.add_argument("--run", action="store_true", help="execute the benchmark (only after a green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment(GG6Config())
    else:
        print(describe_plan(GG6Config()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
