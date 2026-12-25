# [044] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)

**Status:** Completed — Clean Test Executed (Zero Free Parameters; `k3_bridge_f2_odd_sector.py`).
**Format:** Clean Unicode math, no LaTeX.
**Parent / Reference:** [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e) · [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60) · [\[044\] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f) · [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
---
## 1. Рабочая гипотеза и постановка чистого теста (ноль свободных параметров)
В [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60) вакуумный тета-ряд `Θ_{⟨v⟩}(q)` из [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) был разложен как `θ₀(τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2`, а в [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) в плоской зоне скрученного бислоя на проверенном магическом угле `θ₁ = 1.06326°` (`α₁ = 0.58566356`) был найден вихревой нуль с обходом фазы `+1` в точке AB-укладки `(1/3, 2/3)`.
В `Bridge F2` без единого свободного параметра проверены:
1. Сохраняются ли разложения нечётного и дополняющего секторов `U(1)₄` — `θ₂(τ) = (ϑ₃(0 | τ) − ϑ₄(0 | τ)) / 2`, `θ₁(τ) = θ₃(τ) = ϑ₂(0 | τ) / 2`, полупериодный сдвиг `ϑ₃(z + (1 + τ)/2 | τ) = i q^{−1/8} e^{−iπ z} ϑ₁(z | τ)` и тождество `∂_z ϑ₁(0 | τ) = 2π η(τ)³` — во всех **шести точках верхней полуплоскости** из `Bridge F1` (`0.3i`, `0.5i`, `1.0i`, `2.0i`, `0.25 + 0.3i`, и гексагональный тор `τ = e^{2πi/3}`).
2. Каково поведение нулей и обхода фазы `ϑ₁(z | e^{2πi/3})` и `ϑ₂(z | e^{2πi/3})` на границе и в особых точках шестиугольного тора.
3. Как сдвинутая нечётная функция `ϑ₁(z − z_AB | e^{2πi/3})` соотносится с блоховской волновой функцией `ψ₂(r)` из `Bridge G1` (`α₁ = 0.58566356`, `θ₁ = 1.06326°`) — на границе ячейки и по всему 2D-объёму, и даёт ли нечётный сектор прямой выход на монодромию `B₂₄`.
---
## 2. Verified Numerical Results (Zero Free Parameters)
![bridge_f2_odd_sector.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/F/F2/bridge_f2_odd_sector.png)
### А. Сверка секторов `θ₂`, `θ₁` и сдвига `ϑ₃ → ϑ₁` во всех 6 точках `Bridge F1`
| Модуль `τ` | Отн. ошибка `θ₂ = (ϑ₃ − ϑ₄)/2` | Отн. ошибка `θ₁ = ϑ₂/2` | Отн. ошибка сдвига `ϑ₃ → ϑ₁` | Отн. ошибка `∂_z ϑ₁(0) = 2π η³` |
| --- | --- | --- | --- | --- |
| `0.3i` | `2.848 × 10⁻¹⁶` | `0.000` | `2.409 × 10⁻¹⁶` | `6.368 × 10⁻¹⁶` |
| `0.5i` | `1.335 × 10⁻¹⁶` | `1.576 × 10⁻¹⁶` | `4.118 × 10⁻¹⁶` | `1.443 × 10⁻¹⁵` |
| `1.0i` | `1.606 × 10⁻¹⁵` | `0.000` | `4.518 × 10⁻¹⁶` | `3.118 × 10⁻¹⁶` |
| `2.0i` | `1.881 × 10⁻¹⁴` | `1.335 × 10⁻¹⁶` | `3.652 × 10⁻¹⁶` | `5.100 × 10⁻¹⁶` |
| `0.25 + 0.3i` | `0.000` | `1.390 × 10⁻¹⁶` | `6.048 × 10⁻¹⁶` | `4.852 × 10⁻¹⁶` |
| `e^{2πi/3}` (гексагональный тор) | `7.274 × 10⁻¹⁶` | `0.000` | `3.778 × 10⁻¹⁶` | `8.712 × 10⁻¹⁶` |
- **Максимальные относительные ошибки по всем 6 точкам:** `θ₂`: `1.881 × 10⁻¹⁴`, `θ₁`: `1.576 × 10⁻¹⁶`, сдвиг `ϑ₃ → ϑ₁`: `6.048 × 10⁻¹⁶`, `∂_z ϑ₁(0) = 2π η³`: `1.443 × 10⁻¹⁵`. Все разложения выполняются до машинной точности без единой поправки.
- На гексагональном торе `τ = e^{2πi/3}`: `|θ₀| = 1.00003756`, `|θ₂| = 0.13165744`, `|θ₁| = |θ₃| = 0.50433342` (отношения `|θ₂ / θ₀| = 0.13165250`, `|θ₁ / θ₀| = 0.50431448`).
### Б. Граничное и дефектное поведение на гексагональном торе `τ = e^{2πi/3}` и сверка с `Bridge G1` (`θ₁ = 1.06326°`)
- **Точные нули в особых точках тора:**
    - `ϑ₁` зануляется в начале координат AA `(0, 0)`: `|ϑ₁(0)| = 2.55 × 10⁻¹⁷`, обход фазы вокруг `z = 0`: `+1.000000000000`.
    - `ϑ₂` зануляется в полупериоде `(1/2, 0)`: `|ϑ₂(1/2)| = 9.31 × 10⁻¹⁷`.
    - `ϑ₃` зануляется в полупериоде `(1/2, 1/2)`: `|ϑ₃((1+τ)/2)| = 1.36 × 10⁻¹⁶`.
- **Сверка в точке AB-укладки** `(1/3, 2/3)` **на магическом угле** `Bridge G1` **(**`θ₁ = 1.06326°`**,** `α₁ = 0.58566356`**):**
    - И сдвинутая `ϑ₁(z − z_AB | e^{2πi/3})`, и блоховская волновая функция `ψ₂(r)` из `Bridge G1` (`|ψ₂(AB)| = 2.452 × 10⁻⁸`) дают идентичный топологический вихрь `+1.000000000000` в точке AB.
    - **Примечание (единичный дефект / unit defect):** этот вихрь `+1` в точке AB-укладки (гексагональный тор `τ = e^{2πi/3}`, магический угол `θ₁ = 1.06326°`) фиксируется как **единичный дефект (unit defect)** — унитарный топологический дефект с зарядом `+1`, выступающий элементарным генератором. **Оговорка:** это единичный генератор **одного слоя** (одного муарового тора), тогда как для группы кос `B₂₄` требуется **24 таких генератора** с косовыми соотношениями между ними (переход вынесен в [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)).
    - **Вдоль границы муаровой ячейки** `v = 0`**:** корреляция нормированного профиля `|ψ₂(u, 0)|` с ковариантной `|ϑ₁(z − z_AB | e^{2πi/3})| · exp(−π Im(z)² / Im(τ))` равна `+0.993749` (`99.4%`).
    - **Честная поправка в 2D-объёме:** по всей двумерной муаровой ячейке корреляция `|ψ₂(u, v)|` с «голой» ковариантной `|ϑ₁(z − z_AB)|` равна `+0.550027`. Причина физически и математически точна: `ϑ₁(z − z_AB)` задаёт **точный голоморфный нуль и вихрь** `+1`, но сама блоховская функция `ψ_K(r)` содержит ещё гладкую необращающуюся в нуль периодическую модуляцию (локализацию плотности в области AA-укладки), которая сокращается только в отношении `ψ_k(r) / ψ_K(r)`.
### В. Честный вывод о связи с монодромией `B₂₄`
> **Статус: связь с** `B₂₄` **НЕ доказана и НЕ выведена из нечётного сектора.**
- Нечётный сектор (`θ₂`, `θ₁ = θ₃`, `ϑ₁`) с машинной точностью (`10⁻¹⁴–10⁻¹⁶`) фиксирует структуру уровня 4 (`U(1)₄`) и точный вихревой дефект `+1` в точке AB-укладки плоской зоны `Bridge G1`.
- Однако сам по себе нечётный сектор **не порождает** 24 особых слоя `I₁` эллиптической K3 и действие группы кос `B₂₄` — эта связь остаётся непроверенной рабочей гипотезой (зарезервированной за `Bridge G3`).
---
## 3. Full Source Code (`k3_bridge_f2_odd_sector.py`, exact executed code)
Полный код скрипта вынесен в GitHub: [`k3_bridge_f2_odd_sector.py`](https://github.com/semjoninkin/embeddings/blob/main/F/F2/k3_bridge_f2_odd_sector.py)
---
## 4. Related Pages (Full Bridge Spine)
- [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
- [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)
- [\[044\] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [\[044\] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f)
- [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [\[044\] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126)
- [\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [\[044\] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
- [\[044\] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2)
- [\[044\] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [\[044\] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](https://app.notion.com/p/43e90e851bce8199b9f2ce2d2869373b)
- [\[044\] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
- [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [\[044\] Bridge B: V\_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [\[042\] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
