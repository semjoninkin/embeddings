# Frobenius Traces and Lefschetz Formula on K3

`[038] Frobenius Traces and Lefschetz Formula on K3` (`43e90e85`)

*Translated from `[038] Frobenius Traces and Lefschetz Formula on K3` (`43e90e85`) in the private `semjoninkin/Notion` archive. The original page remains archived there and was not modified. The embedded script and the attached console output had Russian comments and printed text; these are translated into English, with the logic unchanged.*

## 1. Motivation
This page moves beyond the toy model in «Experiment (d): Galois Representations Comparison» on [\[032\] K3 Surface Analysis](./k3_surface_analysis.md), where the Frobenius action was modeled by a hand-picked 22 × 22 diagonal matrix of 24th roots of unity (modulus 1 instead of Weil modulus p).
Here we compute the actual arithmetic Frobenius traces on the étale cohomology H²\_ét of the elliptic K3 surface
```
y^2 = x^3 + (t^8 - 1) x + t^12
```
over finite fields 𝔽\_p. These real Frobenius traces are the starting point for studying the Galois representation on H²\_ét, its local Euler factors, and the bridge to KMS states noted in section «4. Dark energy, KMS states and solitons» on [\[036\] Ashtekar Variables and Self-Dual Connections](../../loop_quantum_gravity/self_dual_gravity/ashtekar_variables_self_dual_connections.md).
## 2. Two Theorems of Lefschetz
Two distinct theorems of Lefschetz enter this calculation:
- **Grothendieck–Lefschetz Trace Formula** (the formula used directly in the script). For a smooth projective variety X over 𝔽\_p, the number of 𝔽\_p-points equals the alternating sum of Frobenius traces on étale cohomology. For a K3 surface, with Betti numbers \[1, 0, 22, 0, 1\], this gives:
`#K3(𝔽_p) = 1 + Tr(Frob_p | H²_ét) + p²`,
so `Tr(Frob_p | H²_ét) = #K3(𝔽_p) − 1 − p²`.
- **Lefschetz Hyperplane Theorem** (the topological/cohomological reason the odd terms vanish). For a smooth quartic K3 surface in ℙ³, the Lefschetz Hyperplane Theorem gives `H¹(K3) ≅ H¹(ℙ³) = 0`, hence `b₁ = b₃ = 0`. Since all smooth K3 surfaces are diffeomorphic, `H¹_ét = H³_ét = 0` holds for our elliptic K3 as well, leaving only `H⁰`, `H²`, and `H⁴` in the trace formula.
## 3. Exact Point Counts and Frobenius Traces (p = 5 to 97)
**Status: completed (real arithmetic calculation, not a toy model).**
In the Weierstrass model `y² = x³ + A(t)x + B(t)` with `A(t) = t⁸ − 1` and `B(t) = t¹²`:
- The discriminant polynomial is `D(t) = 4 A(t)³ + 27 B(t)² = 31 t²⁴ − 12 t¹⁶ + 12 t⁸ − 4`.
- The fiber over `t = ∞` is `Y² = X³ + X + 1`, with discriminant `−16 · 31`.
- Among the 23 primes `5 ≤ p ≤ 97`, **bad reduction occurs only at p = 31**. For all other 22 primes, `D(t)` is squarefree modulo `p`, every singular fiber has type I₁, the Weierstrass model is already smooth over 𝔽\_p (no blow-ups needed), and `#K3(𝔽_p)` is exact.
- The fiber class `F` and zero section `S` are defined over ℚ, so `Frob_p` acts as multiplication by `p` on `⟨F, S⟩`, contributing `2p` to the trace. On the 20-dimensional orthogonal complement `T₂₀`, `Tr(Frob_p | T₂₀) = Tr(Frob_p | H²_ét) − 2p`, and the Weil bound `|Tr(Frob_p | T₂₀)| ≤ 20p` holds for all 22 good primes.
```
  p |  #K3(F_p) |   Tr(H^2) |  Tr(H^2)/p |  Tr(T_20) | Tr(T_20)/p | |Tr(T)|<=20p
--------------------------------------------------------------------------------
  5 |        41 |        15 |     3.0000 |         5 |     1.0000 |         True
  7 |        71 |        21 |     3.0000 |         7 |     1.0000 |         True
 11 |       166 |        44 |     4.0000 |        22 |     2.0000 |         True
 13 |       170 |         0 |     0.0000 |       -26 |    -2.0000 |         True
 17 |       370 |        80 |     4.7059 |        46 |     2.7059 |         True
 19 |       419 |        57 |     3.0000 |        19 |     1.0000 |         True
 23 |       576 |        46 |     2.0000 |         0 |     0.0000 |         True
 29 |       900 |        58 |     2.0000 |         0 |     0.0000 |         True
 37 |      1592 |       222 |     6.0000 |       148 |     4.0000 |         True
 41 |      1723 |        41 |     1.0000 |       -41 |    -1.0000 |         True
 43 |      1936 |        86 |     2.0000 |         0 |     0.0000 |         True
 47 |      2304 |        94 |     2.0000 |         0 |     0.0000 |         True
 53 |      3022 |       212 |     4.0000 |       106 |     2.0000 |         True
 59 |      3659 |       177 |     3.0000 |        59 |     1.0000 |         True
 61 |      3722 |         0 |     0.0000 |      -122 |    -2.0000 |         True
 67 |      4892 |       402 |     6.0000 |       268 |     4.0000 |         True
 71 |      5255 |       213 |     3.0000 |        71 |     1.0000 |         True
 73 |      5832 |       502 |     6.8767 |       356 |     4.8767 |         True
 79 |      6400 |       158 |     2.0000 |         0 |     0.0000 |         True
 83 |      7222 |       332 |     4.0000 |       166 |     4.0000 |         True
 89 |      8212 |       290 |     3.2584 |       112 |     1.2584 |         True
 97 |      9497 |        87 |     0.8969 |      -107 |    -1.1031 |         True
```
## 4. Key Observation: Splitting by p mod 8
- For all 17 tested good primes with `p ≢ 1 (mod 8)`, `Tr(Frob_p | H²_ét)` is an exact integer multiple of `p` (with `Tr(H²)/p` in `{0, 2, 3, 4, 6}`).
- For primes with `p ≡ 1 (mod 8)`, non-divisibility by `p` appears directly: `p = 17` (`Tr = 80`), `p = 73` (`Tr = 502`), `p = 89` (`Tr = 290`), `p = 97` (`Tr = 87`), revealing genuine non-trivial transcendental Frobenius eigenvalues.
- This reflects the explicit symmetry of `y² = x³ + (t⁸ − 1)x + t¹²` under `t ↦ ζ₈ t, x ↦ −x, y ↦ i y` (and `t ↦ ζ₄ t` over ℚ(i)), which acts on H²\_ét and splits the Galois representation according to `p mod 8`.
## 5. Next Steps Toward KMS States
- Decompose the 20-dimensional space `T₂₀` under the order-8 automorphism `t ↦ ζ₈ t` to isolate the transcendental motive and compute its local Euler factors.
- Connect the resulting Hasse–Weil zeta / L-function to the Bost–Connes / Connes–Marcolli framework, where the partition function is a zeta or L-function and the Galois group acts on low-temperature KMS states.
## 6. Shimura Varieties, Braid Groups, and Thom Forms
**Note on terminology.** Earlier summer notes informally mentioned "braid cobordism" alongside Thom spaces. Dropping "cobordism" in favor of **braid groups** makes the mathematical connections much more precise:
- **K3 ↔ Shimura Varieties ↔ Galois Representations ↔ KMS States (direct bridge).**
    - The moduli space of lattice-polarized K3 surfaces (such as our elliptic K3 with Picard sublattice `⟨F, S⟩`) is an **orthogonal Shimura variety** of type `SO(2, n)`.
    - Through the **Kuga–Satake construction**, the Galois representation on `H²_ét(K3)` embeds into the `H¹` Galois representation of an abelian variety living on a spin Shimura variety.
    - In the **Connes–Marcolli** framework, Shimura varieties generalize the Bost–Connes system and define quantum statistical mechanical systems whose low-temperature **KMS states** carry a natural Galois group action.
- **Braid Groups ↔ Galois Representations and K3 Monodromy (direct bridge).**
    - The discriminant `D(t)` of our elliptic K3 has 24 distinct roots on `ℙ¹`. Moving these 24 branch points generates the spherical **braid group** `B₂₄`, acting via monodromy on the fibers of the elliptic fibration.
    - In arithmetic geometry, `Gal(ℚ̄/ℚ)` acts on the profinite completion of the braid group `B̂_n` (via the Grothendieck–Teichmüller group) and on the étale fundamental group `π₁^ét(ℙ¹ \ {24 points})`, the arithmetic counterpart of geometric monodromy.
- **Where Thom Space fits (clarification).**
    - Historically, Thom spaces `Th(E)` are tied directly to cobordism (the Pontryagin–Thom construction). Without cobordism, a Thom space does not act as a single bridge linking Shimura varieties and braid groups at once.
    - The precise role of Thom objects on the orthogonal Shimura variety of K3 surfaces is the **Kudla–Millson Thom form** on the normal bundles of special (Noether–Lefschetz) divisors, where the Picard rank jumps; this connects special cycles on the Shimura variety to modular forms and theta lifts.
## 7. Script Source Code (`k3_frobenius_traces.py`)
**Script.** The embedded Python script of the original page is kept as a separate file: [`k3_frobenius_traces.py`](./k3_frobenius_traces.py). For the elliptic K3 surface y² = x³ + (t⁸ − 1)x + t¹² it checks good and bad reduction for the primes 5 ≤ p ≤ 97, counts #K3(𝔽_p) exactly through Legendre symbols, and computes Tr(Frob_p | H²_ét) = #K3(𝔽_p) − 1 − p² and Tr(Frob_p | T₂₀) = Tr(Frob_p | H²_ét) − 2p, checking the Weil bound |Tr(Frob_p | T₂₀)| ≤ 20p.
## Attachments
Script `k3_frobenius_traces.py` (saved by Notion as `k3_frobenius_traces.py.txt`):
[`k3_frobenius_traces.py`](./k3_frobenius_traces.py)
Console output `k3_frobenius_traces_output.txt`:
[`k3_frobenius_traces_output.txt`](./k3_frobenius_traces_output.txt)

## Cross-References

- [`./k3_surface_analysis.md`](./k3_surface_analysis.md) — K3 surface analysis (`[032]`), whose experiment (d) used the model Frobenius action replaced here by the computed traces.
- [`./k3_surface.md`](./k3_surface.md) — K3 surface (`[030]`), including the p-adic arithmetic of K3: supersingularity and the Tate conjecture.
- [`./k3_co0_e8_internal_arithmetic.md`](./k3_co0_e8_internal_arithmetic.md) — internal arithmetic of the chain K3 / Co₀ / E₈ (`[026]`).
- [`./README.md`](./README.md) — K3 surfaces.
- [`../../group_theory/galois_representations/README.md`](../../group_theory/galois_representations/README.md) — Galois representations.
- [`../../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md`](../../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md) — KMS states and p-adic structures: the Bost–Connes system.
- [`../../low_dimensional_topology/exotic_phenomena_dimension_4.md`](../../low_dimensional_topology/exotic_phenomena_dimension_4.md) — exotic phenomena in dimension 4 (`[025]`), including the braid tower.
