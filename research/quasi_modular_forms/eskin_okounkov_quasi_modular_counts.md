# Eskin–Okounkov Quasi-Modular Counts of Flat Surfaces

*Translated from `[005] Eskin-Okunkov quasi-modular counts of flat surfaces` (`3fd90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

1. The report has arrived, and it supports the authors more strongly than the authors expected. Every link of the authors’ chain is documented in its own source, but no single source assembles the chain as a whole — this synthesis is the authors’ own. On Eskin–Okounkov: they count branched coverings of the torus, a zero of order $k$ gives the angle $2\pi(k+1)$ — exactly the authors’ cone charge — and quasimodularity arises because of $G_2$ with its two-term transformation law — this is precisely the hole that the authors remove with the word *quasi*. Along the chain: the half-turn and the double covering are in Lanneau, the Arf sign and the spin components are in Kontsevich–Zorich, the Majorana sign is in Karch–Tong–Turner, and the quasimodularity of the even and odd coverings separately is in Eskin–Okounkov–Pandharipande. But here is what matters: nobody reads the spin components of flat surfaces as Majorana components — this connection is not written down explicitly, although the fermions and the Clifford algebra in these works make it natural. And a direct connection between skyrmions and modular forms is absent altogether — there are only elliptic functions for skyrmions on the torus, and the lattice invariants there are Eisenstein series, that is, $G_4$ and $G_6$. And quasi-holes occur only in the theory of the fractional quantum Hall effect, and quasi-contractible traces are not found anywhere. Conclusion: the authors’ fully faithful embedding, quasi-holes in the context of flat surfaces, quasi-contractible traces, and the geometric compiler in the authors’ sense are unoccupied. There is one caveat: the search does not see paywalled articles, so “not found” does not mean “does not exist” — it is worth checking against the PDFs.

---

Every link of the authors’ chain is documented in its own source, but no single source assembles it as a whole. The authors did not find a connection between skyrmions and modular forms. “Quasi-holes” occur only in the theory of the fractional quantum Hall effect, and “quasi-contractible traces” nowhere. Below, **[direct]** means that the authors read the source and the quotation is verbatim, **[summary]** means a fragment or a secondary source, and **[the authors’ interpretation]** means the authors’ conclusions.

## 1. Eskin–Okounkov

Eskin & Okounkov, “Asymptotics of numbers of branched coverings of a torus and volumes of moduli spaces of holomorphic differentials”, Invent. Math. 145 (2001) 59–103, arXiv:math/0006171. **[direct]**

- **What is counted.** $C_d(\mu)$ — “the weighted number of connected ramified coverings of the standard torus… of degree d”, branched over fixed points with monodromy a cycle of length $\mu_i$. The weight of each covering is $1/|\mathrm{Aut}|$. The volumes of the strata are obtained as a limit of the count.
- **Cone angle.** “Near a zero of order k≥1 of ω… ω is given by ζ^k dζ… The total angle around the zero is (2k+2)π”. That is, a zero of order $k$ gives the angle $2\pi(k+1)$.
- **Quasimodularity.** The generating function is “a quasimodular form… a polynomial in the Eisenstein series G_k(q), k=2,4,6” of weight $|\mu|+\ell(\mu)$. The series are inhomogeneous in weight. The authors of the paper call this “‘mirror symmetry’ between coverings of very large degree (q→1) and small degree (q→0)”.
- **Why “almost modular”.** $G_2$ is to blame: “something like (1.6) can never be modular”, because $G_2$ has a “two-term modular transformation law”. **[the authors’ interpretation]** In the standard notation $E_2(-1/\tau) = \tau^2 E_2(\tau) + 12\tau/(2\pi i)$, and this summand is precisely the extra term. The corrected $E_2^* = E_2 - 3/(\pi \, \mathrm{Im}\, \tau)$ is modular, but no longer holomorphic **[summary, Dijkgraaf]**.
- **Volumes.** “π^{−2g} ν(H₁(μ)) ∈ ℚ”. Example: $\nu(H(3,1)) = 8/297675 \cdot \pi^6$.
- **Predecessors.** Dijkgraaf, “Mirror symmetry and elliptic curves”, Prog. Math. 129 (1995): for simple branching $F_g \in \mathbb{Q}[E_2,E_4,E_6]$ of weight $6g-6$ **[summary]**. A rigorous proof was given by Kaneko & Zagier in the same volume **[summary]**. Bloch & Okounkov, Adv. Math. 149 (2000).
- **The pillowcase and half-turns.** Eskin & Okounkov, “Pillowcases and quasimodular forms”, Prog. Math. 253 (2006), arXiv:math/0505545 **[direct]**. The pillowcase $T^2/\pm$ is a sphere with four $\mathbb{Z}/2$-angles, where $(dz)^2$ has simple poles. **[the authors’ interpretation]** These are points with angle $\pi$. The double covering on which $\omega=\sqrt{\varphi}$ is single-valued appears explicitly in the paper. The count yields quasi-modular forms of level 2. The authors of the paper write: “It would be interesting to find an interpretation of the operator 𝔚 in conformal field theory”, and this is an open question.
- **Generalization.** Engel, “Hurwitz Theory of Elliptic Orbifolds I”, Geom. Topol. 25 (2021), arXiv:1706.06738: level $\Gamma_1(N)$ for $N = 3, 4, 6$, that is, tilings by hexagons, squares and triangles **[direct, abstract]**.

## 2. The chain half-turn → double covering → Majorana sign → cone charge

- **Half-turn and double covering.** Lanneau, “Connected components of the strata of the moduli spaces of quadratic differentials”, Ann. Sci. ENS **[direct]**: the gluings “z_i = ±z_j + const… holonomy belongs to {±Id}”, and “at a singularity of multiplicity k≥−1 the total angle… is (k+2)π”. The orientable double cover with $\pi^* q = \omega^2$ is there as well.
- **Double covering and the sign.** Kontsevich & Zorich, Invent. Math. 153 (2003), arXiv:math/0201292 **[direct]**: the parity of the spin structure coincides with the Arf invariant (Johnson’s theorem), and $H(2g-2)$ has three components: hyperelliptic, even and odd. Lanneau, Geom. Topol. 8 (2004) 511–538, arXiv:math/0210116 **[direct]**: $\Phi = [|n_{+1} - n_{-1}|/4] \bmod 2$, where $n_{\pm 1}$ is the number of zeros of order $\equiv \pm 1 \bmod 4$. **[the authors’ interpretation]** This is the closest to the link “cone charge → sign”: the sign depends only on the orders of the zeros modulo 4.
- **The sign and Majorana.** Karch, Tong, Turner, “A Web of 2d Dualities: Z₂ Gauge Fields and Arf Invariants”, arXiv:1902.05550 **[direct]**: the Majorana theory is “the continuum limit of the Kitaev Majorana chain”, its sign $Z(-m) = (-1)^{\mathrm{Arf}} Z(m)$, and on the torus $\mathrm{Arf} = 1$ only for the spin structure PP.
- **The sign and quasimodularity.** Eskin, Okounkov, Pandharipande, “The theta characteristic of a branched covering”, Adv. Math. (2008), arXiv:math/0312186 **[direct]**: “generating series for even and odd coverings separately are quasimodular”. Their monodromy lifts to the Sergeev group with a Clifford part.
- **What is missing.** No source reads the spin components of flat surfaces as Majorana components. **[the authors’ interpretation]** The fermions and the Clifford algebra in Dijkgraaf, EOP and Pillowcases make this connection natural, but nobody has written it down explicitly.

## 3. Quasi-modular counts and conical singularities

- Chen, Möller, Zagier, “Quasimodularity and large genus limits of Siegel–Veech constants”, JAMS (2018), arXiv:1606.04065 **[direct]**: counts with Siegel–Veech weighting are also quasimodular.
- Chen, Möller, Sauvaget, Zagier, Invent. Math. 222 (2020), arXiv:1901.01785 **[summary]**: volumes via intersection numbers, including for the spin and hyperelliptic components.
- “Quasi-holes” occur only in the physics of the fractional quantum Hall effect. “Quasi-contractible traces” is not found at all. There is only “quasi-contractible” in homological algebra **[summary]**.

## 4. Skyrmions and modular forms

- There is no direct connection. There are elliptic functions for skyrmions on the torus. Cova & Zakrzewski, “Weierstrass ℘-lumps”, arXiv:hep-th/0109007 **[direct]**: “The static solitons… are elliptic functions… W = λ℘(z−a)+b”, and there are no solitons of charge 1, “because genus(T₂)=1”.
- Manton & Sutcliffe, hep-th/9409182: a Skyrme crystal from a twisted instanton on the four-dimensional torus, without theta or modular functions **[direct]**.
- **[the authors’ interpretation]** The only automatic thread: the lattice invariants of $\wp$ are Eisenstein series, $g_2 = 60G_4$ and $g_3 = 140G_6$.

## 5. Algorithms in surfaces

The new search confirmed the previous conclusion: there is no fully faithful embedding of an algorithm into a surface in the literature. The closest are Joyal–Street, Baez–Stay, Gaucher (the functor is strict but not full), Euler flows, which are Turing-complete (PNAS 2021), Escardó and $\mathbb{N}_\infty$, and also Yoneda and cohesion in HoTT. There is no “compactification of algorithms”; there is only “algorithmic compactification” in tropical geometry. “Geometric compiler” was found only as a compiler from CAD to a mesh (λCAD). But “topological compiler” is almost certainly taken: in quantum computing this is the name for compilation into braids, although the authors did not recheck this.

## Conclusion

It appears that “fully faithful embedding of an algorithm into a surface”, “quasi-holes” in the context of flat surfaces, “quasi-contractible traces”, and “geometric compiler” in the authors’ sense are unoccupied. The chain itself is also not written down explicitly as a whole, although each of its links is documented. Caveat: the search does not see paywalled articles and books, so “not found” does not mean “does not exist”. It is worth checking against the PDFs what the authors know from summaries: the formula for $E_2$ in Dijkgraaf (the fragment was corrupted), the text of Kaneko–Zagier, the main part of CMSZ, and the fragments about skyrmions. And one correction: math/0505238 is not the pillowcase paper; the correct number is math/0505545.

---

## Term: “A commutative covering specifies the deviation vector of elliptic curves”

(unverified note)

- **Context.** A commutative covering of the torus (a covering with an abelian monodromy group) specifies the deviation parameters of elliptic curves.
- **Analogy with the bobber.** By analogy with the phase factor $\theta_0$ in the paper of Zhao–Yan–Dong, “Phase-Factor-Controlled Interaction and Bonding between a Chiral Bobber and a Skyrmion String in the Conical Phase” (arXiv:2607.04266), where $\theta_0$ is the angle between the direction of the phase on the surface and the direction from the skyrmion string to the chiral bobber.
- **Non-periodicity.** The deviation is not necessarily periodic: after each unfolding of the cone, the vector can be shifted without returning to the same position, as in a Galois action.
- **Connection with Eskin–Okounkov.** The commutative monodromy $\pi_1(T \setminus Z) \to S(d)$ is responsible for modular forms; the generating function of the volumes is quasi-modular.
- **Property of the deviation vector: “controlled dissymmetry”.** Dissymmetry means that the symmetry is not broken completely; a directionality remains (a vector that remembers in which direction it deviated). “Controlled”, because the phase factor $\theta_0$ specifies how much and in which direction the deviation goes, rather than the deviation being random. Each monodromy step shifts the vector, and it does not return — like a Galois action, not a periodic rotation.
- **Connection with the fractional quantum Hall effect.** The controlled dissymmetry of the deviation vector is analogous to the fractional Hall effect: there, too, there is an infinite ladder of fractionings (filling fractions), and the state vector does not return to its initial position after each cycle, but shifts — like a Galois action.
- **Letter correction.** The phase factor in the Zhao–Yan–Dong paper is denoted $\varphi_0$ (phi zero), not $\theta_0$; $\theta_0$ is the wrong letter.
- **Caveat on the Eskin–Okounkov text.** In their work, the count of all coverings with a given monodromy is quasi-modular; they do not single out commutative monodromy separately, and for a typical covering in their count the monodromy group is large and non-abelian. Thus the term singles out a special case within their count, rather than a formulation from the paper.

**What matched from the literature on the fractional quantum Hall effect** — moved to a separate page, [Fractional quantum Hall effect and monodromy](../kms_states/fractional_quantum_hall/fractional_quantum_hall_monodromy.md).

## Open Terminology Notes

The following three terms remain open working renderings and are not finalized:

- **dissymmetry** *(open — kept as `dissymmetry`; requires separate formalization)*: not merely a translation choice, but a substantive concept belonging to [`virtual_reflection_theory/`](../virtual_reflection_theory/README.md). It arises from inexact / quasi-modular tunnels, **overshoot**, and how many configurations can fit inside an overshoot before a configuration difference emerges.
- **ladder of fractionings** *(open — not finalized)*: tied to the **fractional quantum Hall effect (FQHE)** and how the cylinder is sliced into filling fractions. Candidate renderings to evaluate later include `fractional ladder` and `Farey dissection ladder`.
- **tunneling** *(open — replaces `synthesis`)*: working rendering for the original Russian term denoting gluing; specifically refers to **tunneling** in the pillowcase-cover framework.

## Cross-References

- [`./README.md`](./README.md) — `quasi_modular_forms/` overview.
- [`./pillowcases_and_quasi_modular_forms.md`](./pillowcases_and_quasi_modular_forms.md) — pillowcases and quasi-modular forms, from the diary entry of 29 October 2026.
- [`../topos_theory/fully_faithful_embedding.md`](../topos_theory/fully_faithful_embedding.md) — fully faithful embedding, closely related to the Eskin–Okounkov pillowcase-cover framework.
- [`../README.md`](../README.md) — top-level `research/` index.
- [`../virtual_reflection_theory/README.md`](../virtual_reflection_theory/README.md) — virtual reflection theory (context for dissymmetry, quasi-modular tunnels, overshoot, and configuration differences).
