# [044] Bridge GG1: 3D Chiral Bobber in \{7, 3, 3\} Honeycomb — 2D Vortex Projection and Multi-Defect Non-Abelian Monodromy

**Status:** Run completed (exit code 0). Verdict: partial / null — the single bobber (`Q_BP = −0.999910`, `Q_sk(z)` jump `−1 → 0`) and the 2D projection (`W = +1`, Abelian `U(1)`) pass, but the `{7, 3, 3}` patch was not built correctly (5 vertices, 2 edges, 1 face), the 3-defect case was not computed, and `‖[U_1, U_2]‖_F ≈ 10⁻¹⁶` for 1 and 2 defects (Abelian / null). See section 8.<br>**Format:** clean Unicode, no LaTeX.<br>**Parent hypothesis:** [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, \{7, 3, 3\} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**Chiral bobber reference:** Zhao–Yan–Dong, `arXiv:2607.04266`.<br>**Russian Notion page:** [[044] Bridge GG1](https://app.notion.com/p/44090e851bce816ab2f0d2dbadcee19c)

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

## 6. Files in GitHub (`semjoninkin/embeddings`, `G/GG/GG1_PARTIAL/`)

- Script: [k3_bridge_gg1_bobber_3d.py](./k3_bridge_gg1_bobber_3d.py)
- Run log: [bridge_gg1_run.txt](./bridge_gg1_run.txt)
- Main figure: [bridge_gg1_bobber_3d.png](./bridge_gg1_bobber_3d.png)
- Rainbow diagnostic: [bridge_gg1_rainbow.png](./bridge_gg1_rainbow.png)
- Folder README: [README.md](./README.md)

---

## 8. Run results (honest summary)

Sources: [bridge_gg1_run.txt](./bridge_gg1_run.txt), [k3_bridge_gg1_bobber_3d.py](./k3_bridge_gg1_bobber_3d.py).

![Bridge GG1 main four-panel figure](./bridge_gg1_bobber_3d.png)

![Bridge GG1 rainbow diagnostic](./bridge_gg1_rainbow.png)

### Block 1 — `{7, 3, 3}` patch: failed

`n_vertices = 5`, `n_edges = 2`, `n_faces = 1`, `interior_degree4_fraction = 0`, `face7_fraction = 1`, `edge_length_mean = 1.3661`, `edge_length_spread = 0.928014` (`N_shell = 3`). The orbit construction produced only 5 vertices and 2 edges; no interior vertex has degree 4 and the hyperbolic edge lengths are not equal. Panel (a) shows this small fragment, and panel (b) shows the bobber field sampled on its 5 vertices. The Block 1 confirmation criterion is not met, so the graph-based parts of Blocks 2–3 rest on a defective geometry.

### Block 2 — single bobber: passed; 2D projection: passed

- `Q_BP = −0.999910`: `|Q_BP| = 1` within tolerance `0.05`; the measured sign is negative for the set chirality `+1`.
- `Q_sk(z)`: `(−0.266, −1.000)`, `(−0.180, −1.000)`, `(−0.093, −1.000)`, `(−0.007, −1.000)`, `(0.080, 0.000)`, `(0.166, 0.000)`, `(0.253, 0.000)`, `(0.339, 0.000)`, `(0.426, 0.000)` — `−1` below `z_BP` and `0` above, with the expected jump (panel c).
- 2D projection: `winding_W = 1`, `u1_holonomy_phase_over_pi = 1`, `holonomy_rank = 1`, `abelian_commutator_norm = 0`. Caveat: the projection rank and commutator are fixed constants in the script (a rank-1 phase is Abelian by construction), not independently measured.
- The additional control without a Bloch point (uniform tube, `Q_BP = 0`) is not in the run output.
- Rainbow diagnostic: slices `z − z_BP = −0.20` and `−0.05` show the skyrmion colour wheel with a dark core shrinking toward the Bloch point; slices `+0.05` and `+0.20` show the uniform `n = +ẑ` region, where the in-plane component vanishes and the azimuth (hue) is undefined, giving a two-tone split.

### Block 3 — 1 and 2 defects: Abelian / null; 3 defects: not computed

- 1 defect: `‖[U_1, U_2]‖_F = 5.20232e-16`, `non_abelian = 0`.
- 2 defects: `‖[U_1, U_2]‖_F = 3.5846e-16`, `non_abelian = 0`.
- 3 defects: not computed, because the central vertex has only one edge neighbour in the defective patch (the script adds this case only when there are at least two neighbours).
- KMS von Neumann entropy `S(ρ(β))` for `β = 0.25, 0.5, 1, 2, 4`: 1 defect `2.24802, 2.10237, 1.7007, 1.10211, 0.747416`; 2 defects `2.24852, 2.10884, 1.75281, 1.2332, 0.660881`. The planned comparison with decoupled single defects (factorization / mutual information) and the decoupled control are not in the output, so the emergence of a KMS state from the defect-defect interaction is not tested.

### Verdict

The constructed field is a bobber (`|Q_BP| = 1`, skyrmion jump), and its 2D projection collapses into a vortex with `W = +1` and an Abelian `U(1)` holonomy. Non-Abelian monodromy is **not** observed: the commutator norms are at round-off level. Because the `{7, 3, 3}` patch failed its diagnostics and the 3-defect case is missing, this null result does not yet conclusively test the `Bridge GG` thesis on the primacy of non-Abelianness in 3D. No parameters were changed after the run.

---

## 7. Related pages

- [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, \{7, 3, 3\} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)
- [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G3/bridge_g3_page.md)
- [Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](../../G2/bridge_g2_page.md)
- [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../../F/F2/bridge_f2_page.md)
- [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../../../I/bridge_i_page.md)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS (Notion)](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[044] Bridge GG1 (Notion, Russian)](https://app.notion.com/p/44090e851bce816ab2f0d2dbadcee19c)
