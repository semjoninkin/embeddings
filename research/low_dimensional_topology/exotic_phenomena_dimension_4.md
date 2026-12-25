# Exotic phenomena in dimension 4

`[025] Exotic Phenomena dimension 4` (`43b90e85`)

*Translated from `[025] Exotic Phenomena dimension 4` (`43b90e85`) in the private `semjoninkin/Notion` archive. The original page remains archived there and was not modified.*

## Starting context
1. **Exotic spheres and 4D:** the first exotic Milnor spheres live in dimension 7 (Θ₇ ≅ ℤ/28ℤ); the existence of exotic 4-spheres is an open question (the smooth Poincaré conjecture in 4D is unsolved).
2. **Exotic ℝ⁴:** in dimension 4 there exist exotic smooth structures on ℝ⁴ (an uncountable family), directly connected with **Casson handles** (Freedman, Donaldson).
3. **Unverified hypothesis:** the coefficient N₄ = 196 560 of the theta series of the Leech lattice Λ₂₄ — the size of the orbit of minimal vectors of the lattice — may be connected with four-dimensional exotic topology not only nominally but constructively, through the action of the Conway group Co₀ on the lattice.
4. **Bridge for verification:** the action of Co₀ on Λ₂₄ → structures on 4-dimensional manifolds → exotic ℝ⁴ / Casson handles.
5. **Open questions:**
    - How can a 4-dimensional topological construction be obtained from the orbit of minimal vectors of Λ₂₄?
    - Is there a connection with the Langlands program through étale cohomology?
## What came together: K3 as the common denominator
1. **Exotic ℝ⁴ from K3:** the classical exotic ℝ⁴ (Freedman–Donaldson) is built from a smooth K3 surface with intersection form 2E₈(−1) ⊕ 3U (two copies of E₈ and three hyperbolic planes). Casson handles topologically cut off the hyperbolic part; Donaldson’s theorem forbids smoothly closing E₈ ⊕ E₈.
2. **Symmetries of K3 and Co₀:** finite symplectic automorphisms and autoequivalences of the derived category of sheaves Dᵇ(K3) (theorems of Mukai, Kondō, Gaberdiel–Hohenegger–Volpato, Huybrechts) are classified by subgroups of the Conway group Co₀ acting on the Leech lattice Λ₂₄ with an invariant sublattice of rank ≥ 4.
3. **Working strategy (lifting to E₈ and projection to Leech):** E₈ is not an obstruction — one can first lift the construction to E₈ and then descend/project to the Leech lattice Λ₂₄. *(Technical clarification: since Λ₂₄ has no roots of norm 2, E₈ embeds into Λ₂₄ with the scaling √2 E₈, and the hyperbolic planes U appear on passing to the indefinite lattice II₄,₂₀ = Λ₂₄(−1) ⊕ 4U, which contains the K3 lattice 2E₈(−1) ⊕ 3U.)*
4. **What has not yet come together:** a direct connection of N₄ = 196 560 (the orbit of minimal vectors of Λ₂₄) with 4-dimensional exotic phenomena has not been found — in the Freedman–Donaldson construction it is E₈ that appears, not Leech. Open question: how to obtain a 4-dimensional topological construction from the orbit of Co₀.
## Open question: slice knots and ribbon knots
- **Slice–Ribbon conjecture (Fox, 1962):** are all smoothly slice knots ribbon?
    - A **ribbon knot** bounds a disk in B⁴ with no local maxima (in S³, a disk with only ribbon self-intersections, which can be “cut without remainder”).
    - A **slice knot** bounds a smoothly embedded disk in B⁴ (equivalently: its 0-framed 4-dimensional trace smoothly embeds in S⁴).
- **Connection with 4-dimensional exotic phenomena:** if all smoothly slice knots are ribbon, smooth 4-structures are more rigid; the gap between topological sliceness, smooth sliceness and the ribbon property is precisely the region where exotic smooth structures and Casson handles live.
- **Role of Lisa Piccirillo’s work (the Conway knot 11n34, not the group Co₀):** in the discussion it is recorded as a working connecting link between the slice/ribbon question and the construction of exotic ℝ⁴ — the 4-dimensional trace of the Conway knot does not collapse smoothly and metaphorically winds around handles/cones (as in K3).
*(Technical clarification: the Conway knot is topologically slice by Freedman’s theorem, since its Alexander polynomial equals 1, but Piccirillo proved that it is **not smoothly slice** — thus it sits in the gap between **topologically slice** and **smoothly slice**, directly connected with small exotic ℝ⁴ and Casson handles, and is not a counterexample to the Slice–Ribbon conjecture itself.)*
## The braid group as a process
- **Shift of focus from the knot group to the braid group (Bₙ):** instead of knots as already finished static structures, it is more convenient to regard braiding as a process.
- **Alexander’s theorem:** the closure of a braid gives any knot or link.
- **Action on the free group (Artin representation):** the braid group Bₙ embeds faithfully into the automorphism group of the free group Aut(Fₙ) — these are invertible endomorphisms nested inside one another (each next step is pulled out of the previous one). In structure, this action on Fₙ is analogous to the action of the Conway group Co₀ on the Leech lattice Λ₂₄.
- **Connection with the open slice/ribbon question:** working hypothesis — a braid presentation of the process may clarify when the 4-dimensional trace of a knot is trivial topologically but not smoothly.
## Unconfirmed hypothesis: braids → c through Chern–Simons
*(Status: unverified hypothesis.)*
- **Known connection:** the braid group Bₙ generates the Jones polynomial (through the Temperley–Lieb algebra / the Markov trace). By Witten’s theorem (1989), the Jones polynomial equals the vacuum expectation value of the Wilson loop operator in Chern–Simons theory with group SU(2) on S³ at level k, where the boundary WZW algebra 𝔰𝔲(2)̂ₖ has central charge

  c = 3k/(k+2).

- **Hypothesis:** if the braid group acts as endomorphisms (automorphisms of the free group Aut(Fₙ)), and its representation generates the central charge c, then c is dictated by the algebra itself rather than built in from outside — in the same spirit as the central charge of the Virasoro algebra.
- **Verification plan:**
    1. *Check of what already exists:* numerically check the Jones polynomial for a braid on 3 strands (B₃) at small level k against the prediction of Chern–Simons theory (q = e^{2πi/(k+2)}).
    2. *Substantive step:* investigate whether the level k (and hence c) can be derived from the endomorphic action of the braid group Bₙ on the free group Fₙ without external input.
### Result of step 2: derivation of k from endomorphisms
*(Numerical check: `mpmath`, 30 digits, `/workspace/braid_step2_k_check.py`.)*
- **Check for a fixed number of strands (n = 2, 3):**
    - Fox differentiation of the Artin action Bₙ ↪ Aut(Fₙ) gives the Burau representation, in which the braid relations, the quadratic Hecke relation and the central full twist hold identically for **any** complex t ∈ ℂ^×, including transcendental values (t = √2, π + ei, e^{0.7i}; error ≤ 10⁻³⁰).
    - There are no elements of finite order in Bₙ (the group is torsion-free); the traces are free polynomials in t.
    - The Squier Hermitian form for n = 3 is positive definite on a **continuous interval** of angles |θ| < 2π/3 (including irrational angles).
- **Passage to the infinite tower (B₂ ⊂ B₃ ⊂ ⋯ ⊂ B_∞):** the requirement of unitarity of the whole infinite tower of braid groups with a positive Markov trace cuts off all non-quantized angles (the quantum dimensions [m+1]_q go negative at a finite step) — exactly the discrete series of integer levels k = 1, 2, 3, … survives (δ = 2 cos(π/(k+2)), **Jones’s index theorem**).
- **Outcome:** the discreteness of k is indeed born from the algebra of the infinite tower without external Chern–Simons, but a **minimal external input remains** — the choice of one specific integer k ≥ 1 (the number of the step m = k + 2 at which the tower vanishes). Hence c = 3k/(k+2) is dictated by the algebra **halfway**: the spectrum is quantized, but the specific value is not.
#### Script of step 2: derivation of the discreteness of k from the tower of braid groups

**Script.** The embedded Python script of the original page is kept as a separate file: [`braid_tower_k_test.py`](./braid_tower_k_test.py). It checks the Fox calculus (Burau) of the Artin action B₃ → Aut(F₃) at arbitrary t, the unitarity of the reduced Burau representation for fixed n = 3 via the Squier Hermitian form H(θ), and the inductive tower B₂ ⊂ B₃ ⊂ ⋯ ⊂ B_∞ (Jones index / Wenzl positivity).

### Result: the internal arithmetic of the chain K3 / Co₀ / E₈ does not produce k
*(Numerical check: `mpmath`, `/workspace/k3_co0_e8_arithmetic_check.py`.)*
- **Task:** check whether the chain K3 / Co₀ / E₈ produces a specific discrete value of the parameter k through its own internal arithmetic without an external condition.
- **Results:**
    1. All basic lattices are unimodular: det(E₈(−1)) = 1, the discriminant of the hyperbolic plane U is −1 (it is non-degenerate), the discriminant of the K3 form 2E₈(−1) ⊕ 3U is −1 (|det| = 1), det(Λ₂₄) = 1. No nontrivial number comes out of the discriminants.
    2. The discriminants of the invariant sublattice Λ₂₄^G under the action of G ⊂ Co₀ and of its orthogonal complement S_G are always equal to each other (|det(Λ₂₄^G)| = |det(S_G)|), but the value itself varies across subgroups: 256, 729, 625, 343 (for G = ℤ/pℤ, p = 2, 3, 5, 7).
    3. 196 560 = 2⁴ · 3³ · 5 · 7 · 13 (160 divisors) is divisible by (k+2) for all consecutive k = 1 … 8 and for 18 of the first 24 integer values — this is not a selection, but simply a smooth number.
- **Verdict:** there is no internal source of a discrete k in the chain. The gap is real: the spectrum of k is quantized by the algebra of the infinite braid tower (Jones’s theorem), but the specific value of k does not follow from the arithmetic of K3 / Co₀ / E₈.
- **Open question:** where in the chain the mechanism fixing a specific k should appear.
#### Script: internal arithmetic of the chain K3 / Co₀ / E₈

**Script.** The embedded Python script of the original page is kept as a separate file: [`k3_co0_e8_arithmetic_test.py`](./k3_co0_e8_arithmetic_test.py). It computes the exact determinants (discriminants) of E₈(−1), U and the K3 lattice 2E₈(−1) ⊕ 3U, lists the invariant sublattices Λ₂₄^G and orthogonal complements S_G for prime-order symplectic automorphisms of K3 in the unimodular lattice Λ₂₄, and checks the prime factorization of N₄ = 196 560 and its divisibility by (k + 2).

## Experimental confirmation of Chern–Simons and the Jones polynomial
- **Numerical comparison (step 1, `mpmath`, 30 digits, `/workspace/braid_jones_cs_check.py`):** the matrix representation of B₃ in the Temperley–Lieb algebra and the independent SU(2)ₖ Chern–Simons formulas (S₂₂/S₂₁ for the Hopf link given by the closure of σ₁²σ₂, and the Rosso–Jones formula for the trefoil 3₁ given by the closure of (σ₁σ₂)²) agreed to within 10⁻³⁰ (the closure of σ₁σ₂ on 3 strands gives the unknot, V(t) = 1):
    - k = 1, t = e^{2πi/3}, c = 1.0: V(Hopf) = −1, V(3₁) = 1 (discrepancy ≤ 8.0 × 10⁻³¹).
    - k = 2, t = i, c = 1.5: V(Hopf) = 0, V(3₁) = −1 (discrepancy ≤ 5.7 × 10⁻³¹).
    - k = 3, t = e^{2πi/5}, c = 1.8: V(Hopf) = 0.190983 − 0.587785i (|V| = φ⁻¹ ≈ 0.618034), V(3₁) = −0.809017 + 1.314328i (discrepancy ≤ 1.3 × 10⁻³⁰).
    - As k grows, the central charge c = 3k/(k+2) tends monotonically to 3 = dim 𝔰𝔲(2).
- **Experimental side:**
    - Fractional (anyonic) statistics of excitations in the integer and fractional quantum Hall effects — a physical realization of Chern–Simons dynamics.
    - In 2023 a group in China on superconducting circuits directly computed the Jones polynomial for small knots *(noted from the discussion; the reference to a specific paper was not checked in this session)*.
- **Conclusion and status of the hypothesis “braids → c through Chern–Simons”:** the bridge between the braid algebra, the central charge c and experiment is not only theoretical. **Step 1** (check of what already exists) is confirmed both numerically and experimentally; **step 2** (derivation of the level k itself from the endomorphic action Bₙ ↪ Aut(Fₙ) without external input) remains open.
### Verification script: Jones polynomial vs Chern–Simons (Temperley–Lieb)

**Script.** The embedded Python script of the original page is kept as a separate file: [`jones_chern_simons_tl_test.py`](./jones_chern_simons_tl_test.py). It computes the Jones polynomial from 3-strand braid words through the exact 5-dimensional regular representation of the Temperley–Lieb algebra TL₃(δ), δ = −A² − A⁻², and compares it, for k = 1, 2, 3, with the independent SU(2)ₖ Chern–Simons formulas (S₂₂/S₂₁ for the Hopf link and the Rosso–Jones formula for the trefoil), for the unknot, the Hopf link, the trefoil and the figure-eight knot.

## Cross-References

- [`../minimal_surfaces/k3/README.md`](../minimal_surfaces/k3/README.md) — K3 surfaces, reserved for future work on K3; K3 is the common denominator of this note (exotic ℝ⁴ from K3, symmetries of K3 and Co₀).
- [`../minimal_surfaces/k3/k3_co0_e8_internal_arithmetic.md`](../minimal_surfaces/k3/k3_co0_e8_internal_arithmetic.md) — internal arithmetic of the chain K3 / Co₀ / E₈ (`[026]`): the detailed numerical check summarized in the section “Result: the internal arithmetic of the chain K3 / Co₀ / E₈ does not produce k” above.
- [`../perfectoid_spaces/casson_handles/README.md`](../perfectoid_spaces/casson_handles/README.md) — Casson handles and everything about handles.
- [`../perfectoid_spaces/casson_handles/casson_tower_exotic_r4.md`](../perfectoid_spaces/casson_handles/casson_tower_exotic_r4.md) — the Casson tower and exotic R⁴.
- [`../perfectoid_spaces/kms_states_p_adic_structures.md`](../perfectoid_spaces/kms_states_p_adic_structures.md) — KMS states and p-adic structures; sections 10–11 cover the Whitney trick, slice knots and monodromy, and Gompf, exotic R⁴ and concordance.
