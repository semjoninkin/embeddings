# KMS energy states

Check of claims about KMS states and the energy of operations (31.10.2026). Related page: “[KMS states and p-adic structures](../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md)”.
Legend: ✅ established in the literature · 🔶 published analogy · 🌀 the interpretation of this work (not verified) · ❌ not found · ⚠️ in the formulation of this work, but contradicts standard facts
## 1. Definition of a KMS state
✅ C\*-dynamical system $(\mathfrak{A},\alpha)$. A state $\varphi$ is $(\alpha,\beta)$-KMS if for any $A,B$ there exists a function $F_{A,B}(z)$, analytic in the strip $0<\operatorname{Im} z<\beta$, continuous and bounded on its closure, with boundary values $F_{A,B}(t)=\varphi(A\,\alpha_t(B))$ and $F_{A,B}(t+i\beta)=\varphi(\alpha_t(B)\,A)$. (Bratteli–Robinson vol. 2, §5.3; Haag–Hugenholtz–Winnink 1967.)
✅ Finite-dimensional example: the Gibbs state $\varphi(X)=\mathrm{Tr}(e^{-\beta H}X)/Z$ is the unique KMS state on $B(\mathcal H)$.
✅ KMS states = a generalization of Gibbs states to infinite systems (the thermodynamic limit).
## 2. The KMS condition (formula)
✅ Correct form (for analytic $B$): $\varphi(A\,\alpha_{i\beta}(B))=\varphi(BA)$, equivalently $\varphi(A\,\alpha_t(B))=\varphi(\alpha_{t-i\beta}(B)\,A)$ — with $\alpha_t(B)=e^{itH}Be^{-itH}$.
⚠️ The version of this work: $\varphi(A\,\alpha_t(B))=\varphi(\alpha_{t+i\beta}(B)\,A)$. Under the standard convention it is incorrect (sign). Numerical check of the Gibbs state ($4\times4$, random $H,A,B$): the version with $t-i\beta$ holds (error \~$10^{-15}$), the version with $t+i\beta$ does not.
🔶 The version of this work is correct under the reverse convention $\alpha_t(B)=e^{-itH}Be^{itH}$ (or with $\beta\to-\beta$). This work also conflates the argument of the function $F$ with the argument of $\alpha$: in the standard notation the shift $t+i\beta$ is on $F$, not on $\alpha$.
## 3. Generator of the dynamics $\alpha_t$
⚠️ “$\alpha_t=e^{itH}$” is imprecise: $\alpha_t$ is an automorphism of the algebra, not a unitary operator.
✅ Correctly: $\alpha_t(B)=e^{itH}Be^{-itH}$; the generator is the derivation $\delta(B)=i[H,B]$.
✅ In infinite systems $H$ does not lie in the algebra; in the GNS representation of a KMS state the dynamics is implemented by the unitary group $e^{itL}$, where $L$ is the “Liouvillean” (relative Hamiltonian), $L\Omega=0$; $L$ is not bounded from below.
## 4. “Cost of an operation” $\varphi(A^*A)$ and $\varphi(A^*HA)-\varphi(H)$
⚠️ $\varphi(A^*A)=\|\pi(A)\Omega\|^2$ (GNS) is a norm/probability weight; for a Kraus operator, the probability of the outcome. This is not an energy; calling it the “expected energy of the operator $A$” is incorrect.
⚠️ $\varphi(A^*HA)-\varphi(H)$ — without normalization it is not a change of energy. The state after the operation: $\varphi_A(X)=\varphi(A^*XA)/\varphi(A^*A)$, hence
$\Delta E=\dfrac{\varphi(A^*HA)}{\varphi(A^*A)}-\varphi(H)$ (for a single outcome), or $\sum_i\varphi(K_i^*HK_i)-\varphi(H)$ for a channel $\{K_i\}$, $\sum K_i^*K_i=1$.
✅ For unitary $A=U$ the formula of this work coincides with the correct one ($\varphi(U^*U)=1$). This is the definition of work in Pusz–Woronowicz and for ergotropy.
⚠️ Example (numerical): $A=|g\rangle\langle e|$ (downward transition). The unnormalized difference $>0$, the normalized one $<0$ — the sign can flip.
✅ In infinite systems $\varphi(H)$ is usually not defined; one uses the energy difference via the generator (energy relative to $\varphi$).
## 5. Negative energy and passivity
✅ Pusz–Woronowicz (1978): KMS states for $\beta\ge0$ and ground states are completely passive: for any unitary cyclic operation $\varphi(U^*HU)-\varphi(H)\ge0$. Work cannot be extracted by a cyclic unitary operation. Only such states are completely passive.
✅ Ergotropy (Allahverdyan–Balian–Nieuwenhuizen 2004): the maximal work extractable by unitary cycles; for passive/Gibbs states = 0.
✅ Without feedback (unital operations) one cannot exceed the ergotropy bound; with measurement + feedback the energy of the system can decrease, but the cost lies in information/memory erasure, and the second law is preserved (Koshihara–Yuasa, arXiv:2303.04977; Erez, arXiv:1011.1020).
⚠️ “Levels go negative → a downward transition gives a negative $\varphi$ → energy is released”: (i) KMS is invariant under $H\to H+c$, the sign of the levels is not physically important — differences are; (ii) for a KMS state and unitary operations energy cannot be released (passivity); (iii) a downward transition releases energy only if the initial state is not passive (the population is inverted) or under a non-unitary operation with feedback.
✅ KMS states for $\beta<0$ (negative temperature) are possible mathematically, for $H$ bounded from above (e.g., finite-dimensional, spins); physically exotic. Ground states are the limit $\beta\to\infty$.
🌀 The interpretation “negative energy as a resource” within the KMS framework is not confirmed.
## 6. Connection with Landau levels
✅ Landau Hamiltonian: $H=\hbar\omega_c(a^\dagger a+\tfrac12)$, the levels are positive but infinitely degenerate.
✅ R. Correa da Silva, arXiv:2012.07643: KMS states for Landau levels; because of the infinite degeneracy $e^{-\beta H}$ is not trace class, there is no faithful normal KMS state (no cyclic and separating vector); the thermodynamic limit from a box (in the spirit of HHW) is not normal; an extension of KMS via singular (Dixmier) states is proposed.
✅ Quantum Hall effect: Kubo/Kubo–Středa formulas for magnetic Schrödinger operators via noncommutative integration (Bellissard; Dombrowski–Germinet, arXiv:1103.5498) — an equilibrium Fermi state, the connection with KMS is indirect.
❌ Works linking KMS + Landau levels + “negative energy / energy release” were not found.
🌀 The link “Landau levels → negative energy → energy of an operation” is the interpretation of this work.
## 7. Sources
- O. Bratteli, D. W. Robinson, Operator Algebras and Quantum Statistical Mechanics 2, §5.3 (KMS-States), Def. 5.3.1.
- R. Haag, N. M. Hugenholtz, M. Winnink, Commun. Math. Phys. 5, 215–236 (1967).
- W. Pusz, S. L. Woronowicz, Passive states and KMS states for general quantum systems, Commun. Math. Phys. 58, 273–290 (1978).
- C.-A. Pillet, lecture notes “KMS states” (Gibbs → KMS, $\beta<0$).
- A. E. Allahverdyan, R. Balian, Th. M. Nieuwenhuizen, Maximal work extraction from quantum systems, arXiv:cond-mat/0401574 (EPL 67, 565, 2004).
- K. Koshihara, K. Yuasa, Quantum Ergotropy and Quantum Feedback Control, arXiv:2303.04977.
- N. Erez, Thermodynamics of quantum measurements, arXiv:1011.1020.
- R. Correa da Silva, Modular Structures on Trace Class Operators… (Landau levels), arXiv:2012.07643.
- N. Dombrowski, F. Germinet, Linear response theory for random Schrödinger operators…, arXiv:1103.5498.
## Pairwise connections: Hawking flux, KMS, Landau levels
Verified search, 2026-10-31.
### 1. KMS ↔ Hawking flux
- ✅ The Hartle–Hawking–Israel state is KMS at $\beta=2\pi/\kappa$ (Sanders, arXiv:1310.5537).
- ✅ The Unruh state has been rigorously constructed (Dappiaggi–Moretti–Pinamonti, arXiv:0907.1034).
- ✅ The Hawking flux is an incoming flux of negative energy at the horizon, positive at infinity (Israel, arXiv:1504.02419).
- ✅ The modular flow of the Rindler wedge coincides with the boost — standard algebraic QFT.
### 2. KMS ↔ Landau levels
- ✅ Because of the infinite degeneracy of the Landau levels there is no ordinary KMS state; there is a generalization (arXiv:2012.07643).
- ❌ No direct connection of KMS with Landau levels was found.
### 3. Hawking flux ↔ Landau levels
- 🔶 Only analogues: a thermal spectrum from an analogue horizon in the quantum Hall effect (Stone, arXiv:1209.2317).
- 🔶 The inverted oscillator on the lowest Landau level corresponds to the Rindler Hamiltonian (arXiv:2012.09875).
- ✅ In the $AdS_2\times S^2$ geometry the extremal horizon has lowest Landau levels (hep-th/0412179), but there is no temperature there.
- ❌ No direct connection.
### 4. All three together
- ❌ Not linked in any work found.
### 5. Hypothesis
- 🌀 The boost generator corresponds to the inverted oscillator on the lowest Landau level, the boost gives KMS, and the flux goes as an anomalous current on the edge. Not in the literature.
## Surface gravity, minimal surfaces, dynamics
### 1. Kappa for Schwarzschild
- ✅ $\kappa = c^4/(4GM)$ — the acceleration (at infinity) needed to stay stationary near the horizon.
- ✅ Hawking temperature $T = \hbar\kappa/(2\pi c k_B)$. The larger the mass, the smaller $\kappa$ and the colder the hole.
### 2. Horizon and minimal surfaces
- ✅ In a spatial slice $t=\text{const}$ of Schwarzschild, the throat (the bifurcation sphere, the Einstein–Rosen bridge) is a minimal surface: the first variation of the area is zero.
- ⚠️ In the formulation of this work: “the area does not decrease under any bulging”. Standardly: for a minimal surface the first variation of the area = 0; non-decrease under small deformations is stability (second variation ≥ 0), a separate condition. In spacetime the horizon is a marginally trapped surface, not a minimal one. Non-decrease of the horizon area in time is Hawking’s area theorem (classically; violated under Hawking radiation).
- ⚠️ “The second variation of the area gives κ” — this is not how it is formulated in the standard literature. κ is defined via the Killing vector: $\xi^b\nabla_b\xi^a = \kappa\,\xi^a$ on the horizon. A connection of κ with the horizon geometry exists via the first law $dM = \frac{\kappa}{8\pi}dA + \dots$ (in units $G=c=1$).
- 🌀 Kappa as the curvature of a minimal surface, written as a temperature — the interpretation of this work.
### 3. Dynamics (the caveat of this work)
- ⚠️ Schwarzschild is static and does not provide enough dynamics.
- ✅ Kerr ($G=c=1$): $\kappa = \sqrt{M^2-a^2}\,/\,\bigl(2M(M+\sqrt{M^2-a^2})\bigr)$; as $a\to M$ (the extremal case) $\kappa\to 0$.
- 🔶 For dynamical horizons (e.g., Vaidya) there is no unique definition of κ: one uses instantaneous / trapped horizons (isolated horizons of Ashtekar–Krishnan, trapping horizons of Hayward); different definitions give different κ.
- Open question: how κ behaves for a moving horizon and how this matches the Hawking flux.
### 4. Hypothesis
- 🌀 The minimal surface is the boundary where a ball on the outside becomes a tube on the inside; kappa is the cost of crossing this boundary. Not from the literature.
## Wilson loops, Landau levels, thermal states
Search results, 2026-10-31 (from arXiv abstracts).
### 1. Wilson loops and Landau levels
- ✅ In the quantum Hall effect, filling 1/n corresponds to the Laughlin liquid via noncommutative Chern–Simons theory (Susskind, hep-th/0101029).
- ✅ In the Hofstadter model, the eigenvalues of the Wilson loop of the Berry connection give the Wannier centers, and the shift equals the sum of the Chern numbers (arXiv:1201.0733).
- ✅ In QED in a strong field, the Wilson loop on the lowest Landau level gives the Coulomb potential (arXiv:0705.4384).
- 🌀 The classical works on loops around quasiparticles and braiding phases (Witten 1989, Wen, Lopez–Fradkin) were not opened — not verified.
### 2. Wilson loops and thermal states
- ✅ The Polyakov loop is a thermal Wilson loop; in AdS/CFT it was computed by Rey–Theisen–Yee (hep-th/9803135) and Brandhuber et al. (hep-th/9803137).
- ✅ On the worldsheet of the string describing a quark, a horizon with Hawking or Unruh radiation arises (arXiv:1102.1073, arXiv:0804.1343).
- 🌀 The periodicity of Euclidean time for the Polyakov loop is essentially the KMS condition, but no explicit formulation via KMS was found.
- ❌ KMS states on algebras of Wilson loops were not found.
### 3. Closest intersection of all three topics
- ✅ KMS states of the Landau Hamiltonian have been studied (arXiv:2012.07643), but there are no Wilson loops there.
- ❌ No direct link Wilson loop + Landau level + KMS was found.
