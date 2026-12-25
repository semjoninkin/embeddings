# Exceptional Lie algebras and the theta correspondence

*Extracted verbatim from [`casson_handle_monodromy_galois.md`](../../perfectoid_spaces/casson_handles/casson_handle_monodromy_galois.md), the sections “Clarifications on E₇½ and the theta correspondence”, “The symplectic group PGSp₆” and “Decomposition of 190: E7 + 56 + 1”, and the subsection “3. E7”, of the Notion `[002] research` page “Monodromy of Casson handles and Galois representations” (`40a90e85`). The source note keeps cross-links here: [`../../perfectoid_spaces/casson_handles/casson_handle_monodromy_galois.md`](../../perfectoid_spaces/casson_handles/casson_handle_monodromy_galois.md).*

## Clarifications on E₇½ and the theta correspondence

- ✅ Deligne’s formula at h∨ = 24 (λ = −1/4) gives 2·25·114/30 = 190 — this is E₇½ of Landsberg–Manivel, intermediate between E₇ and E₈, not a simple Lie algebra. The variant of the formula with λ(λ+1) in the denominator does not give 190.
- ✅ Exceptional theta correspondence: Gross–Savin (1998) — the dual pair G₂ × PGSp₆ inside E₇, not E₈.
- ✅ The E₈ lattice (intersection form, Donaldson’s theorem) is not the Lie algebra E₈; they must not be mixed up.
- ❌ E₇½ or the theta correspondence ↔ topology of 4-manifolds: no connection found.

## The symplectic group PGSp₆

- ✅ A symplectic form is a non-metric (skew-symmetric) structure: it specifies which pairs of directions are skew-orthogonal, and preserves “area” (volume) in phase space.
- ✅ Sp₆ is the group of all linear automorphisms preserving a symplectic form on a six-dimensional space; PGSp₆ is the projective version (the quotient of GSp₆ by its center).
- ✅ Dimension of PGSp₆ = 21 (as for Sp₆: n(2n+1) at n = 3).
- ✅ In physics, a symplectic structure is phase space (coordinates and momenta); the symplectic group preserves the form of Hamilton’s equations (canonical transformations).
- ✅ In E₇, PGSp₆ sits as a subgroup and is dual to G₂ (the dual pair G₂ × PGSp₆, Gross–Savin, 1998) — this is the bridge of the exceptional theta correspondence.

## Decomposition of 190: E7 + 56 + 1

> 🌀 **Decomposition of 190 (not checked against the literature):**
>
> - 133 = E7 (Lie algebra), obtained from Deligne’s formula at λ = −1/3.
> - 56 = the fundamental representation of E7.
> - 1 = the trivial (scalar) representation.
> - 133 + 56 + 1 = 190 = E7.5 (the intermediate structure of Landsberg–Manivel, not a simple Lie algebra).
>
> **Where 56 comes from (unverified):** E7 has 126 roots, divided into two halves of 63; the weights of the fundamental representation are these 63 plus the zero weight = 64. 56 = 64 − 8, where 8 is the dimension of the subgroup D7, subtracted as “extra” directions.

### Established

- ✅ 133 = dim E7; at λ = −1/3 (h∨ = 18) Deligne’s formula gives 133.
- ✅ 190 = dim E7.5 from Deligne’s formula at λ = −1/4; in Landsberg–Manivel, as an E7-module, E7.5 = 133 + 56 + 1 (consistent with standard facts).
- ✅ Gross–Savin: the theta correspondence inside E7 as the dual pair G₂ × PGSp₆ (dim PGSp₆ = 21).

### ⚠️ Diverges from standard facts (to be checked)

- The representation 56 has no zero weight: all 56 weights are minuscule and are not roots.
- dim D7 = 91, not 8; and D7 does not sit in E7 as a subgroup (the largest of the D series in E7 is D6).
- Standardly, 56 is obtained differently: E8 → E7 × SL₂, 248 = (133,1) + (1,3) + (56,2); or 56 = 1 + 27 + 27 + 1 over E6.

### 3. E7

- ✅ Rational R-matrices for e7 — MacKay–Taylor (math/0608248).
- ✅ Trigonometric R-matrix for the exceptional series, including E7 — Westbury–Zinn-Justin (2406.01348).
- 🔶 The theta-series of the E7 lattice is a modular form of weight 7/2 (search results only).
- ❌ No elliptic R-matrix for E7 found; no link between E7 and "topological trapping".
