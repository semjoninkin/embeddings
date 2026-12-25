# Automorphic forms

*Marks: ✅ established (theorem / published formulation); 🌀 working formulation / question, not as an established fact. November 2026.*
## Automorphic forms on stacks of cobordisms
### ✅ Bordism: definition (not to be confused with gluing as composition)
Two closed oriented manifolds $M_0$ and $M_1$ (of the same dimension) are **bordant** if there exists a compact oriented manifold $W$ with boundary
$$\partial W \cong M_0 \sqcup (-M_1),$$
where $(-M_1)$ is $M_1$ with the orientation reversed. A bordism class is an equivalence relation; composition / “gluing” along a common boundary is a separate operation (like gluing pieces of an interval at a point), not the definition of bordism itself.
### ✅ Where automorphic objects live in geometric Langlands
- ✅ On the automorphic side of geometric Langlands, the objects are suitable **sheaves** (often Hecke eigensheaves) on the moduli stack $\mathrm{Bun}_G(X)$ of $G$-bundles on a curve $X$, not “forms on stacks of cobordisms”.
- ✅ Betti version (Ben-Zvi–Nadler): the category of nilpotent sheaves on $\mathrm{Bun}_G(X)$ is matched with the spectral category on the character stack $\mathrm{Loc}_{G^\vee}(S)$ of a topological surface $S$; the program is expected to be part of a **4-dimensional topological field theory**, where decompositions of surfaces / cobordisms make it possible to reduce the correspondence to elementary blocks (in particular, to the sphere with three punctures). See [arXiv:1606.08523](https://arxiv.org/abs/1606.08523), [arXiv:1602.07379](https://arxiv.org/abs/1602.07379).
### ⚠️ What is **not** claimed as an established fact
- ❌ “Automorphic forms live on stacks of cobordisms” — this is **not** the formulation of Ben-Zvi–Nadler. For them the automorphic category is on $\mathrm{Bun}_G(X)$; cobordisms / TFT are a framework for gluing and symmetries, not the carrier of the forms themselves.
- ❌ Geometric Langlands is **not** defined universally “through bordisms”; the bordism / TFT structure is especially explicit in the Betti program, which is parallel to de Rham (Beilinson–Drinfeld, Arinkin–Gaitsgory) and Dolbeault (Donagi–Pantev).
- ❌ The claim “in ordinary (numerical) Langlands bordisms are not needed, and they appear only in the geometric one” is too rigid: the classical program is not formulated through categories of cobordisms, but this does not mean that bordisms “arise only” in the geometric version as their only appearance in the mathematics of Langlands.
### 🌀 Working formulation (as an idea, not a theorem)
> 🌀 Geometric Langlands is “assembled” from bordisms / cobordisms: manifolds are bordant if they can be glued into the boundary of a single whole (like pieces of an interval at a point). Automorphic forms live on stacks of cobordisms — “this is the work of Ben-Zvi and Nadler”. In ordinary Langlands bordisms are not needed; they appear only in the geometric one. **Open question:** why cobordism specifically, and not something else?
### 🌀 Open question
Why is it precisely the (co)bordism / TFT framework that turns out to be natural for Betti geometric Langlands, rather than some other category of morphisms of surfaces? What of this framework carries over to “ordinary” Langlands, and what remains purely geometric?
### References
- Ben-Zvi–Nadler, *Betti Geometric Langlands*: [arXiv:1606.08523](https://arxiv.org/abs/1606.08523)
- Ben-Zvi–Nadler, *Betti spectral gluing*: [arXiv:1602.07379](https://arxiv.org/abs/1602.07379)
- Context: the automorphic side on $\mathrm{Bun}_G(X)$; the spectral side — on $\mathrm{Loc}_{G^\vee}$; TFT / pants decomposition — as the expected continuation of the Betti program.
