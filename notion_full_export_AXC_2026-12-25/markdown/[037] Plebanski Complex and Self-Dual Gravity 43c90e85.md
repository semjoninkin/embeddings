# [037] Plebanski Complex and Self-Dual Gravity

This page records what was discussed on the call about the Plebański complex, self-dual gravity, K3, Ashtekar variables, and the ladder of dimensions.
## 1. The Formalism
In the Plebański formalism, gravity is written as a gauge theory on SL(2). The metric is encoded through a conformal factor and a connection.
The formalism uses three self-dual two-forms, which obey quadratic equations.
Plebański does not draw a manifold. Instead, he gives a recipe: how to curve space, starting from a connection, so that the curvature is self-dual.
Reference: K. Krasnov and A. Shaw, on the Plebański complex, [arXiv:2502.19027](https://arxiv.org/abs/2502.19027), February 2025.
## 2. Holonomy SU(2) on K3
On K3, the holonomy SU(2) acts on the three-dimensional space of self-dual two-forms. There are three generators and three two-forms, with no extra dimensions.
The signature of the intersection form on H² of K3 is three positive and nineteen negative directions, (3, 19). Plebański lives on the positive part.
## 3. Connection to Ashtekar Variables
Ashtekar variables in loop quantum gravity are built on self-dual connections. They therefore use the same language as the Plebański formalism.
This is a canonical formalism, unlike the holographic AdS/CFT correspondence. The junction between them has not yet been constructed.
## 4. Ladder of Dimensions
In bosonic string theory, the full space has 26 dimensions. After the light-cone gauge, 24 transverse dimensions remain.
K3 takes 22, because 2 dimensions go into the elliptic fibration: the Kähler class and the holomorphic volume form.
The ladder is 26 → 24 → 22, with a step of two at each stage.
## 5. Open Questions
- Where is the Plebański complex on the page [\[030\] K3 Surface](https://app.notion.com/p/43b90e851bce81ab967bfdd54d0cd230)?
- Where are the Ashtekar variables? See the page [\[036\] Ashtekar Variables and Self-Dual Connections](https://app.notion.com/p/43c90e851bce81cd9dc9c261cdc3c079).
- Does the idea of sections of a connection survive when one passes from K3 to a full four-dimensional Calabi–Yau manifold?
## 6. Elliptic Fibration Numerical Probe
**Note: this result is a model calculation, and the author of the call did not like it. The splitting looks like an artifact of the parametrization, not like the physics of sections.**
The script `plebanski_connection_section_k3.py` is a model calculation. It does not solve the Plebański equations.
The elliptic K3 in the script is given by the equation
`y^2 = x^3 + (t^8 - 1) x + t^12`
The discriminant has degree 24. The j-invariant varies and is not zero. At t = 0 it equals 1728, at t = 0.75 it equals 1744.210972, and at t = 1.5 it equals 200.789210.
The request for this section gave the equation as `y^2 = x^3 + t^8 x + t^12`. The script that produced the results below uses `f(t) = t^8 - 1`, so the equation above is the one actually computed.
The period matrix of the holomorphic two-form has size 3 × 2:
```
[  9.358993          -7.132258i ]
[  2.622607          -2.032661i ]
[ -2.622607i         -2.164030  ]
```
Without the addition of the hidden class, the eigenvalues of the section are ±i at every holonomy angle. Each of +i and −i appears twice.
When a component along the model Kähler class is added with parameter ε = 0.5, the eigenvalues split into ±1.5i and ±0.5i. The model Kähler class used is 2F + S, whose square is 2, where F is the class of the fiber and S is the zero section. The added component is a chosen anti-self-dual matrix, so its relation to the Kähler class is a model choice.
The two plots of the spectrum against the section parameter are attached below.
Spectrum against the section angle θ, without the addition and for several values of ε, `plebanski_connection_section_k3.png`:
![43c90e851bce810b9fe9c7426b706b54_plebanski_connection_section_k3.png](../assets/43c90e851bce810b9fe9c7426b706b54_plebanski_connection_section_k3.png)
Spectrum against the parameter ε at θ = π/3 and φ = π/5, `plebanski_connection_section_k3_eps.png`:
![43c90e851bce81c788deeceaf6b8278a_plebanski_connection_section_k3_eps.png](../assets/43c90e851bce81c788deeceaf6b8278a_plebanski_connection_section_k3_eps.png)
Script `plebanski_connection_section_k3.py`. Notion saves the attached file as `plebanski_connection_section_k3.py.txt`:
[file: 43c90e851bce81c484d9dc64806553f0_plebanski_connection_section_k3.py.txt](../assets/43c90e851bce81c484d9dc64806553f0_plebanski_connection_section_k3.py.txt)
## 7. Working Hypothesis: Yang-Mills Spectrum from Connection Sections
**Working hypothesis, not verified numerically.**
- Plebański is the gravitational analogue of self-dual Yang–Mills: the same quadratic constraints on two-forms, and the same role of the connection.
- Penrose twistors carry self-dual Yang–Mills into holomorphic bundles.
- A section of the Plebański connection may choose a gauge group, and Yang–Mills gives the language in which this group speaks: su(3) ⊕ su(2) ⊕ u(1) as a subgroup of a larger sheaf of algebras on the twistor space of K3.
- The splitting of the eigenvalues of the section when the hidden Kähler classes are revived may correspond to the generations of fermions of the Standard Model. However, K3 does not give three generations out of the box. This is an open question.
This section records a working hypothesis. It has not been verified numerically.
## 8. Chirality Check: Non-Chiral Result
The script `plebanski_chiral_check.py` checked the chiral structure of the splitting of the eigenvalues of connection sections on the same elliptic K3, `y^2 = x^3 + (t^8 - 1) x + t^12`.
An eigenvalue with negative imaginary part was counted as a left mode, and an eigenvalue with positive imaginary part as a right mode. These names are fixed by the sign of the imaginary part.
The check covered 65 pairs of angles on the holonomy sphere of SU(2): 13 values of θ from 0 to π and 5 values of φ from 0 to 2π. The same 65 pairs were checked in each of the two cases, giving 130 rows in the full table.
At every angle there were two left modes and two right modes, and the difference was zero everywhere.
The result is **non-chiral** both without the addition of the hidden class and with the addition of the model Kähler class with parameter 0.5.
Without the addition, the imaginary parts of the eigenvalues are −1, −1, +1, +1. With the addition at parameter 0.5, they are −1.5, −0.5, +0.5, +1.5. The splitting into ±1.5i and ±0.5i preserves the symmetry with respect to zero.
**What this means.** In this implementation, the section gives a vector representation, not a chiral one. Chirality does not arise, but the question of another algebra or another embedding of the group remains open.
This is a model calculation. The script does not solve the Plebański equations.
Plot of the number of left and right modes against the angle, `plebanski_chiral_check.png`:
![43c90e851bce8190b00ec49f0f3daa38_plebanski_chiral_check.png](../assets/43c90e851bce8190b00ec49f0f3daa38_plebanski_chiral_check.png)
Full table, printed by the script to the console, `plebanski_chiral_check_table.txt`:
[file: 43c90e851bce8188b693f131b331006c_plebanski_chiral_check_table.txt](../assets/43c90e851bce8188b693f131b331006c_plebanski_chiral_check_table.txt)
Script `plebanski_chiral_check.py`. Notion saves the attached file as `plebanski_chiral_check.py.txt`:
[file: 43c90e851bce814589c5cf84120b8204_plebanski_chiral_check.py.txt](../assets/43c90e851bce814589c5cf84120b8204_plebanski_chiral_check.py.txt)
## 9. Working Hypothesis: Different Algebra for Chirality
**Working hypothesis. This is an open question and has not been verified numerically.**
In the current implementation with the algebra su(2) on the elliptic K3, chirality does not arise, and the section gives only a vector representation.
It is therefore worth trying a different algebra, for example su(3) or the direct sum su(3) ⊕ su(2) ⊕ u(1), and a different way of embedding the gauge group into the Plebański connection. The aim is to check whether a stable asymmetry between left and right modes appears.
Chirality in the Standard Model is a consequence of the embedding of the group, not a fit. Therefore, if the connection section generates the right algebra, the chiral structure should arise automatically.
This is an open question. It has not been verified numerically.
## 10. Chirality Check: su(3) and su(3)⊕su(2)⊕u(1) — Non-Chiral
Two algebras were checked on the same elliptic K3, `y^2 = x^3 + (t^8 - 1) x + t^12`.
An eigenvalue with negative imaginary part was counted as a left mode, and an eigenvalue with positive imaginary part as a right mode. The difference below is the number of right modes minus the number of left modes.
### su(3): eight generators
With the parametrization through CP², 80 sets of parameters were checked. The difference between left and right modes was −1 everywhere: two left modes and one right mode. The imaginary parts of the eigenvalues were −0.577350, −0.577350 and +1.154701. For this set, the script printed **chiral**.
However, this asymmetry is built into the parametrization. The parametrization through CP² is constructed from a projection onto a one-dimensional subspace, and the eigenvalues of this projection have the form 2/3, −1/3, −1/3.
Over 20000 random directions throughout su(3), the difference was −1 for 10039 directions and +1 for 9961 directions. Since the sign changes, the result is **non-chiral**.
### su(3) ⊕ su(2) ⊕ u(1): twelve generators
The matrices have size 6 × 6 and consist of blocks of sizes 3 × 3, 2 × 2 and 1 × 1.
Over a grid of 60 sets of parameters, the difference was +1 for 48 sets and −1 for 12 sets. The result is **non-chiral**.
Over 20000 random directions, the difference was −2 for 4929 directions, 0 for 10016 directions and +2 for 5055 directions. The result is **non-chiral**.
The sign of the difference depends on the sign of the coefficient of u(1). With coefficient +1, the u(1) generator gives one right mode; with coefficient −1, it gives one left mode.
### Conclusion
Both calculations are model calculations. They do not solve the Plebański equations, and the relation of these matrices to the elliptic K3 is not computed.
There is no stable chirality in either algebra.
**Note.** This confirms that the problem is not in the particular algebra su(2), but in the approach: in this implementation, the connection section does not generate a chiral structure.
### su(3): plot, table and script
Plot `plebanski_chiral_check_su3.png`:
![43c90e851bce815baa13ff2ce68fa191_plebanski_chiral_check_su3.png](../assets/43c90e851bce815baa13ff2ce68fa191_plebanski_chiral_check_su3.png)
Full table `plebanski_chiral_check_su3_table.txt`:
[file: 43c90e851bce8159a692e9416796bb1f_plebanski_chiral_check_su3_table.txt](../assets/43c90e851bce8159a692e9416796bb1f_plebanski_chiral_check_su3_table.txt)
Script `plebanski_chiral_check_su3.py`. Notion saves the attached file as `plebanski_chiral_check_su3.py.txt`:
[file: 43c90e851bce8191823fccec850ae4fb_plebanski_chiral_check_su3.py.txt](../assets/43c90e851bce8191823fccec850ae4fb_plebanski_chiral_check_su3.py.txt)
### su(3) ⊕ su(2) ⊕ u(1): plot, table and script
Plot `plebanski_chiral_check_su3_su2_u1.png`:
![43c90e851bce814a987af6fb3266198c_plebanski_chiral_check_su3_su2_u1.png](../assets/43c90e851bce814a987af6fb3266198c_plebanski_chiral_check_su3_su2_u1.png)
Full table `plebanski_chiral_check_su3_su2_u1_table.txt`:
[file: 43c90e851bce81f3a6a1fac6e2cb1323_plebanski_chiral_check_su3_su2_u1_table.txt](../assets/43c90e851bce81f3a6a1fac6e2cb1323_plebanski_chiral_check_su3_su2_u1_table.txt)
Script `plebanski_chiral_check_su3_su2_u1.py`. Notion saves the attached file as `plebanski_chiral_check_su3_su2_u1.py.txt`:
[file: 43c90e851bce81a39443e76f706e5e91_plebanski_chiral_check_su3_su2_u1.py.txt](../assets/43c90e851bce81a39443e76f706e5e91_plebanski_chiral_check_su3_su2_u1.py.txt)
