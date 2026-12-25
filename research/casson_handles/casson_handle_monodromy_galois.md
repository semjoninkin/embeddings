# Monodromy of Casson handles and Galois representations

*Marks: ✅ established; ❌ not found. October 31, 2026.*

## Clarifications on E₇½ and the theta correspondence

- ✅ Deligne’s formula at h∨ = 24 (λ = −1/4) gives 2·25·114/30 = 190 — this is E₇½ of Landsberg–Manivel, intermediate between E₇ and E₈, not a simple Lie algebra. The variant of the formula with λ(λ+1) in the denominator does not give 190.
- ✅ Exceptional theta correspondence: Gross–Savin (1998) — the dual pair G₂ × PGSp₆ inside E₇, not E₈.
- ✅ The E₈ lattice (intersection form, Donaldson’s theorem) is not the Lie algebra E₈; they must not be mixed up.
- ❌ E₇½ or the theta correspondence ↔ topology of 4-manifolds: no connection found.

## Kitaev and the braid group

- ✅ Worldlines of anyons in the plane form a braid; the statistics is a representation of the braid group (one-dimensional — abelian, multidimensional — non-abelian). A qubit is stored in the fusion space; braiding = a unitary gate, depending only on the topology (Kitaev 2006).
- ✅ The toric code is abelian; in the same 1997 paper — the non-abelian quantum double D(G); for S₅ universality is claimed (with measurements); the non-solvability of the group is important.
- ✅ A modular tensor category is the “algebraic core of TQFT” (Kitaev 2006, App. E).
- ✅ Universality of Fibonacci anyons — Freedman–Larsen–Wang, not Kitaev. Topological quantum computation = BQP, i.e. computable (FKW, FKLW).
- ✅ Monodromy in Kitaev is only on the boundary: the monodromy of boundary correlators coincides with the braiding of anyons.
- ✅ 4-manifolds: Freedman–Kitaev–Nayak–Slingerland–Walker–Wang (2005) — unitary TQFTs do not distinguish smoothly s-cobordant 4-manifolds; Casson techniques appear there only in the proof. TQFTs are “blind” to exoticness.
- ✅ Closest to GL(2) over finite fields is not Kitaev, but Ng–Schauenburg and Dong–Lin–Ng: the SL(2,ℤ) representation of a modular category factors through SL(2,ℤ/Nℤ) and has Galois symmetry.

### Comparison with my chain

- In common: representations of braid groups and mapping class groups, monodromy, finite groups.
- Differences: Kitaev has no arithmetic (the word “Galois” does not occur in the 2006 paper), no Casson handles as an object, no Donaldson/Seiberg–Witten gauge theories. Kitaev’s goal is computation in BQP; mine is the non-computable domain. FKW even deliberately exclude TQFTs with non-computable numbers.
- ❌ The term “topological post-computation” is not found in mathematics; no works by Kitaev/Freedman on hypercomputation on TQFTs were found.
- 🌀 A possible bridge to the literature: finite images of representations of SL(2,ℤ) and braid groups + the Galois action on modular data (not Kitaev).

## SL(2,ℤ), surgery, and finite fields

- 🌀 The goal of the chain is to reach SL(2,ℤ); for this, surgery is needed.
- ✅ Closest to GL(2) over finite fields is not Kitaev, but Ng–Schauenburg (`arXiv:0806.2493`) and Dong–Lin–Ng (`arXiv:1201.6644`): the SL(2,ℤ) representation of a modular category factors through SL(2,ℤ/Nℤ) and has Galois symmetry.
- 🌀 This is possibly a bridge between the braid group/monodromy and arithmetic.

## The symplectic group PGSp₆

- ✅ A symplectic form is a non-metric (skew-symmetric) structure: it specifies which pairs of directions are skew-orthogonal, and preserves “area” (volume) in phase space.
- ✅ Sp₆ is the group of all linear automorphisms preserving a symplectic form on a six-dimensional space; PGSp₆ is the projective version (the quotient of GSp₆ by its center).
- ✅ Dimension of PGSp₆ = 21 (as for Sp₆: n(2n+1) at n = 3).
- ✅ In physics, a symplectic structure is phase space (coordinates and momenta); the symplectic group preserves the form of Hamilton’s equations (canonical transformations).
- ✅ In E₇, PGSp₆ sits as a subgroup and is dual to G₂ (the dual pair G₂ × PGSp₆, Gross–Savin, 1998) — this is the bridge of the exceptional theta correspondence.

## Eskin–Okounkov, origamis, and Teichmüller curves

### Eskin–Okounkov

- ❌ There is no paper on the dynamics of SL(2,ℤ) on Hilbert schemes (`arXiv:math/0312002` is numerical mechanics).
- ✅ Asymptotics of branched coverings of the torus; the generating functions are quasi-modular forms for SL(2,ℤ) (2001, `arXiv:math/0006171`).
- ✅ For the pillowcase T²/± — quasi-modular forms for Γ₀(2) (2006, `arXiv:math/0505545`).
- ✅ Parity of a covering via the Sergeev group (`arXiv:math/0312186`).
- ✅ “Orbits” in their work are orbits of π₁ on the sheets of the covering, not orbits of SL(2,ℤ).

### Orbits of SL(2,ℤ) in other authors

- ✅ SL(2,ℤ) acts on origamis (square-tiled surfaces); the orbits are arithmetic Teichmüller curves (Hubert–Lelièvre, `arXiv:math/0401056`: in H(2) there are two orbits, and only one of them has elliptic points).
- ❌ The term “minimal orbit” was not found.
- ✅ Coverings of the torus are coverings of an elliptic curve; the pillowcase is the quotient by the elliptic involution.
- ✅ Möller (`arXiv:math/0311308`): G\_ℚ acts faithfully on Teichmüller curves.
- ✅ Ellenberg–McReynolds (`arXiv:0909.1851`): any curve over ℚ̄ is a Teichmüller curve.

### Contrast

- ✅ For modular categories the kernel is a congruence subgroup; for Veech groups of origamis it is almost always non-congruence (Schlage-Puchta–Weitze-Schmithüsen, `arXiv:1802.05024`).
- ❌ No works linking modular categories with Veech groups were found.
- ❌ There are no Casson handles in any of these works: SL(2,ℤ) there is the mapping class group of the torus, not from 4-dimensional surgery.

## Unverified hypothesis: minimal orbit → Landau levels

> 🌀 **Hypothesis (not verified, no publications):**
>
> - The minimal orbit of SL(2,ℤ) gives Landau levels (quantization on an elliptic orbit).
> - The Dirac point in this context is the Bloch point.
> - At this moment the braid group (monodromy) emerges, then F4 and quasi-slice.
> - This is the fourth axiom of the chain; the fifth axiom (tokenization, spin foam → token foam) is not discussed yet.

### What of this is established

- ✅ Landau levels and Dirac points in the Bloch band structure are standard physics.
- ✅ The braid group as monodromy — established.
- ⚠️ “Landau levels on elliptic orbits” and “Dirac point = Bloch point” as exact formulations were not checked against the literature.
- 🌀 The connection of the minimal orbit of SL(2,ℤ) with Landau levels and quasi-slice is a hypothesis, to be checked.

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

## Search: topological trapping, SL(2,ℤ) surgery and exotic R⁴, FQHE (October 31, 2026)

### 1. “Topological trapping”

- 🔶 The term occurs only in physics and applied mathematics (about 17 matches on arXiv): traps in opinion dynamics on the circle (arXiv 2603.19774, 2603.21838), vortices in a Bose–Einstein condensate (0810.4403), “topological traps” in ordering dynamics and evolutionary games (0705.2560, 2601.17821). In zbMATH there are 2 records, both on opinion dynamics.
- ❌ Not found in the topology of 4-manifolds or in gauge theory; it is not an established notion. MathSciNet was not checked (subscription required).

### 2. SL(2,ℤ), surgery, and exotic R⁴

- ✅ Casson handles can be exotic: Gompf 1984 (Zbl 0534.57007), Bižaca 1995 (Zbl 0845.57015).
- ✅ Logarithmic transformations on elliptic surfaces are used to construct exotic R⁴: Bižaca–Gompf (Zbl 0868.57023); Akbulut, the Dolgachev surface (arXiv 1205.0714).
- ✅ Fintushel–Stern knot surgery (dg-ga/9612014) produces exotic smooth structures.
- ✅ Recent examples of exotic R⁴ from Casson handles: arXiv 2607.07936, 2601.08767.
- ❌ The phrase “surgery on SL(2,ℤ)” is non-standard (0 matches on arXiv). No mechanism by which such surgery avoids exoticness was found; the known constructions, on the contrary, create it.

### 3. FQHE, quasi-modular forms, the pillowcase, and Casson handles

- ✅ FQHE and the modular group: Dolan (cond-mat/9805171, cond-mat/9809294), Georgelin–Wallet for Γ(2) (cond-mat/9605030), Burgess–Lütken (cond-mat/9611118, cond-mat/9812396), Lütken–Ross (1008.5128). Modular properties of wave functions on the torus: 1312.6038.
- ✅ The pillowcase and quasi-modular forms of level 2: Eskin–Okounkov (math/0505545).
- 🔶 FQHE and quasi-modular forms: no direct connection; the closest is “quasi-holomorphic” in Burgess–Lütken.
- ❌ FQHE and the pillowcase — not found.
- ❌ Casson handles with FQHE, quasi-modular forms, or the pillowcase — not found.

Not checked: the works of DeMichelis–Freedman and Taylor, Google Scholar.

## Search: Whitney stratification, theta-series, Yang–Baxter equation (YBE), E7, Landau levels

### 1. Whitney stratification

- ✅ Whitney conditions (a), (b); Thom–Mather theory; stratified Morse theory; Goresky–MacPherson intersection homology.
- ✅ In gauge theory — the stratified Uhlenbeck compactification (Nakajima, arXiv:1604.06316). Leness (2008): part of the compactification for S⁴ is Whitney stratified (abstract only).
- ❌ Near Casson handles — not found.
- ⚠️ Not to be confused with Whitney towers (Schneiderman, math/0310303) — they come from the Whitney trick, not from stratification.

### 2. Theta functions and the Yang–Baxter equation

- ✅ The Belavin R-matrix is built from theta functions (math/0211106).
- ✅ Felder's elliptic quantum groups (hep-th/9412207); Sklyanin algebras, Baxter's model.
- ✅ Goldschmidt–Jones metaplectic invariants (1989) — braid group representations via Gauss sums.

### 3. E7

- ✅ Rational R-matrices for e7 — MacKay–Taylor (math/0608248).
- ✅ Trigonometric R-matrix for the exceptional series, including E7 — Westbury–Zinn-Justin (2406.01348).
- 🔶 The theta-series of the E7 lattice is a modular form of weight 7/2 (search results only).
- ❌ No elliptic R-matrix for E7 found; no link between E7 and "topological trapping".

### 4. Landau levels

- ✅ The lowest Landau level on the torus — holomorphic sections of a line bundle; basis — Jacobi theta functions; dimension via Riemann–Roch (quant-ph/0007055).
- 🔶 Band crossings are stratified as a swallowtail, strata linked to Chern numbers (1807.05751); the word "Whitney" is not used there.
- ❌ No stratification selecting a particle's Landau level found.

### Chain: support and gaps

- Support: theta → YBE; theta → lowest Landau level; E7 → YBE (rational and trigonometric); degeneracy strata → Chern numbers.
- Gaps: no elliptic R-matrix for E7; no theorem "Whitney stratification selects the Landau level"; no link to Casson handles.
- 🌀 The bridge theta ↔ SL(2,ℤ) ↔ Landau levels is an analogy.

Sources: web search and arXiv. MathSciNet, Google Scholar and zbMATH not checked.
