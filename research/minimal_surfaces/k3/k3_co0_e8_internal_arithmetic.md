# Internal arithmetic of the K3 / Co₀ / E₈ chain

`[026] Internal arithmetic of the K3 / Co_0 / E_8 chain` (`43b90e85`)

*Translated from `[026] Internal arithmetic of the K3 / Co_0 / E_8 chain` (`43b90e85`) in the private `semjoninkin/Notion` archive. The original page remains archived there and was not modified.*

## Verdict: the internal arithmetic of the chain K3 / Co₀ / E₈ does not produce k
*(Numerical check: `mpmath`, 30 digits, `/workspace/k3_co0_e8_arithmetic_check.py`.)*
- **Task:** check whether the chain K3 / Co₀ / E₈ produces a specific discrete value of the parameter k (an analogue of the level of SU(2)ₖ Chern–Simons) through its own internal arithmetic, without an external condition.
- **Results:**
    1. **Unimodularity of the basic lattices:** det(E₈(−1)) = 1, the discriminant of the hyperbolic plane U = [[0, 1], [1, 0]] equals −1 (it is non-degenerate), the discriminant of the K3 form 2E₈(−1) ⊕ 3U equals −1 (|det| = 1), det(Λ₂₄) = 1. No nontrivial number comes out of the discriminants.
    2. **Invariant sublattice Λ₂₄^G and complement S_G:** unimodularity of Λ₂₄ always implies |det(Λ₂₄^G)| = |det(S_G)|, but the value itself varies across subgroups G ⊂ Co₀: 256 (ℤ/2ℤ), 729 (ℤ/3ℤ), 625 (ℤ/5ℤ), 343 (ℤ/7ℤ).
    3. **Factorization of N₄ = 196 560:**

       196 560 = 2⁴ · 3³ · 5 · 7 · 13 (160 divisors).

       The number is divisible by (k+2) for all consecutive k = 1 … 8 and for 18 of the first 24 integer values — this is a smooth number, not a selection of a specific k.
- **Outcome:** there is no internal source of a discrete k in the chain K3 / Co₀ / E₈; the gap is real. The spectrum of k is quantized by the algebra of the infinite tower of braid groups (Jones’s index theorem), but the specific value of k does not follow from this arithmetic.
## Script: internal arithmetic of the chain K3 / Co₀ / E₈

**Script.** The embedded Python script of the original page is byte-identical to the script extracted from `[025]`, so it is not duplicated here and is kept as a separate file: [`../../low_dimensional_topology/k3_co0_e8_arithmetic_test.py`](../../low_dimensional_topology/k3_co0_e8_arithmetic_test.py). It computes the exact determinants (discriminants) of E₈(−1), U and the K3 lattice 2E₈(−1) ⊕ 3U, lists the invariant sublattices Λ₂₄^G and orthogonal complements S_G for prime-order symplectic automorphisms of K3 in the unimodular lattice Λ₂₄, and checks the prime factorization of N₄ = 196 560 and its divisibility by (k + 2).

## Open question
- Where exactly in the chain braids ↔ SU(2)ₖ Chern–Simons ↔ K3 / Co₀ / E₈ should the mechanism fixing a specific level k appear?

## Cross-References

- [`../../low_dimensional_topology/exotic_phenomena_dimension_4.md`](../../low_dimensional_topology/exotic_phenomena_dimension_4.md) — exotic phenomena in dimension 4 (`[025]`); its section “Result: the internal arithmetic of the chain K3 / Co₀ / E₈ does not produce k” summarizes this check.
- [`../../low_dimensional_topology/k3_co0_e8_arithmetic_test.py`](../../low_dimensional_topology/k3_co0_e8_arithmetic_test.py) — the same verification script, extracted from `[025]`.
- [`./README.md`](./README.md) — K3 surfaces.
