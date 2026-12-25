# [044] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence

**Status:** Completed — Clean Test Executed (Zero Free Parameters; `k3_bridge_g2_edge_theta3.py`).
**Format:** Clean Unicode math, no LaTeX.
**Parent / Reference:** [\[044\] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4) · [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) · [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506) · [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a) · [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
---
## 1. Тезис `Bridge G2` (замыкание петли «`ϑ₁` в 2D-объёме ↔ `ϑ₃` на 1D-крае» через KMS)
В [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) и [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506) подтверждено, что в двумерной плоской зоне скрученного бислоя на магическом угле `θ₁ = 1.06326°` (`α₁ = 0.58566356`, гексагональный тор `τ = e^{2πi/3}`) живёт **нечётный единичный дефект** (`unit defect`, вихрь `+1` типа `ϑ₁` в точке AB-укладки `(1/3, 2/3)`), а сама 2D объёмная статсумма `Z_TBG(β)` не рождает чётный ряд `ϑ₃`.
В `Bridge G2` без свободных параметров проверены:
1. Число Черна плоской зоны `C = +1` непосредственно из гамильтониана скрученного бислоя `dim H = 244` (`α₁ = 0.58566356`, `θ₁ = 1.06326°`) и удалённая щель `Δ_remote` в точке `K`.
2. Локализация и экспоненциальное затухание 1D киральной краевой моды в секторе `C = +1` на открытом цилиндре (`N_y = 24` муаровых слоёв, масштаб щели `Δ_remote`, ноль подгоночных параметров).
3. Совпадение 1D краевой KMS-статсуммы `Z_edge(τ)` с чётным вакуумным характером `χ₀(τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / (2 η(τ))` во всех 6 точках `Bridge F1/F2/F3` (`0.3i`, `0.5i`, `1.0i`, `2.0i`, `0.25 + 0.3i`, `e^{2πi/3}`).
4. Прямая корреляция на 1D-границе `v = 0` между блоховской волновой функцией `|ψ₂(u, 0)|` из `Bridge G1` и сдвинутой на полупериод `|ϑ₃(z − z_AB + (1 + τ)/2 | τ)|`.
---
## 2. Verified Numerical Results (Zero Free Parameters)
![bridge_g2_edge_theta3.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/G/G2/bridge_g2_edge_theta3.png)
> **Примечание к Панели 1:** киральный перекрёсток на спектре цилиндра восстановлен окраской ветвей по стороне пространственной локализации `⟨y⟩` (синяя — левый край `y ≈ 0`, красная — правый край `y ≈ N_y − 1`), с сохранением цвета через `E = 0` и без изменения физических собственных значений (конечная щель гибридизации `2 |E_edge(0)| ≈ 7.05 × 10⁻⁸` при `N_y = 24` оставлена нетронутой).
### А. 2D-объём `Bridge G1` и локализация 1D киральной краевой моды (`N_y = 24`)
- **Точный 2D-объём скрученного бислоя (**`α₁ = 0.58566356`**,** `θ₁ = 1.06326°`**):**
    - Энергия плоской зоны в `K`: `E₀(K) = 6.052 × 10⁻¹³`.
    - Щель до удалённых зон в `K`: `Δ_remote = 0.788087`.
    - Топологическое число Черна (метод плакетов Фукуи–Хацугаи–Судзуки): `C = +1.000000` (точное целое `+1`).
- **1D киральная краевая мода на открытом цилиндре (**`N_y = 24` **муаровых слоёв,** `C = +1`**, щель** `Δ_remote = 0.788087`**):**
    - Энергия нулевой моды при `k_u = 0`: `|E_edge(0)| = 3.523 × 10⁻⁸`.
    - Вес на самом крайнем слое (`y = 0`): `75.00%` (`0.750000`); в первых 3 слоях (`y = 0..2`): `98.44%` (`0.984375`).
    - Длина экспоненциального затухания вглубь 2D-объёма: `ξ_edge = 1.442695` (`= 1 / ln 2`) муаровых периодов, `R² = 1.000000000000`.
### Б. 1D краевая KMS-статсумма `Z_edge(τ)` vs чётный вакуумный характер `χ₀(τ) = (ϑ₃ + ϑ₄) / (2η)` во всех 6 точках `F1/F2/F3`
| Модуль `τ` | Отн. ошибка `Z_edge` (сход.) | Отн. ошибка (`N_cut = 12`) | Отн. ошибка (`N_cut = 24`) | Сдвиг `ϑ₃ ↔ ϑ₁` | `∂_z ϑ₁(0) = 2π η³` |
| --- | --- | --- | --- | --- | --- |
| `0.3i` | `3.238 × 10⁻¹⁶` | `2.688 × 10⁻¹¹` | `3.238 × 10⁻¹⁶` | `2.409 × 10⁻¹⁶` | `6.368 × 10⁻¹⁶` |
| `0.5i` | `0.000` | `0.000` | `0.000` | `4.118 × 10⁻¹⁶` | `1.443 × 10⁻¹⁵` |
| `1.0i` | `0.000` | `0.000` | `0.000` | `4.518 × 10⁻¹⁶` | `3.118 × 10⁻¹⁶` |
| `2.0i` | `1.315 × 10⁻¹⁶` | `1.315 × 10⁻¹⁶` | `1.315 × 10⁻¹⁶` | `3.652 × 10⁻¹⁶` | `5.100 × 10⁻¹⁶` |
| `0.25 + 0.3i` | `2.226 × 10⁻¹⁶` | `2.254 × 10⁻¹¹` | `2.226 × 10⁻¹⁶` | `6.048 × 10⁻¹⁶` | `4.852 × 10⁻¹⁶` |
| `e^{2πi/3}` (гексагональный тор) | `1.778 × 10⁻¹⁶` | `1.778 × 10⁻¹⁶` | `1.778 × 10⁻¹⁶` | `3.778 × 10⁻¹⁶` | `8.712 × 10⁻¹⁶` |
- **Максимальные ошибки по всем 6 точкам:** `Z_edge` vs `χ₀`: `3.238 × 10⁻¹⁶` (при конечной обрезке `N_cut = 12` ошибка в `0.3i` составляет `2.688 × 10⁻¹¹`, а при `N_cut = 24` уже достигает машинной точности `3.238 × 10⁻¹⁶`); полупериодный мост `ϑ₃ ↔ ϑ₁`: `6.048 × 10⁻¹⁶`; знаменатель `∂_z ϑ₁(0) = 2π η³`: `1.443 × 10⁻¹⁵`.
### В. Корреляция с единичным дефектом (`+1`) и честный итог по петле «объём–граница»
- На 1D-границе `v = 0` муаровой ячейки `Bridge G1` (`θ₁ = 1.06326°`):
    - `corr(|ψ₂(u, 0)|, ковариантная |ϑ₁(z − z_AB)|) = +0.993745` (`99.37%`),
    - `corr(|ψ₂(u, 0)|, сдвинутая на полупериод |ϑ₃|) = +0.993745` (`99.37%`),
    - относительное расхождение между ними вдоль границы: `6.322 × 10⁻¹⁶`.
> **Unit defect from F2 confirmed numerically as a consequence of G2:** единичный дефект (`unit defect`, вихрь `+1`) из [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506) численно подтверждён как следствие эксперимента `Bridge G2`: граничная корреляция `+0.993745` (`99.37%`) с ковариантной `|ϑ₁(z − z_AB)|` показывает, что единичный дефект, предсказанный в `F2`, возникает из расчёта «объём–граница» в `G2` не как входное условие, а как выведенный результат.
- **Итог:** петля соответствия «объём–граница» под KMS **замкнута численно без свободных параметров**: 2D-объём скрученного бислоя даёт точное `C = +1` и единичный дефект `+1` типа `ϑ₁`, а 1D киральный край этого же сектора `C = +1` экспоненциально локализован (`ξ_edge = 1.4427 L_M`, `R² = 1.0`) и воспроизводит чётный KMS-характер `χ₀ = (ϑ₃ + ϑ₄)/(2η)` до `3.2 × 10⁻¹⁶` во всех 6 точках.
- **Честная методическая оговорка:** открытый цилиндр (`N_y = 24`) в данном тесте моделирует эффективный сектор `C = +1` плоской зоны с точной щелью `Δ_remote = 0.788087` из `Bridge G1` (а не полную континуальную задачу с микроскопическим краем муаровой сверхрешётки), а переход к реальному нехиральному графену (`w₀ > 0`) и `tMoTe₂` вынесен в зарезервированные эксперименты `G4` и `G5`.
---
## 3. Full Source Code (`k3_bridge_g2_edge_theta3.py`, exact executed code)
Полный код скрипта вынесен в GitHub: [`k3_bridge_g2_edge_theta3.py`](https://github.com/semjoninkin/embeddings/blob/main/G/G2/k3_bridge_g2_edge_theta3.py)
---
## 4. Related Pages (Full Bridge Spine)
- [\[044\] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [\[044\] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad)
- [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
- [\[044\] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [\[042\] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
