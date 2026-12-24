# [044] Bridge GG1: 3D Chiral Bobber in \{7, 3, 3\} Honeycomb — 2D Vortex Projection and Multi-Defect Non-Abelian Monodromy

**Status:** Reserved, not run yet (script skeleton prepared in GitHub; no calculations have been run).<br>**Format:** clean Unicode, no LaTeX.<br>**Parent hypothesis:** [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, \{7, 3, 3\} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**Chiral bobber reference:** Zhao–Yan–Dong, `arXiv:2607.04266`.<br>**Russian Notion page:** [[044] Bridge GG1](https://app.notion.com/p/44090e851bce816ab2f0d2dbadcee19c)

---

## 1. Place of Bridge GG1 and statement of the hypothesis

`Bridge GG1` is the first numerical experiment inside the `Bridge GG` branch. The parent page `Bridge GG` is a thesis bridge without scripts: `Bridge G3` showed that a single non-interacting 2D layer gives a strictly Abelian rank-1 `U(1)` holonomy, and `Bridge GG` proposes to look for non-Abelian monodromy in the 3D bulk — in the chiral bobber inside the three-dimensional hyperbolic honeycomb `{7, 3, 3}` and in configurations of several defects.

**Hypothesis GG1.** A minimal model on a finite patch of the `{7, 3, 3}` honeycomb reproduces a single 3D chiral bobber with an internal Bloch point; its 2D projection gives an ordinary vortex with winding `W = +1` (`360°`) and strictly Abelian `U(1)` holonomy; and a configuration of 2–3 such defects in a common 3D patch may generate non-Abelian monodromy `‖[U_1, U_2]‖_F > 0` and a KMS state `ρ(β) = exp(−β H) / Z` emerging from the defect-defect interaction.

All parameters are fixed geometric or minimal-model definitions, **with zero parameter fitting**. Any outcome, including a null (Abelian) result, is recorded honestly.

---

## 2. Block 1 — finite patch of the `{7, 3, 3}` honeycomb in the Poincaré ball

- Model: the Poincaré ball `B³ = { x ∈ ℝ³ : ‖x‖ < 1 }` with hyperbolic distance `d(u, v) = arcosh(1 + 2‖u − v‖² / ((1 − ‖u‖²)(1 − ‖v‖²)))`.
- Combinatorics of `{7, 3, 3}`: faces are regular heptagons; 3 heptagons of a cell meet at each face vertex; 3 cells meet around each edge; the vertex figure is the tetrahedron `{3, 3}`, so every vertex has degree 4.
- Construction: the Coxeter reflection group `[7, 3, 3]` with mirrors `M_0 … M_3` and exponents `7, 3, 3`; vertices are the orbit of the point fixed by `M_1, M_2, M_3`; edges join vertices related by the generator `M_0`; facial 7-cycles are orbits of the dihedral subgroup `⟨M_0, M_1⟩`.
- The geometric constants are fixed by the Schläfli symbol: interior face angle `2π / 3`, cell dihedral angle `2π / 3`; the edge length `ℓ` follows from the hyperbolic relations of `{7, 3, 3}` and is checked (not fitted).
- The patch is finite: `N_shell` shells in graph distance from the central vertex; `N_shell` is a size-truncation parameter, not a fitting parameter of the model; convergence of observables in `N_shell` is checked.
- Block diagnostics: number of vertices, edges and faces; fraction of degree-4 vertices; fraction of closed 7-cycles; spread of hyperbolic edge lengths (must be ≈ 0).

## 3. Block 2 — single 3D chiral bobber and the null control of the 2D projection

- Unit-vector field `n(x) ∈ S²` on the patch: bobber axis along `z`, Bloch point on the axis at `z = z_BP`; below `z_BP` each slice carries a skyrmion tube, above `z_BP` the magnetization is uniform (the bobber as a skyrmion tube terminated by a Bloch point, Zhao–Yan–Dong, `arXiv:2607.04266`). `z_BP` is set geometrically — the middle of the patch along the axis — without fitting.
- **Bloch-point charge:** `Q_BP = (1 / 4π) ∮ n · (∂_u n × ∂_v n) du dv` over a small sphere around `z_BP` (Berg–Lüscher triangulation). Expectation: `Q_BP = ±1` (the sign is set by the chirality).
- **Layer-resolved skyrmion number:** `Q_sk(z)` in slices `z = const`. Expectation: `Q_sk(z) = ±1` on one side of `z_BP` and `Q_sk(z) = 0` on the other, with a jump at `z_BP`.
- **Null control of the 2D projection:** the projection (averaging of the in-plane direction, or a reduction that loses the `z` coordinate and the Bloch point) must collapse into an ordinary 2D vortex: phase winding `W = (1 / 2π) ∮ ∇φ · dl = +1` (`360°`), and the Berry holonomy along a loop around the axis must be strictly Abelian `U(1)`, i.e. a rank-1 phase `exp(iγ)`, as for the single defect in `Bridge G3`.
- Additional control: a field without a Bloch point (uniform tube), for which `Q_BP = 0`, separating the bobber from an ordinary skyrmion tube.

## 4. Block 3 — 2 and 3 defects, holonomy and the non-Abelian test

- Configurations: a single bobber (control), 2 bobbers and 3 bobbers, placed at vertices of one `{7, 3, 3}` patch at fixed geometric distances (neighbouring vertices / a fixed number of edges), without fitting the positions.
- Minimal spin-coupled tight-binding Hamiltonian on the patch graph: hopping `t = 1` along edges (energy unit) and a local coupling of the spin to the defect texture `J n_a(x) · σ` with `J = 1`; the defect-defect interaction enters only through the combined texture `n_a(x)` of the configuration.
- `SU(2)` connection: for loops `C` in parameter space (moving one defect around another, exchanging defects), the holonomy matrices / Wilson loops `U_1`, `U_2` are computed in the degenerate subspace (parallel transport of eigenstates along the loop, product of overlaps with polar correction).
- **Direct non-Abelian test:** `‖[U_1, U_2]‖_F = ‖U_1 U_2 − U_2 U_1‖_F`, where `‖A‖_F = √(Σ_ij |A_ij|²)`. Three cases are compared: 1 defect, 2 defects, 3 defects.
- **Emergent KMS state:** `ρ(β) = exp(−β H) / Z`, `Z = Tr exp(−β H)`, for the Hamiltonian of the interacting configuration; diagnostics — the difference between `ρ(β)` of the multi-defect system and the tensor product of the states of non-interacting single defects (e.g. mutual information / relative entropy) and a check of the KMS condition. The set of `β` is a fixed geometric grid, without fitting.
- Control: with the defect coupling switched off (each defect in its own decoupled copy), the result must return to the Abelian `U(1)` picture.

## 5. Block 4 — honest criteria and planned figures

**Confirmation criteria:**
- Block 1: the `{7, 3, 3}` patch is built — interior vertices have degree 4, faces are closed heptagons, edge lengths agree within numerical tolerance.
- Block 2: `|Q_BP| = 1` (within tolerance), `Q_sk(z)` jumps from `±1` to `0` on crossing `z_BP`; the 2D projection gives `W = +1` and Abelian `U(1)` holonomy.
- Block 3: `‖[U_1, U_2]‖_F` for 1 defect ≈ 0 (control), while for 2–3 defects it is significantly above zero and stable in `N_shell`; the KMS state of the multi-defect configuration does not factorize into the states of single defects.

**Falsification criteria (honest null outcome):**
- If `‖[U_1, U_2]‖_F ≈ 0` also for 2–3 defects, the result is recorded as **Abelian / null**: the multi-defect configuration in this minimal model does not generate non-Abelian monodromy, and the `Bridge GG` thesis on the primacy of non-Abelianness in 3D is not confirmed in this setup.
- If the 2D projection does not give `W = +1` or gives a non-Abelian holonomy, the null control of the projection fails, and the interpretation of the bobber as a 3D continuation of the unit vortex is reconsidered.
- If `|Q_BP| ≠ 1` or there is no jump in `Q_sk(z)`, the constructed field is not a bobber.
- No parameters are changed in order to obtain a desired result.

**Planned figures (only after a green light to run):**
- Main four-panel `bridge_gg1_bobber_3d.png`: (a) `{7, 3, 3}` patch in the Poincaré ball; (b) 3D bobber field with the Bloch point; (c) `Q_sk(z)` and `Q_BP` together with the winding of the 2D projection; (d) `‖[U_1, U_2]‖_F` for 1, 2 and 3 defects and the `ρ(β)` diagnostic.
- Diagnostic four-panel `bridge_gg1_rainbow.png`: 2D/3D "rainbow" of the direction `n` (hue — azimuth `φ`, brightness — `n_z`) in slices around the Bloch point and in the 2D projection.

---

## 6. Files in GitHub (`semjoninkin/massgap`, `G/GG/GG1/`)

- Script (skeleton): [k3_bridge_gg1_bobber_3d.py](./k3_bridge_gg1_bobber_3d.py)
- Folder README: [README.md](./README.md)
- Only the syntax (`py_compile`) and the module import have been checked; no calculations have been run. A run happens only after a green light.

---

## 7. Related pages

- [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, \{7, 3, 3\} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)
- [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G3/bridge_g3_page.md)
- [Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](../../G2/bridge_g2_page.md)
- [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../../F/F2/bridge_f2_page.md)
- [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../../../I/bridge_i_page.md)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS (Notion)](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[044] Bridge GG1 (Notion, Russian)](https://app.notion.com/p/44090e851bce816ab2f0d2dbadcee19c)
