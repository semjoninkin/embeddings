#!/usr/bin/env python3
"""
Bridge jxp_e4 (v0.0.1, s0.0.1, stub): Phase-Space Kummer Orbifold (T^2_real x T^2_BZ) / Z_2.

Zero fitting parameters, B_ext = 0.
Status: Stub / Not yet run. `--run` is locked until an explicit user green light.
"""

import argparse
import sys

REAL_FIXED_POINTS = [
    ("AA", (0.0, 0.0)),
    ("SP1", (0.5, 0.0)),
    ("SP2", (0.0, 0.5)),
    ("SP3", (0.5, 0.5)),
]

BZ_FIXED_POINTS = [
    ("Gamma", (0.0, 0.0)),
    ("M1", (0.5, 0.0)),
    ("M2", (0.0, 0.5)),
    ("M3", (0.5, 0.5)),
]

FIXED_INPUTS = {
    "chiral_magic_angles_J1": (0.5856635584, 2.2211821738, 3.7514055591),
    "realistic_kappa_JX1": 0.75,
    "realistic_theta1_deg_JX1": 1.07647,
    "delta_hbn_meV_JXY1": (0.0, 15.0),
    "B_ext": 0.0,
}


def build_kummer_phase_space_nodes():
    nodes = []
    for r_name, r_frac in REAL_FIXED_POINTS:
        for k_name, k_frac in BZ_FIXED_POINTS:
            nodes.append((r_name, k_name, r_frac + k_frac))
    return nodes


def dry_check() -> int:
    nodes = build_kummer_phase_space_nodes()
    print("Bridge jxp_e4 (v0.0.1, s0.0.1) — Phase-Space Kummer Orbifold (T^2_real x T^2_BZ) / Z_2 [DRY-CHECK]")
    print("Status: Stub / Not yet run (no numerical calculation executed).")
    print("Fixed inputs (zero fitting, B_ext = 0):")
    for k, v in FIXED_INPUTS.items():
        print(f"  - {k}: {v}")
    print(f"Phase-space Kummer fixed points: {len(nodes)} nodes (4 real x 4 BZ)")
    for r_name, k_name, coords in nodes:
        print(f"  - ({r_name:3s}, {k_name:5s})  frac={coords}")
    print("C_3 x C_3 orbit decomposition: 1 + 3 + 3 + 3 + 6 = 16")
    print("Coordinate caveat: C_2 momentum inversion is about Gamma_m (k -> 2*Gamma_m - k), not K_m.")
    print("Planned observables:")
    print("  1. Joint phase-space flat-band weight |psi_k(r)|^2 at the 16 Kummer nodes.")
    print("  2. Mixed real-momentum curvature / phase-space Berry density (frozen before --run).")
    print("  3. Comparison of Delta_hBN = 0 vs 15 meV and cross-check with jxp_e2 (v0.0.1, s0.0.1) (two-valley Kummer).")
    print("DRY-CHECK OK (no calculations run).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Bridge jxp_e4 (v0.0.1, s0.0.1) stub: Phase-space Kummer orbifold (T^2_real x T^2_BZ) / Z_2."
    )
    parser.add_argument(
        "--dry-check",
        action="store_true",
        help="Print fixed inputs, 16 phase-space Kummer nodes, and planned observables without running.",
    )
    parser.add_argument(
        "--run",
        action="store_true",
        help="Run numerical calculation (LOCKED until explicit user green light).",
    )
    args = parser.parse_args()
    if args.run:
        raise NotImplementedError(
            "Bridge jxp_e4 (v0.0.1, s0.0.1) numerical run is locked until explicit user green light."
        )
    return dry_check()


if __name__ == "__main__":
    sys.exit(main())
