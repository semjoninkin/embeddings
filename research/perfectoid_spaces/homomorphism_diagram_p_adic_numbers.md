# Diagram of Homomorphisms (Endo / Mono / Epi) and p-adic Numbers

`[021] Diagram of Homomorphisms (Endo / Mono / Epi) and p-adic Numbers` (`43a90e85`)

*Translated from `[021] Diagram of Homomorphisms (Endo / Mono / Epi) and p-adic Numbers` (`43a90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified. The page has no attachments, embedded scripts or figures.*

## Venn diagram of homomorphisms
Three main circles inside the class of all homomorphisms — **Endo** (endomorphisms), **Mono** (monomorphisms) and **Epi** (epimorphisms) — form the following regions:
- **Iso** (`Epi ∩ Mono`) — isomorphisms (in categories such as sets, groups or vector spaces).
- **Auto** (`Endo ∩ Epi ∩ Mono`) — automorphisms (the centre of the diagram).
- **Inner** (`⊂ Auto`) — inner automorphisms.
- **Unnamed lower-left lens** (`Endo ∩ Mono \ Epi`) — injective but not surjective endomorphisms.
- **Unnamed upper lens** (`Endo ∩ Epi \ Mono`) — surjective but not injective endomorphisms.
## Why the two lenses have no names
For finite sets and finite-dimensional vector spaces both regions are empty: by the pigeonhole principle (or the rank–nullity theorem), an endomorphism of a finite structure is injective if and only if it is surjective. Therefore these two regions are left empty on the diagram — they become non-empty only for **infinite structures**, and there are no generally accepted one-word terms for the maps themselves.
In group and module theory there are names for *objects* for which one of these regions is empty:
- **Hopfian structure (Hopfian)** — the upper lens `Endo ∩ Epi \ Mono` is empty (every surjective endomorphism is an automorphism).
- **Co-Hopfian structure (co-Hopfian)** — the lower-left lens `Endo ∩ Mono \ Epi` is empty (every injective endomorphism is an automorphism).
## Connection with $p$-adic numbers
$p$-adic arithmetic provides a canonical dual pair that realizes exactly these two regions through one and the same map — **multiplication by** $p$ ($x \mapsto px$):
### 1. $p$-adic integers $\mathbb{Z}_p$ → `Endo ∩ Mono \ Epi`
On $\mathbb{Z}_p$ (as a $\mathbb{Z}_p$-module or a profinite abelian group), multiplication by $p$ is an **injective but not surjective endomorphism**:
- **Injectivity (Mono):** $\mathbb{Z}_p$ has no zero divisors, so $px = 0 \Rightarrow x = 0$.
- **Non-surjectivity (not Epi):** the image is the proper maximal ideal $p\mathbb{Z}_p \subsetneq \mathbb{Z}_p$; all units $\mathbb{Z}_p^\times$ lie outside the image.
- As a $\mathbb{Z}_p$-module (and as a profinite group), $\mathbb{Z}_p$ is **Hopfian but not co-Hopfian** (the upper lens is empty, the lower-left lens is non-empty).
### 2. Prüfer $p$-group $\mathbb{Q}_p / \mathbb{Z}_p \cong \mathbb{Z}(p^\infty)$ → `Endo ∩ Epi \ Mono`
On the Pontryagin-dual discrete group $\mathbb{Q}_p / \mathbb{Z}_p$, the same multiplication by $p$ is a **surjective but not injective endomorphism**:
- **Surjectivity (Epi):** the group $\mathbb{Q}_p / \mathbb{Z}_p$ is divisible; for every element there is a preimage (division by $p$ in $\mathbb{Q}_p$).
- **Non-injectivity (not Mono):** the kernel is non-trivial — it is the subgroup of order $p$, $\frac{1}{p}\mathbb{Z}_p / \mathbb{Z}_p \cong \mathbb{Z}/p\mathbb{Z}$.
- The Prüfer group is **co-Hopfian but not Hopfian** (the lower-left lens is empty, the upper lens is non-empty).
### 3. Pontryagin duality and endomorphism rings
- **Pontryagin duality** between the compact group $\mathbb{Z}_p$ and the discrete group $\mathbb{Q}_p / \mathbb{Z}_p$ literally swaps the two unnamed lenses: the monomorphism $\times p$ on $\mathbb{Z}_p$ is dual to the epimorphism $\times p$ on $\mathbb{Q}_p / \mathbb{Z}_p$.
- **The endomorphism rings** of both objects are isomorphic to $\mathbb{Z}_p$ itself:
$$\operatorname{End}_{\text{cont}}(\mathbb{Z}_p) \cong \mathbb{Z}_p \cong \operatorname{End}(\mathbb{Q}_p / \mathbb{Z}_p)$$
    - The units $\mathbb{Z}_p^\times$ correspond to the centre of the diagram (**Auto**).
    - The non-zero non-units $p\mathbb{Z}_p \setminus \{0\}$ land, on $\mathbb{Z}_p$, exactly in `Endo ∩ Mono \ Epi`, and, on $\mathbb{Q}_p / \mathbb{Z}_p$, exactly in `Endo ∩ Epi \ Mono`.
### 4. The field $\mathbb{Q}_p$ → `Auto`
On passing from the ring $\mathbb{Z}_p$ to the field $\mathbb{Q}_p$, the element $p$ becomes invertible, so multiplication by $p$ becomes a bijection and moves to the centre of the diagram (**Auto**).
---
## Bousfield localization
The left Bousfield localization $L_S \mathcal{M}$ of a model category $\mathcal{M}$ with respect to a class of morphisms $S$ makes it possible to formally “identify” all morphisms from $S$ without losing the structure of the homotopy theory:
- **Extension of the class of weak equivalences:** the class of cofibrations remains the same, while the class of weak equivalences is extended to the $S$-local equivalences — the smallest class containing the original weak equivalences and all morphisms from $S$ (in a homotopy-coherent sense).
- $S$**-local objects:** a fibrant object $Z \in \mathcal{M}$ is called $S$**-local** if, for every morphism $f : A \to B$ from $S$, the induced map of derived mapping spaces
$$\operatorname{Map}^h(B, Z) \xrightarrow{\;\sim\;} \operatorname{Map}^h(A, Z)$$
is a weak equivalence. Intuitively, $Z$ “does not distinguish” objects related by morphisms from $S$.
- **Fibrant replacement:** in the localized category $L_S \mathcal{M}$, the fibrant objects are exactly the original fibrant objects that are also $S$-local. The fibrant replacement $X \to L_S X$ in $L_S \mathcal{M}$ constructs the universal $S$-localization of the object $X$. Between $S$-local objects, an $S$-local equivalence coincides with the original weak equivalence.
- **Homologically local theory (**$E$**-local theory):** the most important case is when $S$ is taken to be the class of $E_*$-isomorphisms (homological quasi-isomorphisms) for a fixed homology theory $E$ (for example, $H\mathbb{Z}$, $H\mathbb{Q}$, $H\mathbb{F}_p$, or a generalized homology theory). The localization $L_E$ retains in the theory exactly that part of the homotopy information that the homology theory $E$ “sees” (in particular, $H\mathbb{F}_p$-localization gives the Bousfield–Kan $p$-completion, which directly echoes the $p$-adic picture above).
## Whitehead theorem
**Statement:** if a continuous map $f : X \to Y$ between CW-complexes induces isomorphisms on all homotopy groups
$$f_* : \pi_n(X, x_0) \xrightarrow{\;\sim\;} \pi_n(Y, f(x_0))$$
for all $n \ge 0$ and all base points $x_0 \in X$ (that is, is a *weak homotopy equivalence*), then $f$ is a genuine **homotopy equivalence**.
- **Role of the CW structure and the skeletal filtration:** a CW-complex is built inductively by skeleta
$$X^{(0)} \subset X^{(1)} \subset X^{(2)} \subset \dots,$$
where each $(n)$-skeleton is obtained by attaching $n$-cells $D^n$ along their boundaries $\partial D^n = S^{n-1}$ to the $(n-1)$-skeleton. In the proof of the Whitehead theorem (via the mapping cylinder $M_f$ and the vanishing of the relative homotopy groups $\pi_n(M_f, X) = 0$), the deformation is constructed **by induction on skeleta**: at each step the boundary of the cell being attached is contracted thanks to the condition on $\pi_n$. Without a CW structure (cofibrantness), a weak equivalence need not have a homotopy inverse.
- **Connection with axiom 3 of Virtual Reflection (**`unfold`**):** in the Virtual Reflection conspectus, axiom 3 is formulated as follows: *“Virtual Reflection glues the boundary: it seals each cut edge back to its neighbour, so that the defect charge cannot escape, and every hole becomes a closed loop”* (`unfold(loops) → knots.weft`). Structurally this echoes the skeletal filtration of a CW-complex, where “holes” on the $(n-1)$-skeleton are fixed by the classes $\pi_{n-1}$, and attaching an $n$-cell along its boundary seals such a hole; this parallel between the Whitehead theorem and axiom 3 has not yet been formalized in the Virtual Reflection conspectus.
---
## Dihedral groups, ADE singularities and M-theory
- **Dihedral group** $D_n$**:** the symmetry group of a regular $n$-gon (rotations and reflections), of order $2n$.
- **Binary dihedral group:** the double cover of $D_n \subset \mathrm{SO}(3)$ inside $\mathrm{SU}(2) \simeq \mathrm{Spin}(3)$ — denoted $2D_{2n} \simeq \mathrm{Dic}_n$ and of order $4n$.
- **Connection with ADE singularities (the McKay correspondence):** finite subgroups $\Gamma \subset \mathrm{SU}(2)$ correspond to simple Lie algebras of the series $A, D, E$ and to orbifold singularities $\mathbb{C}^2 / \Gamma$. For the series $D_m$ ($m \ge 4$) the Lie algebra is $\mathfrak{so}(2m)$, and the corresponding binary dihedral group has order $4(m - 2)$. Because of this shift by 2, the geometric index and the index of the ADE singularity do not coincide.
- **Specifically** $D_5$ **(order 10, symmetries of the pentagon):**
    - *Five-colourability of knots:* a Fox 5-colouring of a knot is a non-trivial homomorphism from the knot group $\pi_1(S^3 \setminus K)$ to the dihedral group $D_5$ of order 10 (it exists if and only if $5 \mid \det(K)$; the minimal example is the figure-eight knot $4_1$ with 4 crossings and $\det = 5$).
    - *Lift to* $\mathrm{SU}(2)$ *and ADE:* the binary dihedral group over the geometric $D_5$ is $2D_{10} \simeq \mathrm{Dic}_5$ of order **20**. From $4(m - 2) = 20$ it follows that $m = 7$, so it corresponds to the **ADE singularity** $D_7$ and the Lie algebra $\mathfrak{so}(14)$ (whereas the ADE singularity $D_5 \leftrightarrow \mathfrak{so}(10)$ corresponds to the binary group of order 12).
- **Connection with M-theory:** under compactification of M-theory on a manifold with an orbifold ADE singularity $\mathbb{C}^2 / \Gamma$ (for example, at singular points of K3 or $G_2$-manifolds), an enhanced gauge symmetry with the corresponding Lie algebra of type $A, D, E$ arises on the singular locus (for the binary dihedral series — $\mathfrak{so}(2m)$).
## Heterotic string theory and the Green–Schwarz mechanism
- **Duality between Type I and the heterotic** $\mathrm{Spin}(32)/\mathbb{Z}_2$**:** the ten-dimensional Type I string theory with gauge algebra $\mathfrak{so}(32)$ (global group $\mathrm{Spin}(32)/\mathbb{Z}_2 = \mathrm{SemiSpin}(32)$) is S-dual to the heterotic string theory with the same gauge group $\mathrm{Spin}(32)/\mathbb{Z}_2 = \mathrm{SemiSpin}(32)$ (the weak-coupling regime of one passes into the strong-coupling regime of the other).
- $\mathrm{SemiSpin}(16)$ **and** $E_8 \times E_8$**:** the “younger brother” $\mathrm{SemiSpin}(16) = \mathrm{Spin}(16)/\mathbb{Z}_2$ embeds as a maximal subgroup into $E_8$ (the adjoint representation $248$ decomposes as $120 \oplus 128$, where $120 = \mathfrak{so}(16)$ and $128$ is the half-spin representation), linking the geometry of $\mathrm{SemiSpin}(16)$ with the $E_8 \times E_8$ heterotic string.
- **The Green–Schwarz anomaly cancellation mechanism:** in 10D, gauge, gravitational and mixed anomalies are encoded by the characteristic 12-form $I_{12}$. Precisely for the two groups of dimension 496 — $E_8 \times E_8$ and $\mathrm{Spin}(32)/\mathbb{Z}_2$ — this 12-form factorizes into a product of a 4-form and an 8-form:
$$I_{12} = X_4 \wedge X_8.$$
- $B$**-field, the modified Bianchi identity and a twisted String structure:** in order to cancel the factorized anomaly, the Kalb–Ramond 2-form $B_2$ is given a non-trivial transformation law under gauge and Lorentz transformations, and Chern–Simons forms are added to its field-strength 3-form $H_3$. This leads to the **modified Bianchi identity**:
$$dH_3 = \frac{\alpha'}{4}\bigl(\operatorname{tr} R^2 - \operatorname{tr} F^2\bigr).$$
Geometrically, the presence of such an $H_3$, which trivializes the difference of characteristic classes (the Pontryagin class of the tangent bundle and the characteristic class of the gauge bundle), defines a **twisted String structure**.
---
## The exceptional group $E_8$
- **Basic invariants:** $E_8$ is the largest exceptional simple Lie group; it has **rank 8**, **dimension 248** and a root system of **240 roots** ($248 = 8 + 240$).
- **The adjoint representation as the minimal one:** for $E_8$, the **minimal non-trivial irreducible representation coincides with the adjoint representation of dimension 248** — unlike the classical groups, it has no smaller “defining” representation.
- **Heterotic string and the Green–Schwarz mechanism:** $E_8 \times E_8$ (dimension $248 + 248 = 496$) is one of exactly two consistent gauge groups of 10-dimensional heterotic string theory (the second is $\mathrm{Spin}(32)/\mathbb{Z}_2$, also of dimension 496). Precisely for these two groups the anomaly 12-form $I_{12}$ factorizes as $X_4 \wedge X_8$, and the $B$-field with the modified Bianchi identity
$$dH_3 = \frac{\alpha'}{4}\bigl(\operatorname{tr}(R \wedge R) - \operatorname{tr}(F \wedge F)\bigr)$$
(up to the choice of sign of $H_3$) ensures anomaly cancellation; geometrically this lifts to a **twisted String structure** — a structure of higher gauge theory (the 2-group $\mathrm{String}$).
- **M-theory and ADE singularities:** in the classification of ADE singularities $\mathbb{C}^2 / \Gamma$ ($\Gamma \subset \mathrm{SU}(2)$), the exceptional types $E_6, E_7, E_8$ correspond to the binary tetrahedral ($2T$, order 24), octahedral ($2O$, order 48) and icosahedral ($2I$, order 120) groups. In M-theory, $E_8$ arises both under compactification on the singularities $\mathbb{C}^2 / 2I$ and on the two boundary 10-dimensional walls in the Hořava–Witten construction ($S^1/\mathbb{Z}_2$, which gives $E_8 \times E_8$).
- **The** $E_8$ **lattice, the Leech lattice and Monstrous Moonshine:** the root lattice $E_8$ is the unique even unimodular positive-definite lattice in dimension 8 (240 minimal vectors). In dimension 24, the even unimodular lattices form the 24 Niemeier lattices — among them are $E_8 \oplus E_8 \oplus E_8$ and the unique rootless lattice, the **Leech lattice** $\Lambda_{24}$ (which is constructed from $E_8^3$ / the Golay code). Via the $\mathbb{Z}_2$-orbifold of the vertex operator algebra of the Leech lattice, the Monster module $V^\natural$ is constructed, linking $E_8$ with the Monster group and the phenomenon of Monstrous Moonshine.
---
## Hecke operators, $L$-packets and étale cohomology in the Langlands program
- $L$**-packets:** in the Langlands program for a reductive group $G$ (apart from $\mathrm{GL}_n$, where the correspondence is bijective), one Galois $L$-parameter $\varphi$ corresponds to a finite set of irreducible representations $\Pi_\varphi$ — an $L$**-packet**; all representations in one packet give the same $L$-function.
- **Hecke operators and** $\ell$**-adic étale cohomology:** the automorphic side ($L$-packets) and the Galois side meet in the $\ell$**-adic étale cohomology of Shimura varieties** (and of local moduli spaces of shtukas). On one and the same cohomology space, the **Hecke operators** (responsible for automorphic representations and the eigenvalues $T_p$) and the **Galois group** (responsible for the $L$-parameters) act simultaneously and commute with each other, linking the two sides of the Langlands program (the Kottwitz–Arthur conjectures).
- **Fargues–Scholze geometrization:** in modern categorical local Langlands (Fargues–Scholze), this construction is lifted to the category of $\ell$**-adic étale sheaves on the stack of** $G$**-bundles** $\mathrm{Bun}_G$ **over the Fargues–Fontaine curve**, with a spectral action of perfect complexes from the stack of $L$-parameters.
- **Connection with Bousfield localization:** classical Bousfield localization (from homotopy theory) is not used directly in the theory of $L$-packets. Among related mechanisms present here are the $\ell$-adic completion in $\ell$-adic cohomology (in homotopy theory it is itself a special case of Bousfield $H\mathbb{F}_\ell$-localization) and categorical localizations of sheaves by blocks of the Bernstein centre and by strata of $\mathrm{Bun}_G$.
---
## Monstrous Moonshine and the Leech lattice
- **Where the name comes from (“monstrous nonsense” / “monstrous moonlight”):** in 1978 John McKay noticed a striking numerical coincidence between two seemingly unrelated areas — the theory of finite simple groups and modular functions for $\mathrm{SL}(2, \mathbb{Z})$. In the $q$-expansion of the classical modular $j$-invariant
$$j(\tau) - 744 = q^{-1} + 196884\,q + 21493760\,q^2 + 864299970\,q^3 + \dots$$
the first non-trivial coefficient $196884$ turned out to be exactly $1$ greater than the dimension of the minimal non-trivial irreducible representation of the **Monster group** $M$ (the largest of the 26 sporadic simple groups, of order $\approx 8 \times 10^{53}$):
$$196884 = 1 + 196883, \qquad 21493760 = 1 + 196883 + 21296876.$$
John Conway called this observation *moonshine* (in English slang — “nonsense, wild fantasy”), whence the name **Monstrous Moonshine**.
- **McKay–Thompson series and the Conway–Norton conjecture (1979):** John Thompson, Conway and Simon Norton conjectured the existence of an infinite-dimensional graded Monster module $V = \bigoplus_n V_n$ for which the traces of arbitrary elements $g \in M$ form the **McKay–Thompson series**
$$T_g(\tau) = \sum_{n \ge -1} \operatorname{Tr}(g|_{V_n})\, q^n,$$
and each such series is a principal modulus (*Hauptmodul*) for some genus-zero subgroup.
- **The Leech lattice** $\Lambda_{24}$ **and the Frenkel–Lepowsky–Meurman construction (1984–1988):** Igor Frenkel, James Lepowsky and Arne Meurman constructed this module explicitly as the **Monster vertex operator algebra** $V^\natural$ — in the language of physics, this is the $\mathbb{Z}_2$-orbifold of the 24-dimensional bosonic string compactified on the **Leech lattice** $\Lambda_{24}$ (the unique 24-dimensional even unimodular lattice without roots, that is, without vectors of squared length 2). The automorphism group of $V^\natural$ turned out to be exactly the Monster group $M$, and the partition function — $j(\tau) - 744$.
- **Borcherds’ proof (1992, Fields Medal 1998):** Richard Borcherds fully proved the Conway–Norton conjecture by constructing from $V^\natural$ (using the no-ghost theorem from 26-dimensional bosonic string theory) a **generalized Kac–Moody algebra** — the Monster Lie algebra — and deriving from its denominator formula exact relations for all McKay–Thompson series.
- **Connection with the** $E_8$ **lattice:** the Leech lattice $\Lambda_{24}$ and the direct sum $E_8^3 = E_8 \oplus E_8 \oplus E_8$ both belong to the 24 even unimodular Niemeier lattices in dimension 24; moreover, three scaled copies of $\sqrt{2}\,E_8$ (where the roots of squared length 2 pass into the minimal vectors of $\Lambda_{24}$ of squared length 4) embed into the Leech lattice and give its classical construction.
