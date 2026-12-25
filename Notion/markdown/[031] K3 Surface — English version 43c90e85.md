# [031] K3 Surface — English version

## Holomorphic 2-form and Ricci-flat metric on K3
- **Geometry of K3:** a compact Calabi–Yau manifold of complex dimension $2$ (real dimension $4$) with holonomy group $\mathrm{SU}(2) = \mathrm{Sp}(1)$ (hyperkähler structure).
- **Holomorphic 2-form** $\Omega$**:** on K3 there exists a unique (up to a nonzero constant) nowhere-vanishing holomorphic 2-form $\Omega \in H^{2,0}(\mathrm{K3}, \mathbb{C})$.
- **Yau's theorem (1978):** for any given Kähler class $[\omega]$ there exists a unique Ricci-flat (hyperkähler) metric $g$, whose volume form is fixed by $\Omega$ through the complex Monge–Ampère equation: $\omega^2 = c\,\Omega \wedge \bar{\Omega}$.
- **Hyperkähler triple and the Torelli theorem:** the real and imaginary parts of $\Omega$ together with the Kähler form $\omega$ form a triple of symplectic forms $(\omega_I, \omega_J, \omega_K)$ — a whole sphere $S^2$ of complex structures. The periods of $\Omega$ in the lattice $H^2(\mathrm{K3}, \mathbb{Z}) \cong E_8(-1)^{\oplus 2} \oplus U^{\oplus 3}$ uniquely fix the complex structure of K3.
- **Open problem:** an explicit analytic closed-form expression for the smooth Ricci-flat metric on K3 is still unknown.
## Kummer limit ($T^4 / \mathbb{Z}_2$) and Eguchi–Hanson metrics
- **Kummer construction:** take a flat four-dimensional torus $T^4$ and quotient it by the involution $z \mapsto -z$ ($T^4 / \mathbb{Z}_2$). This orbifold has exactly $16$ fixed singular points of type $\mathbb{C}^2 / \mathbb{Z}_2$ ($A_1$ singularities).
- **Smoothing:** into each of the $16$ singular points one glues a gravitational instanton — the asymptotically locally Euclidean (ALE) **Eguchi–Hanson** metric (the blow-up of the point into a sphere $\mathbb{CP}^1 = S^2$). In the limit of small gluing regions, this gives an explicit asymptotic approximation of the smooth Ricci-flat metric on K3.
- **Modern approaches:** there are also constructions of the K3 metric through elliptic fibrations with instanton corrections (Gaiotto–Moore–Neitzke; Kachru–Tripathy–Zimet), and numerical approximations.
## Parallel with Eskin–Okounkov
- **An honest difference in dimension:** the work of Eskin–Okounkov (*Invent. Math.* 2001) concerns complex dimension $1$ (real 2D flat surfaces with a holomorphic 1-form $\omega$ and branched covers of the two-dimensional torus $T^2$), whereas K3 has complex dimension $2$ (a real 4D surface with a holomorphic 2-form $\Omega$, and the resolved quotient of the four-dimensional torus $T^4 / \mathbb{Z}_2$ in the Kummer limit).
- **Structural kinship:** these are not literally the same object, but the next floor of the same architecture — a quotient of a flat torus with singular points / conical defects, a nowhere-vanishing top-degree holomorphic form governing the geometry, and a modular / quasimodular counting of curves.
## The Yau–Zaslow formula and the connection with $24$ and the Leech lattice
- **Counting rational curves on K3 (Yau–Zaslow, proved by Beauville and Bryan–Leung):** the generating function for the number of rational curves $n_g$ on the K3 surface is given by the inverse of Ramanujan's discriminant form: $\sum_{g \ge 0} n_g q^{g-1} = \frac{1}{\Delta(\tau)} = \frac{1}{\eta(\tau)^{24}} = q^{-1} \prod_{k=1}^{\infty} (1 - q^k)^{-24}$.
- **Connection with the chain:** here $\eta(\tau)^{24}$ appears again — exactly the same $24$-dimensional modular function of weight $12$ as in the theta series of the Leech lattice $\Theta_{\Lambda_{24}}$, the bosonic string ($26 - 2 = 24$), and the Conway group $\mathrm{Co}_0$ (through the Mukai–Kondo symmetries on K3).
## 1. 2026 update: explicit convergent representation of the Kummer metric (Fu–Xiao–Yau)
- **Source:** Jixiang Fu, Yunyang Xiao, Shing-Tung Yau, *Explicit Ricci-flat Metrics on Kummer K3 Surfaces* ([arXiv:2610.11077](https://arxiv.org/abs/2610.11077), October 2026).
- **What is new:** for the first time, a convergent explicit representation has been constructed for the Ricci-flat Kähler metrics guaranteed by the Calabi–Yau theorem, in a one-parameter family of classes on a fixed Kummer K3 surface.
- **Mechanism:** an explicit radial background gives a normalized residual of the Monge–Ampère equation of order $O(a^4)$; the scalar Green operator $G_a$ is written through periodic Ewald kernels, radial kernels, Schur complements, and convergent Neumann series, and the corrections are defined recursively by the quadratic term of the Monge–Ampère equation (convergence parameter of order $a^2$).
- **Related 2026 work:** Benjamin Shackleton, *A Calabi-Yau Metric on the Kummer Surface* ([arXiv:2605.02046](https://arxiv.org/abs/2605.02046), May 2026) — explicit Donaldson gluing via Eguchi–Hanson metrics and the Gibbons–Hawking ansatz.
## 2. Mathieu Moonshine ($M_{24}$), the elliptic genus of K3 ($c = 6$), and the connection with Conway Moonshine
- **Elliptic genus of K3:** a weak Jacobi form of weight $0$ and index $1$, given through Jacobi theta functions: $Z_{\mathrm{K3}}(\tau, z) = 8\bigl((\theta_2(\tau, z)/\theta_2(\tau, 0))^2 + (\theta_3(\tau, z)/\theta_3(\tau, 0))^2 + (\theta_4(\tau, z)/\theta_4(\tau, 0))^2\bigr)$. At $z = 0$ it gives the Euler characteristic $Z_{\mathrm{K3}}(\tau, 0) = 24 = \chi(\mathrm{K3})$.
- **Mathieu Moonshine (Eguchi–Ooguri–Tachikawa 2010; proved by Gannon 2016):** decomposing $Z_{\mathrm{K3}}(\tau, z)$ into characters of the $N = 4$ superconformal algebra with central charge $c = 6$ produces a mock modular form of weight $1/2$: $H(\tau) = q^{-1/8}(-2 + 90q + 462q^2 + 1540q^3 + 4554q^4 + 11592q^5 + \dots)$, where the coefficients $A_n$ are sums of dimensions of irreducible representations of the sporadic Mathieu group $M_{24} \subset \mathrm{Co}_0$.
- **Recent work 2025–2026:**
    - Budzik, Taormina, Ungureanu, Wendland, *Tracking the symmetries of* $\mathbb{Z}_3$*-orbifold K3s within the Mathieu groups* ([arXiv:2504.16248v2](https://arxiv.org/html/2504.16248v2), June 2026) — embedding of symplectic automorphisms of orbifold K3s into $M_{12}$ and $M_{24}$.
    - Angius, Giaccari et al., *K3 sigma models and Mathieu moonshine* ([arXiv:2508.03612](https://arxiv.org/pdf/2508.03612), August 2025) — a direct connection between the symmetries of the K3 sigma model and **topological defects in the Conway Moonshine module** $V^{f\natural}$ ($\mathrm{Co}_0$, $c = 12$).
- **Ladder of central charges:** K3 ($c = 6$, $M_{24}$) → 24 fermions / Duncan superalgebra ($c = 12$, $\mathrm{Co}_0$) → bosonic Leech lattice / FLM ($c = 24$, Monster 𝕄).
## 3. Script: numerical verification of the Yau–Zaslow formula and the $M_{24}$ coefficients (30 digits)
```python
"""
K3 Surface numerical verification (mpmath, 30 digits):
  1) Yau-Zaslow generating function 1 / Delta(tau) = 1 / eta(tau)^24:
     - exact integer curve counts n_g (g = 0..10) from Euler pentagonal inversion,
     - modular S-transformation Delta(-1/tau) = tau^12 * Delta(tau) to 30+ digits.
  2) Elliptic genus of K3 & Mathieu Moonshine (M_24, c = 6 N = 4 SCFT):
     - Z_K3(tau, z) = 8 * sum_{i=2,3,4} (theta_i(tau, z) / theta_i(tau, 0))^2,
     - Euler characteristic Z_K3(tau, 0) = 24,
     - Extraction of mock modular form H(tau) = q^(-1/8)*(-2 + sum_{n>=1} A_n q^n)
       from Z_K3(tau, z) = 24 * ch_{1/4,0}(tau, z) + H(tau) * theta_1(tau, z)^2 / eta(tau)^3,
       verifying z-independence to 30+ digits and recovering the M_24 multiplicities
       A_1 = 90, A_2 = 462, A_3 = 1540, A_4 = 4554, A_5 = 11592.
"""
import mpmath as mp

mp.mp.dps = 40  # 40 internal digits, report 30 digits


def pentagonal_phi_series(N):
    c = [mp.mpf(0)] * (N + 1)
    k = 0
    while True:
        added = False
        for kk in ([0] if k == 0 else [k, -k]):
            e = kk * (3 * kk - 1) // 2
            if e <= N:
                c[e] += mp.mpf(-1) ** kk
                added = True
        if not added:
            break
        k += 1
    return c


def series_mul(a, b, N):
    out = [mp.mpf(0)] * (N + 1)
    for i in range(N + 1):
        if a[i] == 0:
            continue
        for j in range(N + 1 - i):
            out[i + j] += a[i] * b[j]
    return out


def series_pow(a, p, N):
    res = [mp.mpf(0)] * (N + 1)
    res[0] = mp.mpf(1)
    base = a[:]
    while p > 0:
        if p & 1:
            res = series_mul(res, base, N)
        p >>= 1
        if p:
            base = series_mul(base, base, N)
    return res


def series_inv(a, N):
    inv = [mp.mpf(0)] * (N + 1)
    inv[0] = mp.mpf(1) / a[0]
    for m in range(1, N + 1):
        s = mp.mpf(0)
        for k in range(1, m + 1):
            s += a[k] * inv[m - k]
        inv[m] = -s / a[0]
    return inv


def dedekind_eta(tau, k_max=300):
    q = mp.exp(2 * mp.pi * 1j * tau)
    prod = mp.mpc(1)
    qk = q
    for _ in range(1, k_max + 1):
        prod *= 1 - qk
        qk *= q
    return mp.exp(mp.pi * 1j * tau / 12) * prod


def z_k3(tau, z):
    """Elliptic genus of K3: 8 * sum_{i=2,3,4} (theta_i(pi*z, q_jac) / theta_i(0, q_jac))^2."""
    q_jac = mp.exp(mp.pi * 1j * tau)  # mpmath nome is exp(pi*i*tau)
    u = mp.pi * z
    t2 = mp.jtheta(2, u, q_jac) / mp.jtheta(2, 0, q_jac)
    t3 = mp.jtheta(3, u, q_jac) / mp.jtheta(3, 0, q_jac)
    t4 = mp.jtheta(4, u, q_jac) / mp.jtheta(4, 0, q_jac)
    return 8 * (t2 * t2 + t3 * t3 + t4 * t4)


def ch_massless_n4(tau, z, n_max=50):
    """Massless N=4 (c=6) R-tilde character (Eguchi-Taormina)."""
    q = mp.exp(2 * mp.pi * 1j * tau)
    q_jac = mp.exp(mp.pi * 1j * tau)
    y = mp.exp(2 * mp.pi * 1j * z)
    t1 = mp.jtheta(1, mp.pi * z, q_jac)
    eta3 = dedekind_eta(tau) ** 3
    s = mp.mpc(0)
    for n in range(-n_max, n_max + 1):
        s += ((-1) ** n) * (q ** (mp.mpf(n * (n + 1)) / 2)) * (y ** (n + mp.mpf("0.5"))) / (1 - y * (q ** n))
    return (-1j * t1 / eta3) * s


def mock_H(tau, z):
    q_jac = mp.exp(mp.pi * 1j * tau)
    t1 = mp.jtheta(1, mp.pi * z, q_jac)
    eta3 = dedekind_eta(tau) ** 3
    return (z_k3(tau, z) - 24 * ch_massless_n4(tau, z)) * eta3 / (t1 * t1)


if __name__ == "__main__":
    print("=== 1. Yau-Zaslow: 1 / Delta(tau) = 1 / eta(tau)^24 ===")
    phi = pentagonal_phi_series(10)
    phi24 = series_pow(phi, 24, 10)
    yz = series_inv(phi24, 10)
    for g, val in enumerate(yz):
        print(f"g={g:2d} (q^{g-1:2d}): n_g = {int(mp.nint(val))}")

    for tau in [mp.mpc(0, 1), mp.mpc(0, 2), mp.mpc("0.3", "1.2")]:
        d1 = dedekind_eta(tau) ** 24
        d2 = dedekind_eta(-1 / tau) ** 24
        err = abs(d2 - (tau ** 12) * d1) / abs(d2)
        print(f"S-check Delta(-1/tau) = tau^12 Delta(tau) at tau={tau}: rel_err = {mp.nstr(err, 6)}")

    print("\n=== 2. K3 Elliptic Genus & Mathieu Moonshine (M_24) ===")
    tau_test = mp.mpc(0, "1.3")
    print(f"Z_K3(tau=1.3i, z=0) = {mp.nstr(mp.re(z_k3(tau_test, 0)), 30)}")
    h_z1 = mock_H(tau_test, mp.mpf("0.17"))
    h_z2 = mock_H(tau_test, mp.mpf("0.31"))
    print(f"H(tau=1.3i) at z=0.17: {mp.nstr(mp.re(h_z1), 30)}")
    print(f"H(tau=1.3i) at z=0.31: {mp.nstr(mp.re(h_z2), 30)}")
    print(f"z-independence |H(z1)-H(z2)| = {mp.nstr(abs(h_z1 - h_z2), 6)}")

    y_im = mp.mpf("1.0")
    M_pts = 32
    for n in range(0, 6):
        acc = mp.mpc(0)
        for j in range(M_pts):
            x = mp.mpf(j) / M_pts
            tau_j = mp.mpc(x, y_im)
            val = mp.exp(mp.pi * 1j * tau_j / 4) * mock_H(tau_j, mp.mpf("0.23"))
            acc += val * mp.exp(-2 * mp.pi * 1j * n * x)
        c_n = (acc / M_pts) * mp.exp(2 * mp.pi * n * y_im)
        print(f"A_{n} = {mp.nstr(mp.re(c_n), 30)}  (nearest int: {int(mp.nint(mp.re(c_n)))}, imag: {mp.nstr(abs(mp.im(c_n)), 4)})")
```
## 4. Run result (Yau–Zaslow and $M_{24}$)
*(Status:* ***CONFIRMED VERIFICATION****, December 19, 2026,* `mpmath`*, 40 internal / 30 printed digits,* `/workspace/k3_yau_zaslow_m24_check.py`*.)*
- **Yau–Zaslow (**$1/\Delta(\tau) = 1/\eta(\tau)^{24}$**):** exact integer counts of rational curves on K3: $n_0 = 1$, $n_1 = 24$, $n_2 = 324$, $n_3 = 3200$, $n_4 = 25650$, $n_5 = 176256$, $n_6 = 1073720$, $n_7 = 5930496$, $n_8 = 30178575$, $n_9 = 143184000$, $n_{10} = 639249300$. The modular transformation $\Delta(-1/\tau) = \tau^{12}\Delta(\tau)$ is confirmed to a relative accuracy of `1.38 × 10⁻⁴⁰`.
- **Elliptic genus of K3 and** $M_{24}$**:**
    - $Z_{\mathrm{K3}}(\tau, 0) = 24.0$ (the exact Euler characteristic of K3).
    - Independence of the mock modular form $H(\tau)$ from the parameter $z$: $|H(z=0.17) - H(z=0.31)| = 2.06 \times 10^{-40}$ with $H(1.3i) = -5.48109200195398526811456870787$.
    - Extracted Fourier coefficients of $q^{1/8} H(\tau)$: $A_0 = -2$, $A_1 = 90$ ($45 + \overline{45}$), $A_2 = 462$ ($231 + \overline{231}$), $A_3 = 1540$ ($770 + \overline{770}$), $A_4 = 4554$ ($2277 + \overline{2277}$), $A_5 = 11592$ ($5796 + \overline{5796}$) — exact sums of dimensions of irreducible representations of the sporadic group $M_{24} \subset \mathrm{Co}_0$.
## 5. K3 in $\mathrm{AdS}_3/\mathrm{CFT}_2$ (D1–D5, Chern–Simons, Virasoro, and branched covers)
- **D1–D5 system on** $\mathrm{AdS}_3 \times S^3 \times \mathrm{K3}$ **(Maldacena 1997):** in type IIB superstring theory with $Q_1$ D1-branes and $Q_5$ D5-branes wrapped on K3 ($N = Q_1 Q_5$), the near-horizon geometry has the form $\mathrm{AdS}_3 \times S^3 \times \mathrm{K3}$. The dual boundary 2D $N=(4,4)$ CFT is the symmetric orbifold $\mathrm{Sym}^N(\mathrm{K3}) = \mathrm{K3}^N / S_N$ with central charge $c = 6N$ (each copy of K3 contributes $c = 6$).
- **Chern–Simons and Virasoro in the bulk:** 3D gravity in $\mathrm{AdS}_3$ can be rewritten as a Chern–Simons gauge theory with structure $\mathrm{SL}(2, \mathbb{R}) \times \mathrm{SL}(2, \mathbb{R})$, and its asymptotic symmetry at the boundary, by the Brown–Henneaux theorem, is a pair of Virasoro algebras with central charge $c = \frac{3\ell}{2G_3} = 6N$.
- **Black hole entropy and** $S$**-inversion (Strominger–Vafa 1996; DMVV 1997):** the microscopic Bekenstein–Hawking entropy of 5D black holes is derived from the elliptic genus of K3 and the modular $S$-inversion $\tau \mapsto -1/\tau$ (the Cardy formula). The generating function of the elliptic genera of all $\mathrm{Sym}^N(\mathrm{K3})$, by the Dijkgraaf–Moore–Verlinde–Verlinde (DMVV) formula, equals $1/\Phi_{10}$ (the inverse of the Igusa Siegel cusp form of weight $10$) — a two-loop generalization of the Yau–Zaslow $1/\Delta(\tau) = 1/\eta(\tau)^{24}$.
- **Tensionless string limit and branched covers (Eberhardt–Gaberdiel–Gopakumar 2019–2020):** at minimal flux $k = 1$, string theory on $\mathrm{AdS}_3 \times S^3 \times \mathrm{K3}$ is exactly dual to the free symmetric orbifold $\mathrm{Sym}^N(\mathrm{K3})$, and the integral over string worldsheets localizes on **holomorphic branched covers of the boundary** — the same branched-cover geometry as in the quasimodular counting of Eskin–Okounkov.
## 6. Bridge through Kuramoto and the dimensional ladder 1D → 2D → 3D → 4D
### Kuramoto, Ott–Antonsen, and the 2D Poincaré disk ($\mathrm{PSL}(2,\mathbb{R})$)
- **Reduction from** $N$ **to 2D (connection with the page «Курамото: скелет теории»):** the Ott–Antonsen ansatz (2008) for a Lorentzian frequency distribution exactly reduces the dynamics of $N$ phase oscillators on the circle $S^1$ to two coordinates — the synchronization radius $r \in [0, 1]$ and the mean phase $\psi \in S^1$, that is, the complex order parameter $z = r e^{i\psi}$ inside the two-dimensional unit disk $\mathbb{D}$.
- **Möbius group** $\mathrm{PSL}(2,\mathbb{R})$ **(Watanabe–Strogatz 1994; Marvel–Mirollo–Strogatz 2009):** the flows of the Kuramoto model are generated by the group of fractional linear Möbius transformations $\mathrm{PSL}(2,\mathbb{R}) = \mathrm{SU}(1,1)/\mathbb{Z}_2$ — exactly the group of isometries of the two-dimensional hyperbolic Poincaré disk $\mathbb{H}^2$ (Euclidean $\mathrm{AdS}_2$).
- **Transition 2D ↔ 1D:** inside the disk $\mathbb{H}^2$ the system has two degrees of freedom $(r, \psi)$; as the coupling grows, $K > K_c$, and the system synchronizes ($r \to 1$), the point moves out to the one-dimensional boundary circle $S^1$, where only one collective phase $\psi$ and its topological winding $w \in \pi_1(S^1) = \mathbb{Z}$ remain.
### Working dimensional ladder: 1D → 2D → 3D → 4D
- **1D level (**$S^1$**, phase and winding):** the phase $\theta \in S^1$ and the winding number $w \in \mathbb{Z}$ on the boundary circle provide the basic topological label.
- **Transition 1D → 2D (Kuramoto and flat bands):** the phase dynamics on $S^1$ unfolds into two-dimensional space in two related ways — as the interior of the hyperbolic disk $\mathbb{H}^2$ (Kuramoto, group $\mathrm{PSL}(2,\mathbb{R})$), and as two-dimensional topological **flat bands** on a lattice / torus $T^2$ in a magnetic flux or at the magic angle (Hofstadter butterfly, twisted bilayer graphene), where Chern numbers and phase winding protect chiral edge modes on the 1D boundary.
- **Transition 2D → 3D (**$\mathrm{AdS}_3 / \mathrm{CFT}_2$ **and 3D Chern–Simons):** the two-dimensional conformal theory $\mathrm{CFT}_2$ with the Virasoro algebra (the doubling $\mathrm{SL}(2,\mathbb{R})_L \times \mathrm{SL}(2,\mathbb{R})_R$ and central charge $c$) holographically unfolds into three-dimensional $\mathrm{AdS}_3$ gravity / 3D Chern–Simons theory.
- **Transition 3D → 4D (K3 and exotic phenomena in dimension 4):** the compact four-dimensional manifold K3 (intersection form $E_8(-1)^{\oplus 2} \oplus U^{\oplus 3}$, Ricci-flat hyperkähler metric, 4D Donaldson / Seiberg–Witten invariants, and the context of exotic smooth structures in $d = 4$). In string theory, the geometry $\mathrm{AdS}_3 \times S^3 \times \mathrm{K3}$ directly links the 3D/2D holographic pair with the 4D geometry of K3.
### Honest boundary: proven vs. working hypothesis
- **Proven in the literature:** each level separately is mathematically rigorous — the $\mathrm{PSL}(2,\mathbb{R})$ geometry of Kuramoto on $\mathbb{H}^2$, 2D flat bands / Hofstadter butterfly and edge modes, $\mathrm{AdS}_3/\mathrm{CFT}_2$ holography and 3D Chern–Simons, the 4D topology of K3, and the D1–D5 system on $\mathrm{AdS}_3 \times S^3 \times \mathrm{K3}$.
- **Working hypothesis (not yet formalized):** there is no rigorous holographic duality $\mathrm{AdS}_2/\mathrm{CFT}_1$ for the Kuramoto model in the literature (unlike the SYK model / JT gravity). The full connection of all four levels, 1D → 2D (flat bands / Kuramoto) → 3D ($\mathrm{AdS}_3/\mathrm{CFT}_2$) → 4D (K3 / exotic phenomena), through a single phase-winding, is recorded here as a working unifying hypothesis.
## 7. Sources (arXiv / journals) and cross-links in Notion
### Geometry of K3, the Kummer limit, and curve counting
- J. Fu, Y. Xiao, S.-T. Yau, *Explicit Ricci-flat Metrics on Kummer K3 Surfaces* (2026) — [arXiv:2610.11077](https://arxiv.org/abs/2610.11077)
- B. Shackleton, *A Calabi-Yau Metric on the Kummer Surface* (2026) — [arXiv:2605.02046](https://arxiv.org/abs/2605.02046)
- S.-T. Yau, E. Zaslow, *BPS States, String Duality, and Nodal Curves on K3*, Nucl. Phys. B 471 (1996) 503–512 — [arXiv:hep-th/9512121](https://arxiv.org/abs/hep-th/9512121)
- A. Eskin, A. Okounkov, *Asymptotics of numbers of branched coverings of a torus and volumes of moduli spaces of holomorphic differentials*, Invent. Math. (2001) — [arXiv:math/0006171](https://arxiv.org/abs/math/0006171)
### Mathieu Moonshine ($M_{24}$) and Conway Moonshine ($\mathrm{Co}_0$)
- T. Eguchi, H. Ooguri, Y. Tachikawa, *Notes on the K3 Surface and the Mathieu group* $M_{24}$, Exp. Math. 20 (2011) 91–96 — [arXiv:1004.0956](https://arxiv.org/abs/1004.0956)
- T. Gannon, *Much ado about Mathieu*, Adv. Math. 301 (2016) 322–358 — [arXiv:1211.5531](https://arxiv.org/abs/1211.5531)
- K. Budzik, A. Taormina, M. Ungureanu, K. Wendland, *Tracking the symmetries of* $\mathbb{Z}_3$*-orbifold K3s within the Mathieu groups* (2026) — [arXiv:2504.16248](https://arxiv.org/abs/2504.16248)
- R. Angius, S. Giaccari et al., *K3 sigma models and Mathieu moonshine* (2025) — [arXiv:2508.03612](https://arxiv.org/abs/2508.03612)
### $\mathrm{AdS}_3 / \mathrm{CFT}_2$, the D1–D5 system, and branched covers
- J. D. Brown, M. Henneaux, *Central charges in the canonical realization of asymptotic symmetries: an example from three-dimensional gravity*, Comm. Math. Phys. 104 (1986) 207–226 — [Project Euclid](https://projecteuclid.org/euclid.cmp/1104114999)
- A. Strominger, C. Vafa, *Microscopic Origin of the Bekenstein-Hawking Entropy*, Phys. Lett. B 379 (1996) 99–104 — [arXiv:hep-th/9601029](https://arxiv.org/abs/hep-th/9601029)
- R. Dijkgraaf, G. Moore, E. Verlinde, H. Verlinde (DMVV), *Elliptic Genera of Symmetric Products and Second Quantized Strings*, Comm. Math. Phys. 185 (1997) 197–209 — [arXiv:hep-th/9608096](https://arxiv.org/abs/hep-th/9608096)
- J. M. Maldacena, *The Large N Limit of Superconformal Field Theories and Supergravity*, Adv. Theor. Math. Phys. 2 (1998) 231 — [arXiv:hep-th/9711200](https://arxiv.org/abs/hep-th/9711200)
- L. Eberhardt, M. R. Gaberdiel, R. Gopakumar, *The Worldsheet Dual of the Symmetric Product CFT*, JHEP 04 (2019) 103 — [arXiv:1812.01007](https://arxiv.org/abs/1812.01007)
- L. Eberhardt, M. R. Gaberdiel, R. Gopakumar, *Deriving the* $\mathrm{AdS}_3/\mathrm{CFT}_2$ *Correspondence*, JHEP 02 (2020) 136 — [arXiv:1911.00378](https://arxiv.org/abs/1911.00378)
### Kuramoto, the Ott–Antonsen ansatz, and the Möbius group $\mathrm{PSL}(2,\mathbb{R})$
- S. Watanabe, S. H. Strogatz, *Constants of motion for superconducting Josephson arrays*, Physica D 74 (1994) 197–253 — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/0167278994901961)
- E. Ott, T. M. Antonsen, *Low Dimensional Behavior of Large Systems of Globally Coupled Oscillators*, Chaos 18 (2008) 037113 — [arXiv:0806.0004](https://arxiv.org/abs/0806.0004)
- S. A. Marvel, R. E. Mirollo, S. H. Strogatz, *Identical phase oscillators with global sinusoidal coupling evolve by Möbius group action*, Chaos 19 (2009) 043104 — [arXiv:0904.1680](https://arxiv.org/abs/0904.1680)
### Cross-links to related pages in Notion
- [\[029\] Курамото: скелет теории](https://app.notion.com/p/3fa90e851bce8199b356cd14cc2c5fed)
- [\[023\] Хофштадтер бабочка](https://app.notion.com/p/43b90e851bce81a5975fd01298378a83)
- [\[022\] Вирасоро алгебры](https://app.notion.com/p/43b90e851bce814786a7da6a38aac161)
- [\[026\] Внутренняя арифметика цепочки K3 / Co\_0 / E\_8](https://app.notion.com/p/43b90e851bce818fab7dff9d797df0fd)
- [\[027\] КМС-состояния: уровни Ландау и Вирасоро](https://app.notion.com/p/43b90e851bce811e9bedc1006067473f)
- [\[024\] Тета-ряд Лича: численная проверка](https://app.notion.com/p/43b90e851bce819dbf0addef9f103692)
- [\[025\] Exotic Phenomena dimension 4](https://app.notion.com/p/43b90e851bce8185ab43f1d117adbfb3)
- [\[028\] Second check: Euler versus Virasoro](https://app.notion.com/p/43b90e851bce818b96bfc8bdd7431ebf)
- [Elbow — обмотка и ракурс](https://app.notion.com/p/3fd90e851bce81a7ac2ec3be11e1b0ac)
- [Цепочка закрутки](https://app.notion.com/p/40890e851bce811b9298ead865eb2aca)
## 8. Bridge between K3 and loop quantum gravity (LQG / Plebański–Ashtekar)
### Direct rigorous bridge: the Plebański formalism and Ashtekar's self-dual 2-forms
- **Variables of LQG and spin foams:** in the 4D Plebański formulation (1977) and in Ashtekar's self-dual variables (which underlie LQG and spin foams), the fundamental variable, instead of the metric $g_{\mu\nu}$, is a **triple of self-dual 2-forms** $\Sigma^i$ ($i = 1, 2, 3$) valued in $\mathfrak{su}(2)$ (or $\mathfrak{sl}(2,\mathbb{C})$), together with a self-dual connection $A^i$.
- **K3 as a model Plebański solution:** the hyperkähler triple of symplectic forms $(\omega_I, \omega_J, \omega_K)$ on K3 literally coincides with the triple of self-dual Plebański 2-forms $\Sigma^i$ with flat self-dual connection ($F^i = 0$). Thus K3 is the canonical nontrivial compact **self-dual (hyperkähler) vacuum solution** of the Einstein–Plebański equations with holonomy group $\mathrm{SU}(2)$.
- **Elliptic Plebański complex (Krasnov–Shaw 2025):** in K. Krasnov, A. Shaw, *Plebański complex* ([arXiv:2502.19027](https://arxiv.org/abs/2502.19027), February 2025), it is shown that linearizing the hyperkähler equations on a Riemannian 4-manifold directly produces the elliptic Plebański differential complex, which contains the full vacuum Einstein equations $\mathrm{Ric} = 0$ (and the Dirac operator, as in the Yang–Mills instanton complex).
### Side bridges and an honest limitation
- **Boundary Chern–Simons theory with** $\mathrm{SU}(2)$**:** in LQG, the quantum geometry of isolated black hole horizons (where edges of spin networks puncture the 2D horizon sphere) is described by a boundary Chern–Simons theory with group $\mathrm{SU}(2)$ — the same group that gives the holonomy of K3.
- **Exotic smoothness in 4D (research hypothesis):** the program of T. Asselmeyer-Maluga (see also [\[025\] Exotic Phenomena dimension 4](https://app.notion.com/p/43b90e851bce8185ab43f1d117adbfb3)) studies the hypothesis of a connection between exotic smooth 4D structures and their embeddings (including building blocks of K3) and spin networks and quantum states of gravity. This is a separate research hypothesis, not part of the mainstream consensus.
- **Honest boundary (strings vs. LQG):** standard LQG has no extra dimensions and no ten-dimensional compactification on K3, as in the string system $\mathrm{AdS}_3 \times S^3 \times \mathrm{K3}$. In the LQG context, the K3 surface is not a “hidden internal space” but a pure **4D Euclidean gravitational instanton** within the same formalism of self-dual Plebański–Ashtekar 2-forms.
### Verified sources (LQG / Plebański)
- K. Krasnov, A. Shaw, *Plebański complex* (2025) — [arXiv:2502.19027](https://arxiv.org/abs/2502.19027)
- K. Krasnov, *Plebański Formulation of General Relativity: A Practical Introduction*, Gen. Rel. Grav. 43 (2011) 1–15 — [arXiv:0904.0423](https://arxiv.org/abs/0904.0423)
- H. Sahlmann, R. Seeger, *Revisiting loop quantum gravity with selfdual variables: Classical theory* (2023) — [arXiv:2310.19729](https://arxiv.org/abs/2310.19729)
- A. Ashtekar, B. Elizaga Navascués, J. Olmedo, *Loop Quantum Cosmology: A Review of the Current Status* (December 2026) — [arXiv:2612.10143](https://arxiv.org/abs/2612.10143)
### In more detail: how the Plebański complex is built (Krasnov–Shaw 2025)
- **Source:** K. Krasnov, A. Shaw, *Plebański complex* ([arXiv:2502.19027](https://arxiv.org/abs/2502.19027), February 2025).
- **Analogue — the Yang–Mills instanton complex (Donaldson theory in 4D):** linearizing the equation for self-dual instantons gives an elliptic chain (the truncated twisted Hodge complex) $\Lambda^0(\mathfrak{g}) \to \Lambda^1(\mathfrak{g}) \to \Lambda^2_+(\mathfrak{g})$: gauge symmetries → variations of the connection → self-dual curvature. The second operator, applied together with its adjoint, gives the **full** linearized Yang–Mills equations, and the whole chain together with the adjoints assembles into the **Dirac operator**.
- **Gravitational counterpart — the Plebański complex:** linearizing the hyperkähler equations (closedness of the “perfect triple” of self-dual Plebański 2-forms $\Sigma^i$, as on K3) on a Riemannian 4-manifold produces a 4-term elliptic complex $TM \to S \to E \times \Lambda^1 \to E$, where:
    - $TM$ — vector fields (infinitesimal diffeomorphisms — the gauge symmetries of gravity);
    - $S$ — the tangent space to the space of perfect triples of 2-forms (small deformations of the hyperkähler triple on K3);
    - $E = \mathbb{R}^3$ — the three-dimensional bundle of $\mathfrak{su}(2)$ components, and the second operator $S \to E \times \Lambda^1$ gives the linearized hyperkähler condition.
- **Two main results:**
    - The second operator of the complex, combined with its adjoint, reproduces the **full linearized vacuum Einstein equations** ($\mathrm{Ric} = 0$) — not only the self-dual/hyperkähler sector.
    - The operators of the Plebański complex together with their adjoints again assemble into the **Dirac operator**. Thus deformations of K3, 4D Einstein gravity, LQG variables, and Yang–Mills instantons are described by the same elliptic architecture.
### Key researchers at the intersection (Plebański / K3 / self-dual LQG) and the link through double covers
- **Plebański formalism, pure connection, and hyperkähler 4D geometry:** Kirill Krasnov (University of Nottingham) and Adam Shaw ([arXiv:2502.19027](https://arxiv.org/abs/2502.19027)).
- **Triples of self-dual 2-forms and K3 metrics:** Simon Donaldson and Joel Fine (ULB Brussels).
- **Twistors and self-dual gravity (nonlinear graviton):** Roger Penrose and Lionel Mason (Oxford).
- **Self-dual variables in LQG:** Abhay Ashtekar; in recent years Hanno Sahlmann and Robert Seeger ([arXiv:2310.19729](https://arxiv.org/abs/2310.19729)).
- **Exotic 4D smoothness and quantum gravity (research hypothesis):** Torsten Asselmeyer-Maluga.
- **Link through double covers:** algebraically, the self-dual Plebański–Ashtekar formalism and the holonomy of K3 rest on the spin double cover $\mathrm{SU}(2) \xrightarrow{2:1} \mathrm{SO}(3)$ (and $\mathrm{SL}(2,\mathbb{C}) \xrightarrow{2:1} \mathrm{SO}^+(3,1)$); geometrically, the K3 surface itself is constructed through branched double covers — in the Kummer limit $T^4 \xrightarrow{2:1} T^4/\mathbb{Z}_2$ with $16$ singular branch points, and in the projective form as a double cover of $\mathbb{CP}^2$ branched along a smooth sextic.
## 9. The $p$-adic layer: $p$-adic $\mathrm{AdS}/\mathrm{CFT}$ and the arithmetic of K3
### $p$-adic $\mathrm{AdS}/\mathrm{CFT}$ and the Bruhat–Tits tree ($\mathrm{PGL}(2,\mathbb{Q}_p)$)
- **Discrete hyperbolic bulk:** when the real numbers are replaced by the $p$-adic field $\mathbb{Q}_p$, the continuous space $\mathrm{AdS}$ (the Poincaré disk with group $\mathrm{PSL}(2,\mathbb{R})$) is replaced by a discrete graph of constant negative curvature — the **Bruhat–Tits tree** for the group $\mathrm{PGL}(2,\mathbb{Q}_p)$, and its boundary is the $p$-adic projective line $\mathbb{P}^1(\mathbb{Q}_p)$.
- **Preservation of symmetry and tensor networks:** unlike ordinary lattice discretization, on the Bruhat–Tits tree the isometry group of the bulk exactly matches the conformal group of the boundary $\mathrm{PGL}(2,\mathbb{Q}_p)$. In the context of $\mathrm{AdS}_3/\mathrm{CFT}_2$, the Bruhat–Tits tree provides a natural geometry for tensor networks, quantum error-correcting codes, and the Ryu–Takayanagi formula.
- **Sources:**
    - S. S. Gubser, J. Knaute, S. Parikh, A. Samberg, P. Witaszczyk, $p$*-adic AdS/CFT* (2016) — [arXiv:1605.01061](https://arxiv.org/abs/1605.01061)
    - M. Heydeman, M. Marcolli, I. A. Saberi, B. Stoica, *Tensor networks,* $p$*-adic fields, and algebraic curves: arithmetic and the* $\mathrm{AdS}_3/\mathrm{CFT}_2$ *correspondence* (2016) — [arXiv:1605.07639](https://arxiv.org/abs/1605.07639)
    - S. S. Gubser, M. Heydeman et al., *Edge length dynamics on graphs with applications to* $p$*-adic AdS/CFT* (2016) — [arXiv:1612.09580](https://arxiv.org/abs/1612.09580)
### $p$-adic arithmetic of K3: supersingularity and the Tate conjecture
- **Supersingular K3 (Picard rank** $\rho = 22$**):** over $\mathbb{C}$ the Picard rank of K3 is at most $20$, whereas in characteristic $p$ (and in $p$-adic crystalline cohomology) **supersingular K3 surfaces** of infinite height appear, with maximal rank $\rho = 22$ (the whole lattice $H^2$ becomes algebraic).
- **Tate conjecture, Borcherds forms, and endomorphisms:** the proofs of Artin's conjecture and the Tate conjecture for K3 in characteristic $p$ rely on Borcherds automorphic forms on $O(2, n)$ and on the Kuga–Satake construction, which identifies divisors on K3 with **endomorphisms** of the associated abelian variety.
- **Sources:**
    - D. Maulik, *Supersingular K3 surfaces for large primes*, Duke Math. J. 163 (2014) 2357–2425 — [arXiv:1203.2889](https://arxiv.org/abs/1203.2889)
    - K. Madapusi Pera, *The Tate conjecture for K3 surfaces in odd characteristic*, Invent. Math. (2015) — [arXiv:1301.6326](https://arxiv.org/abs/1301.6326)
### Cross-link to the note on homomorphisms and $p$-adic numbers
- [\[021\] Диаграмма гомоморфизмов (Endo / Mono / Epi) и p-адические числа](https://app.notion.com/p/43a90e851bce81249a02ec0879f4a19f)  — connection with injective endomorphisms (multiplication by $p$ in $\mathbb{Z}_p$, which becomes an automorphism in the field $\mathbb{Q}_p$) and the hierarchy of embeddings.
### Connection of K3 with the Bruhat–Tits tree (and building)
- **1D Bruhat–Tits tree for** $\mathrm{PGL}(2, \mathbb{Q}_p)$ **and** $\mathrm{PGL}(2, \mathbb{Q}_{p^2})$ **(**$p$**-adic side of** $\mathrm{AdS}_3/\mathrm{CFT}_2$ **and of K3 fibers):** when passing from $\mathbb{R}/\mathbb{C}$ to $\mathbb{Q}_p$ (and the unramified quadratic extension $\mathbb{Q}_{p^2}$), the hyperbolic bulk $\mathrm{AdS}_2/\mathrm{AdS}_3$ becomes the Bruhat–Tits tree, and its quotients by Schottky groups $\Gamma \subset \mathrm{PGL}(2, \mathbb{Q}_p)$ give **Mumford curves** (the $p$-adic analogue of Riemann surfaces and BTZ black holes, [arXiv:1605.07639](https://arxiv.org/abs/1605.07639)). For an elliptically fibered K3, degenerate elliptic fibers (Tate curves) are similarly uniformized by a quotient of the Bruhat–Tits tree.
- **Higher-dimensional generalization — the Bruhat–Tits building for** $O(2, n)(\mathbb{Q}_p)$**:** the moduli space of polarized K3 surfaces is governed by the orthogonal group $O(2, 19)$, so its exact $p$-adic geometric object is not a one-dimensional tree but the **orthogonal Bruhat–Tits building**. In characteristic $p$, the geometry of the moduli space of supersingular K3 surfaces (stratified by the Artin invariant $\sigma_0 \in \{1, \dots, 10\}$) is described directly through Deligne–Lusztig varieties associated with this building.
- **Non-Archimedean Berkovich skeleton of K3:** at a maximally unipotent degeneration (type III in Kulikov's classification) over a non-Archimedean / $p$-adic field, the essential Berkovich skeleton of the K3 surface is homeomorphic to the two-dimensional sphere $S^2$ (the two-dimensional analogue of the fact that the one-dimensional skeleton of an elliptic curve is the circle $S^1$, which unfolds into the Bruhat–Tits tree).
## 10. Final geometric intuition (overall picture)
*(This block records a unified geometric intuition and a map of landmarks; precise statements, honest limits of applicability, and verified arXiv references are given in sections 1–9 above.)*
- **1D — boundary of phase and winding:** at the bottom lies the one-dimensional boundary — the real circle of phases $S^1$ (or its $p$-adic analogue $\mathbb{P}^1(\mathbb{Q}_p)$), where phase synchronization and the topological winding number live.
- **2D — hyperbolic disk, tree, and flat bands:** the one-dimensional boundary unfolds inward into the two-dimensional hyperbolic Poincaré disk $\mathbb{H}^2$ (Kuramoto dynamics under the action of the Möbius group $\mathrm{PSL}(2,\mathbb{R})$); in the $p$-adic world this same disk becomes the discrete **Bruhat–Tits tree** for $\mathrm{PGL}(2,\mathbb{Q}_p)$. In parallel, on the two-dimensional torus $T^2$, phase and magnetic flux produce **flat bands** and the Hofstadter butterfly, which protect 1D edge modes.
- **3D — holographic bulk and Chern–Simons:** the two-dimensional conformal theory with the Virasoro algebra (the doubling $\mathrm{SL}(2,\mathbb{R})_L \times \mathrm{SL}(2,\mathbb{R})_R$) unfolds into the three-dimensional bulk $\mathrm{AdS}_3$ and 3D Chern–Simons theory (and in the $p$-adic picture, into quotients of the Bruhat–Tits tree, Mumford curves, and tensor networks).
- **4D — the K3 surface as the meeting point:** on the fourth level, K3 holds both languages at once:
    - **in the string / modular picture:** $\mathrm{AdS}_3 \times S^3 \times \mathrm{K3}$, the elliptic genus ($c = 6$, $M_{24}$), curve counting $1/\eta(\tau)^{24}$, and the ladder $c = 6 \to 12 \to 24$ (K3 → Conway $\mathrm{Co}_0$ → Monster);
    - **in purely four-dimensional gravity (LQG / Plebański):** the hyperkähler triple of 2-forms $(\omega_I, \omega_J, \omega_K)$ is the triple of self-dual Plebański–Ashtekar 2-forms with holonomy $\mathrm{SU}(2)$, and its small deformations define the elliptic Plebański complex, which assembles into the Dirac operator and the full Einstein equations;
    - **in the** $p$**-adic / non-Archimedean limit:** at maximal degeneration, the 4D K3 surface itself collapses to the two-dimensional Berkovich skeleton $S^2$, and its moduli space lives in the orthogonal Bruhat–Tits building for $O(2, n)(\mathbb{Q}_p)$.
