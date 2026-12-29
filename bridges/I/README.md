# I/ — Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics

Bridge pages:
- [Bridge I (hub)](bridge_i_page.md)
- [Bridge I1: Berry Braiding and Direct Level-4 KMS Test](I1/bridge_i1_page.md)
- [Bridge I2: 2D Lattice of Defects](I2/bridge_i2_page.md)
- [Bridge I3: KMS Dynamics](I3/bridge_i3_page.md)
- [Bridge I4: Landau Levels from Vacuum Symmetry Breaking](I4/bridge_i4_page.md)

Results (zero free parameters):
- **I1**: 4 unit defects in 2D give non-Abelian rank-2 Wilczek–Zee Berry matrices (‖[U₁, U₂]‖_F = 1.414214); at ν = 1/4 — exact 4-fold U(1)₄ degeneracy (d_gs = 4), W₁W₂ = (−i)W₂W₁.
- **I2**: periodic 2D vortex lattice 4 × 4: winding +1 at all 16 cores, 2D diffraction; non-Abelian braiding and level 4 are preserved on the square and deformed lattices.
- **I3**: KMS dynamics: the KMS boundary condition in equilibrium holds down to 3.576 × 10⁻¹⁸; Z_conf = 4, S = ln 4 are preserved under slow driving; 2D rainbow: 16/16 vortices with winding +1.
- **I4**: chiral TBG at α₁ = 0.58566356: W₀ = 5.777 × 10⁻⁸, Δ₀ = 0.547143, C = +1.000000 at B_ext = 0 — a zero Landau level exists; there is no full ladder of Landau levels (n ≥ 1) (honest negative result).
- **II**: hypothesis, not run, no scripts or diagrams.

Dependencies within the folder: I2 imports I1; I3 imports I1 and I2; I4 imports I1, I2, and I3 — all lie locally here. Only the `sys.path` line was changed (to the directory of this file).

The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the corresponding bridge pages). Output paths inside the scripts are resolved relative to the folder of the script itself, so logs and figures are written next to the script; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files (in this folder)
- `bridge_i_page.md` — page text

## Subfolders

- [`I1/`](I1/) — Bridge I1: Berry Braiding and Direct Level-4 KMS Test.
- [`I2/`](I2/) — Bridge I2: 2D Lattice of Defects.
- [`I3/`](I3/) — Bridge I3: KMS Dynamics.
- [`I4/`](I4/) — Bridge I4: Landau Levels from Vacuum Symmetry Breaking (+I4 Analysis).
- [`II/`](II/) — Bridge II: Emergent Landau Levels from Vacuum Symmetry Breaking (hypothesis page).

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
