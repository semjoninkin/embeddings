#!/usr/bin/env python3
"""Bridge JXP1: 2D Pillowcase T^2/Z_2 (C_2 orbifold, 4 TRIM conical points) on J1 / JX1 / JXY1.

Status: STUB / NOT YET RUN. Scaffolding only; no numerical calculation is implemented
or executed. The numerical entry point (--run) is locked until an explicit user green light.

Specification: bridge_jxp1_page.md (same folder).

Usage (from the repository root):
    python3 bridges/J/JXP/JXP1/k3_bridge_jxp1_pillowcase.py              # dry check (default)
    python3 bridges/J/JXP/JXP1/k3_bridge_jxp1_pillowcase.py --dry-check  # dry check
    python3 bridges/J/JXP/JXP1/k3_bridge_jxp1_pillowcase.py --run        # locked stub
"""

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------------------
# Fixed inputs (taken verbatim from J1 / JX1 / JXY1; zero fitting parameters, B_ext = 0)
# --------------------------------------------------------------------------------------
B_EXT_T = 0.0
A_GRAPHENE_ANG = 2.46
HVF_EV_ANG = 5.944
W1_MEV = 110.0

CHIRAL_MAGIC_ALPHAS = (0.5856635584, 2.2211821738, 3.7514055591)   # J1: alpha_1, alpha_2, alpha_3
CHIRAL_MAGIC_THETAS_DEG = (1.06326, 0.28035, 0.16599)              # J1: theta_1, theta_2, theta_3
KAPPA_CHIRAL = 0.0                                                 # J1 chiral limit w_0 / w_1 = 0
KAPPA_REAL = 0.75                                                  # JX1 realistic ratio
THETA_JX1_DEG = 1.07647                                            # JX1 / JXY1 benchmark angle
DELTA_HBN_MEV = 15.0                                               # JXY1 one-sided hBN benchmark

# The four TRIM points of the moire BZ, in fractional coordinates (s, t) with
# k = Gamma_m + s * B1 + t * B2. They are the fixed points of C_2 inversion about Gamma_m.
TRIM_POINTS = (
    ("Gamma", (0.0, 0.0)),
    ("M_1", (0.5, 0.0)),
    ("M_2", (0.0, 0.5)),
    ("M_3", (0.5, 0.5)),
)

# Coordinate caveat: in the local helper modules the momentum origin is the layer-1 Dirac
# point K_m, and Gamma_m = -(B1 + B2) / 3. Inversion must therefore be taken about Gamma_m,
# i.e. k -> 2 * Gamma_m - k, not about the coordinate origin.
COORDINATE_CAVEAT = (
    "helper modules use the origin K_m (layer-1 Dirac point), Gamma_m = -(B1 + B2)/3; "
    "C_2 inversion is about Gamma_m: k -> 2*Gamma_m - k"
)

PLANNED_OBSERVABLES = (
    "Berry curvature Omega(k) of the isolated flat bands and its localization around the 4 TRIM points",
    "C_2 inversion eigenvalues (parities) xi_i in {+1, -1} at Gamma, M_1, M_2, M_3",
    "Fu-Kane-type parity product prod_i xi_i (only where C_2 is a symmetry of the Hamiltonian)",
    "spin-structure Arf invariant Arf(q) in Z_2 built from the TRIM parity data",
    "mesh convergence of the above on 24x24 and 36x36 BZ grids (same grids as JXY1)",
)

HELPER_MODULES = (
    "k3_bridge_i1_defect_configuration.py",
    "k3_bridge_jx1_real_graphene.py",
    "k3_bridge_jxy1_topological_insulator.py",
)


def dry_check():
    """Print the fixed inputs, the 4 TRIM points and the planned observables. No calculation."""
    print("Bridge JXP1: 2D Pillowcase T^2/Z_2 (C_2 orbifold, 4 TRIM conical points)")
    print("Status: STUB / NOT YET RUN. Dry check only; no numerical calculation is performed.")
    print()
    print("Fixed inputs (zero fitting parameters):")
    print(f"  B_ext = {B_EXT_T} T")
    print(f"  a_0 = {A_GRAPHENE_ANG} A, hbar*v_F = {HVF_EV_ANG} eV*A, w_1 = {W1_MEV} meV")
    print(f"  J1 chiral magic couplings alpha_1, alpha_2, alpha_3 = {CHIRAL_MAGIC_ALPHAS}")
    print(f"  J1 chiral magic angles theta_1, theta_2, theta_3 = {CHIRAL_MAGIC_THETAS_DEG} deg")
    print(f"  J1 chiral limit kappa = {KAPPA_CHIRAL}")
    print(f"  JX1 / JXY1 realistic benchmark: kappa = {KAPPA_REAL}, theta_1 = {THETA_JX1_DEG} deg")
    print(f"  JXY1 one-sided hBN benchmark: Delta_hBN = {DELTA_HBN_MEV} meV")
    print()
    print("Pillowcase T^2/Z_2: 4 TRIM fixed points of C_2 inversion, fractional (s, t) from Gamma_m:")
    for name, (s, t) in TRIM_POINTS:
        print(f"  {name:<6s} (s, t) = ({s}, {t})")
    print(f"  coordinate caveat: {COORDINATE_CAVEAT}")
    print()
    print("Planned observables:")
    for i, obs in enumerate(PLANNED_OBSERVABLES, 1):
        print(f"  {i}. {obs}")
    print()
    print("Local helper modules (copied from ../../JXY/JXY1/, not imported in dry check):")
    for mod in HELPER_MODULES:
        state = "present" if os.path.isfile(os.path.join(HERE, mod)) else "MISSING"
        print(f"  {mod}: {state}")
    print()
    print("Numerical run: locked until an explicit user green light (--run raises NotImplementedError).")
    return 0


def run_experiment():
    """Numerical entry point. Intentionally not implemented: awaiting explicit user green light."""
    raise NotImplementedError(
        "Bridge JXP1 numerical run is a stub and awaits an explicit user green light. "
        "No calculation has been performed."
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Bridge JXP1 (stub): 2D Pillowcase T^2/Z_2 test on J1 / JX1 / JXY1. "
            "Default action is --dry-check, which prints the specification and exits 0."
        )
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-check", action="store_true",
                       help="print fixed inputs, the 4 TRIM points and planned observables (default)")
    group.add_argument("--run", action="store_true",
                       help="numerical run (locked stub: raises NotImplementedError until green light)")
    args = parser.parse_args(argv)
    if args.run:
        run_experiment()
        return 0
    return dry_check()


if __name__ == "__main__":
    sys.exit(main())
