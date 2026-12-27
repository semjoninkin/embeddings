# KMS states: Landau levels and Virasoro

`[027] KMS states: Landau levels and Virasoro` (`43b90e85`)

*Translated from `[027] KMS states: Landau levels and Virasoro` (`43b90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

## Starting context

1. **Landau levels:** the physical spectrum $E_n = \hbar\omega_c\left(n + \frac{1}{2}\right)$ ($n = 0, 1, 2, \dots$) with real energies (in joules).
2. **KMS states (Kubo–Martin–Schwinger):** equilibrium quantum states at inverse temperature $\beta$ that satisfy the KMS condition with respect to the time evolution / Tomita–Takesaki modular flow $\sigma_t$. In the context of the discussion, the connection with the modular group $\mathrm{SL}(2, \mathbb{Z})$ is considered — the same group as the cusps on the diagram. *(Technical clarification: the Tomita–Takesaki flow itself is a one-parameter group* $\sigma_t \cong \mathbb{R}$*, while* $\mathrm{SL}(2, \mathbb{Z})$ *acts on the modular parameter of the torus* $\tau = i\beta/(2\pi)$ *in the partition functions of KMS states in 2D CFT.)*
3. **Working hypothesis (the third, physical path):** if Landau levels generate a KMS structure, then the bridge from the physical spectrum to the modular group goes through quantum thermodynamics, and not through the geometric inversion of a cusp.
4. **Connection with the Virasoro algebra:** the central charge $c$ and the conformal weight $h$ parametrize the representations; a KMS state on the Virasoro algebra is a state satisfying the KMS condition with respect to the Hamiltonian $L_0 - c/24$ (the partition function is given by the characters $\chi_{c,h}(\tau) = \mathrm{Tr}\,q^{L_0 - c/24}$).
5. **Open questions:**
    - How exactly does the spectrum of Landau levels induce a KMS state?
    - What is the connection with the zeroth Landau level ($n = 0$) and negative temperature (an analogue of the inversion of a cusp)?
    - Can a specific value of $c$ or of the level $k$ be derived from the KMS condition (or from the modular invariance of the KMS partition function)?

## BREAKTHROUGH: the partition function of Landau levels = the Virasoro fermion character ($c = 1/2$)

*(Status:* ***BREAKTHROUGH****, confirmed numerically to an accuracy of* $10^{-31}$*,* `mpmath`*, 30 digits,* `/workspace/kms_landau_check.py`*.)*

- **Construction:** for the half-integer spectrum of Landau levels $E_n = \hbar\omega\left(n + \frac{1}{2}\right)$ ($\hbar\omega = 1$, $n = 0, 1, 2, \dots$) at the modular parameter $\tau = \frac{i\beta}{2\pi}$ ($q = e^{2\pi i\tau} = e^{-\beta}$), the grand canonical KMS partition function with the Casimir vacuum factor $q^{-c/24} = q^{-1/48}$ has the form: $\chi_{\mathrm{NS}}(\tau) = q^{-1/48}\prod_{n=0}^{\infty}\left(1 + q^{n + 1/2}\right) = \sqrt{\frac{\theta_3(\tau)}{\eta(\tau)}}$.
- **Coincidence with Virasoro (**$c = 1/2$**):** this KMS partition function literally coincides with the character of the free chiral NS fermion of the Virasoro algebra at central charge $c = \frac{1}{2}$ (the Ising model).
- **Numerical check of the** $S$**-inversion** $\tau \mapsto -1/\tau$ **(**$\beta \mapsto 4\pi^2/\beta$**, temperature inversion):**
    - $\beta = 1$ ($\tau \approx 0.159155i$): $\chi_{\mathrm{NS}}(\tau) = \chi_{\mathrm{NS}}(-1/\tau) = 2.2761081577149789$, discrepancy $0.0$;
    - $\beta = 2$ ($\tau \approx 0.318310i$): $\chi_{\mathrm{NS}}(\tau) = \chi_{\mathrm{NS}}(-1/\tau) = 1.50875565047727393$, discrepancy $1.97 \times 10^{-31}$;
    - $\beta = 4$ ($\tau \approx 0.636620i$): $\chi_{\mathrm{NS}}(\tau) = \chi_{\mathrm{NS}}(-1/\tau) = 1.23711650867659449$, discrepancy $3.94 \times 10^{-31}$;
    - $\beta = 2\pi$ ($\tau = i$): $\chi_{\mathrm{NS}}(\tau) = \chi_{\mathrm{NS}}(-1/\tau) = 2^{1/4} \approx 1.18920711500272107$, discrepancy $0.0$.
- **Modular subgroup:** together with $T^2: \tau \mapsto \tau + 2$ ($|\chi_{\mathrm{NS}}(\tau + 2)| = |\chi_{\mathrm{NS}}(\tau)|$, phase $e^{-2\pi i/24}$) this gives invariance under the congruence subgroup $\Gamma_\theta \subset \mathrm{SL}(2, \mathbb{Z})$ **of index** $3$ (and a 3-dimensional representation of the whole $\mathrm{SL}(2, \mathbb{Z})$ on the triple of spin structures $\mathrm{NS}, \widetilde{\mathrm{NS}}, \mathrm{R}$).
- **Key conclusion:** the central charge $c = \frac{1}{2}$ (the exponent $q^{-1/48}$) **is not built into the construction from outside, but is forced by the** $S$**-invariance itself** of the KMS partition function of the half-integer spectrum of Landau levels.

## Tomita–Takesaki modular flow: the honest result

- **Fermi–Dirac occupation numbers** $\omega_\beta(a_n^\dagger a_n) = \frac{1}{e^{\beta E_n} + 1}$ **(**$n = 0 \dots 9$**):**
    - $n = 0$ ($E_0 = 0.5$): $\beta=1 \to 0.377540668798$, $\beta=2 \to 0.268941421370$, $\beta=4 \to 0.119202922022$;
    - $n = 1$ ($E_1 = 1.5$): $\beta=1 \to 0.182425523806$, $\beta=2 \to 0.047425873178$, $\beta=4 \to 0.002472623157$;
    - $n = 2$ ($E_2 = 2.5$): $\beta=1 \to 0.075858180021$, $\beta=2 \to 0.006692850924$, $\beta=4 \to 4.539787 \times 10^{-5}$;
    - $n = 3$ ($E_3 = 3.5$): $\beta=1 \to 0.029312230751$, $\beta=2 \to 9.110512 \times 10^{-4}$, $\beta=4 \to 8.315280 \times 10^{-7}$;
    - $n = 9$ ($E_9 = 9.5$): $\beta=1 \to 7.484623 \times 10^{-5}$, $\beta=2 \to 5.602796 \times 10^{-9}$, $\beta=4 \to 3.139133 \times 10^{-17}$.
- **The KMS condition and the operator** $\Delta_n$**:** on the CAR algebra $\{a_n, a_n^\dagger\} = I$ the standard KMS condition $\omega_\beta(A\,\alpha_{i\beta}(B)) = \omega_\beta(B\,A)$ holds to an accuracy of $1.97 \times 10^{-31}$ for all $n = 0 \dots 9$ and $\beta = 1, 2, 4$. The Tomita–Takesaki modular operator on the GNS space of mode $n$ is $\Delta_n = \mathrm{diag}(1, e^{\beta E_n}, e^{-\beta E_n}, 1)$; for $n = 0, \beta = 1$: $\Delta_0 = \mathrm{diag}(1,\; 1.648721271,\; 0.6065306597,\; 1)$.
- **The flow group vs** $\mathrm{SL}(2, \mathbb{Z})$**:** the modular flow consists of the phase rotations $\alpha_t(a_n) = e^{-it E_n} a_n$ with period $4\pi$ ($\alpha_{2\pi} = (-1)^F$); it generates an **abelian compact group** $\mathrm{U}(1)$, and **not** $\mathrm{SL}(2, \mathbb{Z})$. That is, the thermodynamic flow by itself does not give the modular group — **the bridge to** $\mathrm{SL}(2, \mathbb{Z})$ **and Virasoro goes through the KMS partition function, not through the flow**.

## The Pauli principle and 24 fermions → $c = 12$

- **One free fermion (**$c = 1/2$**):** the KMS spectrum of Landau levels gives $c = \frac{1}{2}$, and this value is not built in from outside but is forced by the $S$-invariance of the partition function. The Pauli principle is preserved: on the CAR algebra each level $E_n = n + \frac{1}{2}$ has occupation numbers $0$ or $1$.
- **24 independent free fermions (c = 12):** if one takes 24 independent free fermions (each with its own KMS state on the CAR algebra), the total central charge is: c = 24 × 1/2 = 12.
- **Bridge to the Leech lattice** $\Lambda_{24}$**:**
    - $12$ is exactly the modular weight of the theta series of the Leech lattice $\Theta_{\Lambda_{24}} = E_{12} - \frac{65520}{691}\Delta$, and half of $24$ (the number of transverse dimensions of the bosonic string, $26 - 2$ ghosts).
    - *(Technical note from the literature: the theory of* $24$ *free chiral fermions with* $c = 12$ *after* $\mathbb{Z}_2$*-orbifolding literally gives Duncan’s superalgebra* $V^{f\natural}$ *—* ***Conway Moonshine*** *with automorphism group* $\mathrm{Co}_0$*, while* $24$ *complex /* $48$ *Majorana fermions give* $c = 24$*.)*
- **Open question:** how exactly the $24$ copies of the CAR algebra are glued together (through a $\mathbb{Z}_2$-orbifold / spin structure) into a single construction acting on $\Lambda_{24}$.
- **Clarification of terminology and the origin of the Monster:**
    - From $24$ free fermions with $c = 12$, Duncan’s superalgebra $V^{f\natural}$ with symmetry group $\mathrm{Co}_0$ **(the Conway group)** grows through a $\mathbb{Z}_2$-orbifold — this is **Conway Moonshine**, not the Monster itself directly.
    - **Monstrous Moonshine** (the connection of the $j$-invariant with the dimensions of representations of the Monster group $\mathbb{M}$, the Conway–Norton conjectures proved by Borcherds) arises at the **next level** ($c = 24$, the Frenkel–Lepowsky–Meurman construction $V^\natural$ as a $\mathbb{Z}_2$-orbifold of the bosonic theory on $\Lambda_{24}$).
    - **Chain of origin:** Pauli principle + KMS spectrum of Landau levels → 24 fermions (c = 12) → Duncan’s superalgebra with group Co₀ → (c = 24, FLM / Conway–Norton) → Monster 𝕄.
    - At the current step ($c = 12$) it is precisely the **Conway group** $\mathrm{Co}_0$ that has grown, while the Monster $\mathbb{M}$ is the next link of the chain.

### Step 1: Conway ($c = 12$)

- **Input:** Pauli principle + KMS spectrum of Landau levels ($c = \frac{1}{2}$ per free fermion) $\to$ $24$ independent free fermions ($c = 24 \times \frac{1}{2} = 12$).
- **Construction:** through a $\mathbb{Z}_2$-orbifold, Duncan’s superalgebra $V^{f\natural}$ with symmetry group $\mathrm{Co}_0$ **(the Conway group)** grows — Conway Moonshine.
- **Status:** this is the current result of the chain (tied to the weight $12$ of the theta series $\Theta_{\Lambda_{24}}$).

### Step 2: Monster ($c = 24$)

- **Transition to** $c = 24$**:** $24$ bosonic modes (the transverse dimensions of the bosonic string: $26 - 2 = 24$) on the Leech lattice $\Lambda_{24}$.
- **Construction:** through the Frenkel–Lepowsky–Meurman $\mathbb{Z}_2$-orbifold ($V^\natural$) and the Conway–Norton moonshine construction (proved by Borcherds), the **Monster** $\mathbb{M}$ itself grows out of $\mathrm{Co}_0$.
- **Where Monstrous Moonshine arises:** the connection of the $j$-invariant with the dimensions of representations of the Monster group arises precisely at this step.
- **Summary sequence:** Step 1: Pauli + 24 fermions → c = 12 → Co₀ (Duncan’s superalgebra). Step 2: c = 24 → Monster 𝕄 (Monstrous Moonshine).

## Script: KMS partition function of Landau levels and $S$-invariance

**Script.** The embedded Python script of the original page is kept as a separate file: [`kms_landau_check.py`](./artifacts/kms_landau_check.py). It computes, with `mpmath` (30 digits), the Fermi–Dirac occupation numbers of the Landau levels $E_n = n + 1/2$ for $n = 0 \dots 9$ at $\beta = 1, 2, 4$, checks the CAR relations and the KMS condition on the CAR algebra, prints the diagonal of the Tomita–Takesaki modular operator $\Delta_0$ for $n = 0$, $\beta = 1$, and checks the $S$-invariance $\chi_{\mathrm{NS}}(\tau) = \chi_{\mathrm{NS}}(-1/\tau)$ and the $T^2$ relation for $\tau = i\beta/(2\pi)$ at $\beta = 1, 2, 4, 2\pi$. The numerical results recorded on the original page are kept above as reported there.

[`kms_landau_check.py`](./artifacts/kms_landau_check.py)
