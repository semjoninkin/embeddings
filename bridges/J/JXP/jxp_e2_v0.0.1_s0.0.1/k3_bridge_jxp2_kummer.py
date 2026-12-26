#!/usr/bin/env python3
"""Bridge jxp_e2 (v0.0.1, s0.0.1): Kummer surface T^4/Z_2 (16 conical nodes on coupled 2D x 2D tori).

Targets the JXY2 asymmetry between the gapped nu = +1 state and the ungapped nu = +3 state.

Status: STUB / NOT YET RUN. Scaffolding only; no numerical calculation is implemented
or executed. The numerical entry point (--run) is locked until an explicit user green light.

Specification: bridge_jxp2_page.md (same folder).

Usage (from the repository root):
    python3 bridges/J/JXP/jxp_e2_v0.0.1_s0.0.1/k3_bridge_jxp2_kummer.py              # dry check (default)
    python3 bridges/J/JXP/jxp_e2_v0.0.1_s0.0.1/k3_bridge_jxp2_kummer.py --dry-check  # dry check
    python3 bridges/J/JXP/jxp_e2_v0.0.1_s0.0.1/k3_bridge_jxp2_kummer.py --run        # locked stub
"""

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------------------
# Fixed inputs (taken verbatim from JXY1 / JXY2; zero fitting parameters, B_ext = 0)
# --------------------------------------------------------------------------------------
B_EXT_T = 0.0
KAPPA_REAL = 0.75
THETA_BENCH_DEG = 1.07647
DELTA_HBN_MEV = 15.0
EPS_R_BENCH = 10.0
EPS_R_SCAN = (4.0, 6.0, 8.0, 10.0, 12.0, 15.0)
DELTA_HBN_SCAN_MEV = (5.0, 10.0, 15.0, 20.0, 25.0)
N_GRID_HF = 6                 # JXY2 Hartree-Fock mesh 6x6
N_SHELL = 6
FILLINGS = (+1, +3)

# Recorded JXY2 outcomes (reference values, not recomputed here):
JXY2_NU1 = "gapped spin-valley-polarized insulator, E_gap = 19.098 meV, C_total = +1, sigma_xy = +1.000 e^2/h"
JXY2_NU3 = "no uniform-filling gapped state, 0/30 points of the (eps_r, Delta_hBN) map"

TRIM_LABELS = ("Gamma", "M_1", "M_2", "M_3")
TRIM_FRACTIONAL = {
    "Gamma": (0.0, 0.0),
    "M_1": (0.5, 0.0),
    "M_2": (0.0, 0.5),
    "M_3": (0.5, 0.5),
}

HELPER_MODULES = (
    "k3_bridge_i1_defect_configuration.py",
    "k3_bridge_jx1_real_graphene.py",
    "k3_bridge_jxy1_topological_insulator.py",
    "k3_bridge_jxy2_spin_valley_qahe.py",
)

PLANNED_OBSERVABLES = (
    "4D Berry curvature / second Chern character density ch_2 on T^2_K x T^2_K' (definition fixed before the run)",
    "localization of ch_2 at the 16 Kummer fixed points versus the rest of T^4",
    "orbit weights of ch_2 under the residual symmetry group at nu = +1 and at nu = +3",
    "orbit symmetry breaking between the gapped nu = +1 state and the ungapped nu = +3 state",
)


def kummer_fixed_points():
    """The 16 fixed points of simultaneous inversion on T^2 x T^2: all pairs of TRIM points.

    Pure combinatorics (labels only); no numerical calculation.
    """
    return [(a, b) for a in TRIM_LABELS for b in TRIM_LABELS]


def orbit_decomposition():
    """Orbits of the 16 nodes under independent C_3 rotations of the two factors.

    C_3 fixes Gamma and cycles M_1, M_2, M_3 in each factor. Orbit sizes are listed by labels.
    """
    orbits = {
        "(Gamma, Gamma)": [("Gamma", "Gamma")],
        "(Gamma, M_j)": [("Gamma", m) for m in TRIM_LABELS[1:]],
        "(M_i, Gamma)": [(m, "Gamma") for m in TRIM_LABELS[1:]],
        "(M_i, M_j), i = j": [(m, m) for m in TRIM_LABELS[1:]],
        "(M_i, M_j), i != j": [(a, b) for a in TRIM_LABELS[1:] for b in TRIM_LABELS[1:] if a != b],
    }
    return orbits


def dry_check():
    """Print fixed inputs, the 16 Kummer nodes, the orbit decomposition and planned observables."""
    print("Bridge jxp_e2 (v0.0.1, s0.0.1): Kummer surface T^4/Z_2 = (T^2 x T^2)/Z_2, 16 conical nodes")
    print("Status: STUB / NOT YET RUN. Dry check only; no numerical calculation is performed.")
    print()
    print("Fixed inputs (zero fitting parameters):")
    print(f"  B_ext = {B_EXT_T} T, kappa = {KAPPA_REAL}, theta_1 = {THETA_BENCH_DEG} deg")
    print(f"  Delta_hBN = {DELTA_HBN_MEV} meV, eps_r = {EPS_R_BENCH}, N_shell = {N_SHELL}, HF mesh {N_GRID_HF}x{N_GRID_HF}")
    print(f"  eps_r scan = {EPS_R_SCAN}, Delta_hBN scan = {DELTA_HBN_SCAN_MEV} meV")
    print(f"  fillings = {FILLINGS}")
    print(f"  JXY2 reference, nu = +1: {JXY2_NU1}")
    print(f"  JXY2 reference, nu = +3: {JXY2_NU3}")
    print()
    nodes = kummer_fixed_points()
    print(f"Kummer fixed points (first factor, second factor), count = {len(nodes)}:")
    for n, (a, b) in enumerate(nodes, 1):
        fa, fb = TRIM_FRACTIONAL[a], TRIM_FRACTIONAL[b]
        print(f"  {n:2d}. ({a}, {b})  fractional = ({fa[0]}, {fa[1]}; {fb[0]}, {fb[1]})")
    print()
    print("Orbit decomposition under C_3 x C_3 (labels only):")
    total = 0
    for name, members in orbit_decomposition().items():
        total += len(members)
        listed = ", ".join(f"({a}, {b})" for a, b in members)
        print(f"  {name}: size {len(members)}: {listed}")
    print(f"  total nodes in orbits: {total}")
    print()
    print("Planned observables:")
    for i, obs in enumerate(PLANNED_OBSERVABLES, 1):
        print(f"  {i}. {obs}")
    print()
    print("Local helper modules (copied from ../../JXY/JXY2/, not imported in dry check):")
    for mod in HELPER_MODULES:
        state = "present" if os.path.isfile(os.path.join(HERE, mod)) else "MISSING"
        print(f"  {mod}: {state}")
    print()
    print("Numerical run: locked until an explicit user green light (--run raises NotImplementedError).")
    return 0


def run_experiment():
    """Numerical entry point. Intentionally not implemented: awaiting explicit user green light."""
    raise NotImplementedError(
        "Bridge jxp_e2 (v0.0.1, s0.0.1) numerical run is a stub and awaits an explicit user green light. "
        "No calculation has been performed."
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Bridge jxp_e2 (v0.0.1, s0.0.1, stub): Kummer surface T^4/Z_2 test on JXY1 / JXY2. "
            "Default action is --dry-check, which prints the specification and exits 0."
        )
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true",
                       help="print the 16 Kummer fixed points, orbit decomposition and planned observables (default)")
    group.add_argument("--run", action="store_true",
                       help="numerical run (locked stub: raises NotImplementedError until green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment()
        return 0
    return dry_check()


if __name__ == "__main__":
    sys.exit(main())
