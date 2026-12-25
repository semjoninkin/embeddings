# [038] Frobenius Traces and Lefschetz Formula on K3

## 1. Motivation
This page moves beyond the toy model in «Experiment (d): Galois Representations Comparison» on [\[032\] K3 Surface Analysis](https://app.notion.com/p/43c90e851bce81d5b93edf9cab873d2c), where the Frobenius action was modeled by a hand-picked 22 × 22 diagonal matrix of 24th roots of unity (modulus 1 instead of Weil modulus p).
Here we compute the actual arithmetic Frobenius traces on the étale cohomology H²\_ét of the elliptic K3 surface
```
y^2 = x^3 + (t^8 - 1) x + t^12
```
over finite fields 𝔽\_p. These real Frobenius traces are the starting point for studying the Galois representation on H²\_ét, its local Euler factors, and the bridge to KMS states noted in section «4. Dark energy, KMS states and solitons» on [\[036\] Ashtekar Variables and Self-Dual Connections](https://app.notion.com/p/43c90e851bce81cd9dc9c261cdc3c079).
## 2. Two Theorems of Lefschetz
Two distinct theorems of Lefschetz enter this calculation:
- **Grothendieck–Lefschetz Trace Formula** (the formula used directly in the script). For a smooth projective variety X over 𝔽\_p, the number of 𝔽\_p-points equals the alternating sum of Frobenius traces on étale cohomology. For a K3 surface, with Betti numbers \[1, 0, 22, 0, 1\], this gives:
`#K3(𝔽_p) = 1 + Tr(Frob_p | H²_ét) + p²`,
so `Tr(Frob_p | H²_ét) = #K3(𝔽_p) − 1 − p²`.
- **Lefschetz Hyperplane Theorem** (the topological/cohomological reason the odd terms vanish). For a smooth quartic K3 surface in ℙ³, the Lefschetz Hyperplane Theorem gives `H¹(K3) ≅ H¹(ℙ³) = 0`, hence `b₁ = b₃ = 0`. Since all smooth K3 surfaces are diffeomorphic, `H¹_ét = H³_ét = 0` holds for our elliptic K3 as well, leaving only `H⁰`, `H²`, and `H⁴` in the trace formula.
## 3. Exact Point Counts and Frobenius Traces (p = 5 to 97)
**Status: completed (real arithmetic calculation, not a toy model).**
In the Weierstrass model `y² = x³ + A(t)x + B(t)` with `A(t) = t⁸ − 1` and `B(t) = t¹²`:
- The discriminant polynomial is `D(t) = 4 A(t)³ + 27 B(t)² = 31 t²⁴ − 12 t¹⁶ + 12 t⁸ − 4`.
- The fiber over `t = ∞` is `Y² = X³ + X + 1`, with discriminant `−16 · 31`.
- Among the 23 primes `5 ≤ p ≤ 97`, **bad reduction occurs only at p = 31**. For all other 22 primes, `D(t)` is squarefree modulo `p`, every singular fiber has type I₁, the Weierstrass model is already smooth over 𝔽\_p (no blow-ups needed), and `#K3(𝔽_p)` is exact.
- The fiber class `F` and zero section `S` are defined over ℚ, so `Frob_p` acts as multiplication by `p` on `⟨F, S⟩`, contributing `2p` to the trace. On the 20-dimensional orthogonal complement `T₂₀`, `Tr(Frob_p | T₂₀) = Tr(Frob_p | H²_ét) − 2p`, and the Weil bound `|Tr(Frob_p | T₂₀)| ≤ 20p` holds for all 22 good primes.
```
  p |  #K3(F_p) |   Tr(H^2) |  Tr(H^2)/p |  Tr(T_20) | Tr(T_20)/p | |Tr(T)|<=20p
--------------------------------------------------------------------------------
  5 |        41 |        15 |     3.0000 |         5 |     1.0000 |         True
  7 |        71 |        21 |     3.0000 |         7 |     1.0000 |         True
 11 |       166 |        44 |     4.0000 |        22 |     2.0000 |         True
 13 |       170 |         0 |     0.0000 |       -26 |    -2.0000 |         True
 17 |       370 |        80 |     4.7059 |        46 |     2.7059 |         True
 19 |       419 |        57 |     3.0000 |        19 |     1.0000 |         True
 23 |       576 |        46 |     2.0000 |         0 |     0.0000 |         True
 29 |       900 |        58 |     2.0000 |         0 |     0.0000 |         True
 37 |      1592 |       222 |     6.0000 |       148 |     4.0000 |         True
 41 |      1723 |        41 |     1.0000 |       -41 |    -1.0000 |         True
 43 |      1936 |        86 |     2.0000 |         0 |     0.0000 |         True
 47 |      2304 |        94 |     2.0000 |         0 |     0.0000 |         True
 53 |      3022 |       212 |     4.0000 |       106 |     2.0000 |         True
 59 |      3659 |       177 |     3.0000 |        59 |     1.0000 |         True
 61 |      3722 |         0 |     0.0000 |      -122 |    -2.0000 |         True
 67 |      4892 |       402 |     6.0000 |       268 |     4.0000 |         True
 71 |      5255 |       213 |     3.0000 |        71 |     1.0000 |         True
 73 |      5832 |       502 |     6.8767 |       356 |     4.8767 |         True
 79 |      6400 |       158 |     2.0000 |         0 |     0.0000 |         True
 83 |      7222 |       332 |     4.0000 |       166 |     4.0000 |         True
 89 |      8212 |       290 |     3.2584 |       112 |     1.2584 |         True
 97 |      9497 |        87 |     0.8969 |      -107 |    -1.1031 |         True
```
## 4. Key Observation: Splitting by p mod 8
- For all 17 tested good primes with `p ≢ 1 (mod 8)`, `Tr(Frob_p | H²_ét)` is an exact integer multiple of `p` (with `Tr(H²)/p` in `{0, 2, 3, 4, 6}`).
- For primes with `p ≡ 1 (mod 8)`, non-divisibility by `p` appears directly: `p = 17` (`Tr = 80`), `p = 73` (`Tr = 502`), `p = 89` (`Tr = 290`), `p = 97` (`Tr = 87`), revealing genuine non-trivial transcendental Frobenius eigenvalues.
- This reflects the explicit symmetry of `y² = x³ + (t⁸ − 1)x + t¹²` under `t ↦ ζ₈ t, x ↦ −x, y ↦ i y` (and `t ↦ ζ₄ t` over ℚ(i)), which acts on H²\_ét and splits the Galois representation according to `p mod 8`.
## 5. Next Steps Toward KMS States
- Decompose the 20-dimensional space `T₂₀` under the order-8 automorphism `t ↦ ζ₈ t` to isolate the transcendental motive and compute its local Euler factors.
- Connect the resulting Hasse–Weil zeta / L-function to the Bost–Connes / Connes–Marcolli framework, where the partition function is a zeta or L-function and the Galois group acts on low-temperature KMS states.
## 6. Shimura Varieties, Braid Groups, and Thom Forms
**Note on terminology.** Earlier summer notes informally mentioned "braid cobordism" alongside Thom spaces. Dropping "cobordism" in favor of **braid groups** makes the mathematical connections much more precise:
- **K3 ↔ Shimura Varieties ↔ Galois Representations ↔ KMS States (direct bridge).**
    - The moduli space of lattice-polarized K3 surfaces (such as our elliptic K3 with Picard sublattice `⟨F, S⟩`) is an **orthogonal Shimura variety** of type `SO(2, n)`.
    - Through the **Kuga–Satake construction**, the Galois representation on `H²_ét(K3)` embeds into the `H¹` Galois representation of an abelian variety living on a spin Shimura variety.
    - In the **Connes–Marcolli** framework, Shimura varieties generalize the Bost–Connes system and define quantum statistical mechanical systems whose low-temperature **KMS states** carry a natural Galois group action.
- **Braid Groups ↔ Galois Representations and K3 Monodromy (direct bridge).**
    - The discriminant `D(t)` of our elliptic K3 has 24 distinct roots on `ℙ¹`. Moving these 24 branch points generates the spherical **braid group** `B₂₄`, acting via monodromy on the fibers of the elliptic fibration.
    - In arithmetic geometry, `Gal(ℚ̄/ℚ)` acts on the profinite completion of the braid group `B̂_n` (via the Grothendieck–Teichmüller group) and on the étale fundamental group `π₁^ét(ℙ¹ \ {24 points})`, the arithmetic counterpart of geometric monodromy.
- **Where Thom Space fits (clarification).**
    - Historically, Thom spaces `Th(E)` are tied directly to cobordism (the Pontryagin–Thom construction). Without cobordism, a Thom space does not act as a single bridge linking Shimura varieties and braid groups at once.
    - The precise role of Thom objects on the orthogonal Shimura variety of K3 surfaces is the **Kudla–Millson Thom form** on the normal bundles of special (Noether–Lefschetz) divisors, where the Picard rank jumps; this connects special cycles on the Shimura variety to modular forms and theta lifts.
## 7. Script Source Code (`k3_frobenius_traces.py`)
```python
"""
Реальные следы Фробениуса на этальной когомологии H^2 эллиптической K3-поверхности
y^2 = x^3 + (t^8 - 1)x + t^12 над конечными полями F_p.

Метод:
1. В модели Вейерштрасса y^2 = x^3 + A(t)x + B(t) с A(t) = t^8 - 1, B(t) = t^12:
   - Дискриминант над F_p (p > 3): D(t) = 4 A(t)^3 + 27 B(t)^2 = 31 t^24 - 12 t^16 + 12 t^8 - 4.
   - Слой над t = infinity задаётся в координатах s = 1/t, X = x/t^4, Y = y/t^6:
     Y^2 = X^3 + X + 1, его дискриминант равен -16 * 31.
   - Если p > 3, p != 31 и многочлен D(t) не имеет кратных корней в F_p-bar
     (то есть gcd(D, D') = 1 в F_p[t]), то все вырожденные слои имеют тип I_1,
     модель Вейерштрасса уже гладка над F_p (раздутия не требуются),
     и число точек #K3(F_p) вычисляется точно.
2. Число точек:
   #K3(F_p) = #E_inf(F_p) + sum_{t in F_p} #E_t(F_p),
   где #E(F_p) = 1 + p + sum_{x in F_p} ( (x^3 + a x + b) / p ) (символ Лежандра).
3. Формула следа Лефшеца для гладкой K3 (b0=1, b1=0, b2=22, b3=0, b4=1):
   #K3(F_p) = 1 + Tr(Frob_p | H^2_et) + p^2
   => Tr(Frob_p | H^2_et) = #K3(F_p) - 1 - p^2.
4. Классы слоя F и нулевого сечения S определены над Q, поэтому на 2-мерной
   подрешётке <F, S> в H^2_et Фробениус действует умножением на p (вклад 2p).
   На ортогональном дополнении T (размерности 20, содержащем трансцендентную часть):
   Tr(Frob_p | T) = Tr(Frob_p | H^2_et) - 2p.
   Гипотезы Вейля: |Tr(Frob_p | H^2_et)| <= 22 p, |Tr(Frob_p | T)| <= 20 p.
"""

import numpy as np


def poly_mod(p_coeffs, mod):
    res = [c % mod for c in p_coeffs]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_deriv(p_coeffs, mod):
    if len(p_coeffs) <= 1:
        return [0]
    res = [(i * p_coeffs[i]) % mod for i in range(1, len(p_coeffs))]
    return poly_mod(res, mod)


def poly_gcd(a, b, mod):
    a = poly_mod(a, mod)
    b = poly_mod(b, mod)
    while not (len(b) == 1 and b[0] == 0):
        # polynomial remainder a mod b over F_mod
        rem = list(a)
        inv_lead = pow(b[-1], -1, mod)
        deg_b = len(b) - 1
        while len(rem) - 1 >= deg_b and not (len(rem) == 1 and rem[0] == 0):
            factor = (rem[-1] * inv_lead) % mod
            shift = len(rem) - 1 - deg_b
            for i in range(deg_b + 1):
                rem[shift + i] = (rem[shift + i] - factor * b[i]) % mod
            rem = poly_mod(rem, mod)
        a, b = b, rem
    return a


def is_good_prime(p):
    if p <= 3 or p == 31:
        return False
    # D(t) = -4 + 12 t^8 - 12 t^16 + 31 t^24
    D = [0] * 25
    D[0] = -4
    D[8] = 12
    D[16] = -12
    D[24] = 31
    D = poly_mod(D, p)
    if len(D) - 1 != 24:
        return False
    Dp = poly_deriv(D, p)
    g = poly_gcd(D, Dp, p)
    return len(g) == 1 and g[0] != 0


def legendre_table(p):
    leg = np.zeros(p, dtype=np.int64)
    # 0 -> 0, non-zero squares -> +1, non-squares -> -1
    leg[1:] = -1
    x = np.arange(1, p, dtype=np.int64)
    sq = (x * x) % p
    leg[sq] = 1
    return leg


def count_k3_points(p):
    leg = legendre_table(p)
    x = np.arange(p, dtype=np.int64)
    x3 = (x * x % p) * x % p

    # Fiber at infinity: Y^2 = X^3 + X + 1
    rhs_inf = (x3 + x + 1) % p
    pts_inf = 1 + p + int(np.sum(leg[rhs_inf]))

    # Affine fibers t in F_p: y^2 = x^3 + (t^8 - 1)x + t^12
    t = np.arange(p, dtype=np.int64)
    t4 = np.array([pow(int(ti), 4, p) for ti in t], dtype=np.int64)
    t8 = (t4 * t4) % p
    t12 = (t8 * t4) % p
    A = (t8 - 1) % p
    B = t12

    # Vectorized over (t, x): rhs[i, j] = (x3[j] + A[i]*x[j] + B[i]) % p
    rhs = (x3[None, :] + (A[:, None] * x[None, :]) % p + B[:, None]) % p
    pts_affine = p * (1 + p) + int(np.sum(leg[rhs]))

    return pts_inf + pts_affine, pts_inf


def small_primes(limit):
    primes = []
    for n in range(5, limit + 1):
        if all(n % d != 0 for d in range(2, int(n**0.5) + 1)):
            primes.append(n)
    return primes


def main():
    primes = small_primes(97)
    bad_primes = [p for p in primes if not is_good_prime(p)]
    good_primes = [p for p in primes if is_good_prime(p)]

    print("=== Эллиптическая K3: y^2 = x^3 + (t^8 - 1)x + t^12 ===")
    print(f"Проверенные простые p от 5 до 97: всего {len(primes)}")
    print(f"Простые плохой редукции (p=31 или кратные корни D(t)): {bad_primes}")
    print(f"Простые хорошей редукции (гладкая модель Вейерштрасса): {len(good_primes)}")
    print()

    header = (
        f"{'p':>3} | {'#K3(F_p)':>9} | {'Tr(H^2)':>9} | {'Tr(H^2)/p':>10} | "
        f"{'Tr(T_20)':>9} | {'Tr(T_20)/p':>10} | {'|Tr(T)|<=20p':>12}"
    )
    print(header)
    print("-" * len(header))

    norm_T = []
    for p in good_primes:
        pts, pts_inf = count_k3_points(p)
        tr_h2 = pts - 1 - p * p
        tr_t20 = tr_h2 - 2 * p
        ok = abs(tr_t20) <= 20 * p
        norm_T.append(tr_t20 / p)
        print(
            f"{p:>3} | {pts:>9} | {tr_h2:>9} | {tr_h2 / p:>10.4f} | "
            f"{tr_t20:>9} | {tr_t20 / p:>10.4f} | {str(ok):>12}"
        )

    print()
    print("=== Сводка по нормированному следу Tr(Frob_p | T_20) / p ===")
    arr = np.array(norm_T)
    print(f"Мин: {arr.min():.4f}, Макс: {arr.max():.4f}, Среднее: {arr.mean():.4f}")
    print("Примечание: если у K3 есть дополнительные алгебраические циклы над F_p (ранг Пикара > 2),")
    print("то часть собственных значений на T_20 также равна ±p.")
    print("Локальный эйлеров множитель (линейный член): 1 - Tr(Frob_p | H^2) * p^(-s) + ...")


if __name__ == "__main__":
    main()
```
## Attachments
Script `k3_frobenius_traces.py` (saved by Notion as `k3_frobenius_traces.py.txt`):
[file: 43e90e851bce8107a074cac8645543de_k3_frobenius_traces.py.txt](../assets/43e90e851bce8107a074cac8645543de_k3_frobenius_traces.py.txt)
Console output `k3_frobenius_traces_output.txt`:
[file: 43e90e851bce81b99d86f0592576c264_k3_frobenius_traces_output.txt](../assets/43e90e851bce81b99d86f0592576c264_k3_frobenius_traces_output.txt)
