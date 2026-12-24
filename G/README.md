# G/ — Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure

Notion:
- [\[044\] Bridge G (hub)](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)
- [\[044\] Bridge G3: Direct Hamiltonian Monodromy](https://app.notion.com/p/43f90e851bce8189a328d806801abbad)

Results (zero free parameters, apart from the physical twist angle θ):
- **G1** (`k3_bridge_g_twisted_bilayer.py`, Experiment 20): first magic angle α₁ = 0.58566356 (θ₁ = 1.06326°), flat band max E₀(k) = 2.968 × 10⁻⁸; winding of ψ₂ around AB = +1; KMS entropy of the flat band = ln 2.
- **G2** (`k3_bridge_g2_edge_theta3.py`, Experiment 23): the edge KMS partition function coincides with the even vacuum character (max. error 3.238 × 10⁻¹⁶); correlation at the boundary +0.993745.
- **G3** (`k3_bridge_g3_monodromy_hamiltonian.py`, Experiment 24): C = +1 and the unit AB defect +1 are confirmed; honest negative result: a single H_TBG gives an Abelian rank-1 holonomy — without additional structure there is no non-Abelian B₂₄ and no 4-fold U(1)₄ splitting.
- **GG**: a thesis bridge, untested working hypotheses (3D bulk, chiral bobber, {7, 3, 3} honeycomb); no scripts or diagrams.

The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the Notion pages). Output paths inside the scripts still point to `/workspace/galois_k3`; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files (in this folder)
- `bridge_g_page.md` — Notion page text

## Subfolders

- [`G1/`](G1/) — Bridge G1: Twisted Bilayer Hexagonal Lattice (+G1 Analysis).
- [`G2/`](G2/) — Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer.
- [`G3/`](G3/) — Bridge G3: Direct Hamiltonian Monodromy.
- [`GG/`](GG/) — Bridge GG: 3D Bulk Defect Geometry (hypothesis page).

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
