# Fully Faithful Embedding

*Translated from `[004] Fully faithful embedding` (`3fd90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

*Attribution note: the concept of **fully faithful embedding** originates in Semjon Inkin’s 2021 notebook (closely connected to the Eskin–Okounkov pillowcase-cover framework). This document records the literature review checking whether an equivalent formalization already exists in category theory or homotopy type theory.*

## Overview

There is no off-the-shelf language for a fully faithful embedding of an algorithm into a surface or manifold — neither in Shulman’s work, nor in HoTT, nor in category theory. The two closest established results are: discrete types embed into “spaces” in cohesive type theory, and a precategory embeds into presheaves via the Yoneda embedding and the Rezk completion. Programs do not appear as inputs in either construction. (Everything below that is not explicitly marked as a summary was read directly from the source text.)

## 1. Shulman

- **Mike Shulman**, *“Brouwer’s fixed-point theorem in real-cohesive homotopy type theory”*, [`arXiv:1509.07584`](https://arxiv.org/abs/1509.07584) (introduction and §§2–3 read directly). On Lawvere’s chain of four adjoint functors: *“$p^*$ (hence also $p^!$) is fully faithful. The idea is that $p_*$ finds the underlying set of a space, $p^*$ equips a set with the discrete topology, and $p^!$ equips it with the indiscrete topology.”* The shape modality $\int$ is only a reflector, not an embedding, and the paper proves $\int \mathbb{S}^1 = S^1$. Most relevant to the authors’ question: *“a theorem in synthetic homotopy theory is a different statement about different objects than a theorem of the same name in classical homotopy theory”*, and the words “path” and “circle” in HoTT *“have a priori nothing to do with their topological versions”*. The modalities $\flat$ and $\sharp$ *“‘reify’ judgments involving crisp hypotheses”* — Shulman uses the term *reify* himself.
- **Emily Riehl & Mike Shulman**, *“A type theory for synthetic $\infty$-categories”*, *Higher Structures* 1(1) (2017), [`arXiv:1705.07442`](https://arxiv.org/abs/1705.07442). Directed Yoneda lemma and the statement: *“simplicial sets can then be embedded in the categorical direction as discrete simplicial spaces or in the spatial direction as constant simplicial spaces”*.
- **Egbert Rijke, Mike Shulman, Bas Spitters**, *“Modalities in homotopy type theory”*, *LMCS* 16(1) (2020), [`arXiv:1706.07526`](https://arxiv.org/abs/1706.07526): lex (left-exact) modalities *“correspond to subtoposes”*, i.e., to geometric embeddings.
- **Mike Shulman**, *“All $(\infty,1)$-toposes have strict univalent universes”*, [`arXiv:1904.07004`](https://arxiv.org/abs/1904.07004). HoTT appears here as the internal language of $(\infty,1)$-toposes; there is no embedding theorem of the kind sought.
- *n*-Category Café post *“Ternary Factorization Systems”* (2010): any functor factors as $A \to \mathrm{im}_2(f) \to \mathrm{im}_1(f) \to B$, where the final step is *“full and faithful”*.

## 2. Fully Faithful Embeddings in HoTT

*(The HoTT Book, 2013; consulted via web mirrors rather than the PDF.)*

- **Definition 4.6.1:** $f$ is an embedding if $\mathrm{ap}_f : (x = y) \to (f(x) = f(y))$ is an equivalence — i.e., all higher paths are preserved.
- **Definition 9.4.3:** *“If it is both [full and faithful] (hence each $F_{a,b}$ is an equivalence) we say $F$ is fully faithful.”* A fully faithful functor gives a bijection on hom-sets and preserves identities and composition.
- **Lemma 9.4.7:** for categories, weak equivalence coincides with equivalence, whereas in classical set-theoretic category theory this requires the axiom of choice: *“Here we have it for free.”*
- **Corollary 9.5.6:** *“The Yoneda embedding $\mathbf{y} : A \to \mathrm{Set}^{A^{\mathrm{op}}}$ is fully faithful.”*
- **Theorem 9.9.5 (Rezk completion):** every precategory is weakly equivalent to a category, and any functor into a category factors uniquely through it.

## 3. Framework for an “Algorithm in a Surface”

None was found. The closest work is **John Baez & Mike Stay**, *“Physics, Topology, Logic and Computation: A Rosetta Stone”*, [`arXiv:0903.0340`](https://arxiv.org/abs/0903.0340) (2009). Their table places *“morphism | process | cobordism | proof | program”* in one row — uniting processes, cobordisms, proofs, and programs under a shared structural type, namely closed symmetric monoidal categories. However, there is no fully faithful functor from programs to cobordisms there; a functor is treated as *“a picture, or ‘representation’, of $C$ in $D$”*. Robert Harper’s *“Holy Trinity”* (2011) is a slogan rather than a functor (noted from secondary summary).

## 4. Fully Faithful Embedding vs. Realization / Reification

- **Dense functors** (*TAC* 44(1)): every object is a canonical colimit of images of $F$ if and only if the nerve $N_F$ is fully faithful. The Yoneda embedding is dense.
- **nLab, “geometric embedding”:** a geometric morphism is an embedding if and only if $f_*$ is *“full and faithful”*. This corresponds to a subtopos of sheaves, i.e., a reflective localization.
- **F. W. Lawvere**, *“Metric spaces, generalized logic, and closed categories”* (1973; *TAC Reprints* 1, 2002): *“This connection is more fruitful than a mere analogy, because it provides a sequence of mathematical theorems.”*
- **From prior literature review:** the nerve is adjoint to realization, Isbell duality relates presheaves and copresheaves, and geometric realization $\mathrm{sSet} \to \mathrm{Top}$ is faithful but not full.
- Shulman states the contrast most explicitly: synthetic identifications are not the same as topological paths. No formal dichotomy of *“fully faithful embedding vs. reification”* specifically for algorithms was found in the literature.

## Gaps Noted at the Time of Review

Long arXiv pages did not load completely during the review. Schreiber’s *Differential Cohomology in a Cohesive $\infty$-Topos* (`dcct`), Riehl’s book, and synthetic differential geometry were not opened during this pass.

## Cross-References

- [`../README.md`](../../README.md) — top-level `research/` index.
- [`../number_theory/quasi_modular_forms/README.md`](../../number_theory/quasi_modular_forms/README.md) — Eskin–Okounkov pillowcase-cover framework, closely related to fully faithful embeddings.
- [`../skyrmionic_string_theory/README.md`](../../skyrmionic_string_theory/README.md) — skyrmionic string theory (elbow, windings and skyrmions), at the top level of `research/`.
- [`../cohesive_homotopy_type_theory/cohesive_hott.md`](../cohesive_homotopy_type_theory/cohesive_hott.md) — Schreiber & Shulman references on cohesive HoTT cited in this literature review.
