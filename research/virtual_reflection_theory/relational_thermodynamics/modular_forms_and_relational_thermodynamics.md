# Modular Forms and Relational Thermodynamics

*Translated from `[007] Modular forms and Relational Thermodynamics` (`40490e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

Modular forms are functions on the upper half-plane that obey a rigid transformation law under $\mathrm{SL}(2,\mathbb{Z})$. Take $\tau$, a complex number with positive imaginary part. Any matrix element $\begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathrm{SL}(2,\mathbb{Z})$ acts by sending $\tau \mapsto \frac{a\tau + b}{c\tau + d}$, and the function $f$ must transform as

$$f\!\left(\frac{a\tau + b}{c\tau + d}\right) = (c\tau + d)^k f(\tau).$$

Here $k$ is the weight — an integer telling how fast the form “grows” under this transformation.

What is most striking is that almost everything follows from this law: analyticity on the upper half-plane, behavior at infinity via $q = e^{2\pi i \tau}$, and the fact that the coefficients of the $q$-expansion are integers. Ramanujan saw this and built an entire theory of identities that later turned out to be deeper than he had imagined.

And here is the bridge to the authors’ framework: the authors’ $\theta$ — the holonomy angle — is precisely what a modular form encodes as its value at a point, and $D$, the defect counter, corresponds to the coefficients that tell how many excitations occur at each weight.

## Cross-References

- [`./README.md`](./README.md) — `relational_thermodynamics/` overview.
- [`./relational_thermodynamics.md`](./relational_thermodynamics.md) — core Relational Thermodynamics note (E7 → SL(2,ℤ)).
- [`../../number_theory/quasi_modular_forms/README.md`](../../number_theory/quasi_modular_forms/README.md) — quasi-modular forms, pillowcases, and Eskin–Okounkov counts.
- [`../README.md`](../README.md) — `virtual_reflection_theory/` overview.
