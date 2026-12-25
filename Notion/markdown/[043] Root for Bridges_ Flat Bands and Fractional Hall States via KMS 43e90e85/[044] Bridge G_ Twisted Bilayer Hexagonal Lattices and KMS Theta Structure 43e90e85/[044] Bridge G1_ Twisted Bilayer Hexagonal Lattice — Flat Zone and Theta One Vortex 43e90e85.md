# [044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex

**Status:** Completed — First Clean Test (Zero Free Parameters Except External Twist Angle `θ`; `k3_bridge_g_twisted_bilayer.py`).
**Format:** Clean Unicode math, no LaTeX.
**Parent / Reference:** [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014) · [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e) · [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60) · [\[044\] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f) · [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
---
## 1. Experiment Setup (Zero Free Parameters)
Построен минимальный хиральный гамильтониан двух скрученных слоёв гексагональной решётки (модель Бистритцера–Макдональда / Тарнопольского–Кручкова–Вишваната на гексагональном муаровом торе `τ = e^{2πi/3}`):
- `H_chiral(k) = [[0, D†(k)], [D(k), 0]]` на 61 векторе обратной муаровой решётки (оболочка `R = 4`, размерность `D`: `122 × 122`, размерность `H`: `244 × 244`).
- Единственный внешний физический параметр — угол скручивания `θ` (входящий через безразмерную межслойную связь `α(θ) = w₁ / (ℏ v_F k_θ)`, `k_θ = 2 k_D sin(θ / 2)`, стандартные константы графена `a = 2.46 Å`, `ℏ v_F = 5.944 eV·Å`, `w₁ = 110 meV`, **ноль подгоночных параметров**).
- Проверены три вопроса:
    1. Появляется ли точная плоская зона при сканировании `θ` (магический угол `α₁`)?
    2. Несёт ли блоховская волновая функция плоской зоны `ψ_K(r)` нуль и вихревой обход фазы типа нечётной функции Якоби `ϑ₁(z | e^{2πi/3})`?
    3. Что происходит при наложении теплового KMS-состояния `ρ_β = e^{−β H} / Z(β)` на спектр скрученного бислоя в сравнении с `Θ_{⟨v⟩}(τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2` из [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)?
---
## 2. Verified Numerical Results (Zero Parameter Fitting)
![bridge_g_twisted_bilayer.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/G/G1/bridge_g_twisted_bilayer.png)
### А. Извлечение плоской зоны при магическом угле и вихревой нуль типа `ϑ₁`
- Первая магическая связь: `α₁ = 0.58566356` (физический угол скручивания `θ₁ = 1.06326°`).
- Максимальная энергия плоской зоны по всей сетке `12 × 12` зоны Бриллюэна: `max E₀(k) = 2.968 × 10⁻⁸`.
- Щель до первой удалённой зоны: `Δ_remote = 0.547143` (в единицах `ℏ v_F k_θ`), отношение плоскостности `Δ_remote / max E₀ = 1.843 × 10⁷`.
- Невязка нулевого вектора `‖D(K₁) v₀‖ = 6.051 × 10⁻¹³`.
- Одновременный нуль обеих спинорных компонент в точке AB-укладки `(u, v) = (1/3, 2/3)`: `|ψ₁| = 1.690 × 10⁻⁸`, `|ψ₂| = 2.452 × 10⁻⁸`, отношение `min |ψ| / max |ψ| = 1.837 × 10⁻⁸`.
- Топологическое число обхода фазы `arg ψ₂(r)` вокруг нуля в `(1/3, 2/3)`: `+1.000000000000` (точный `+1` вихрь, совпадающий со структурой нечётной `ϑ₁(z | e^{2πi/3})` из `Bridge F1`).
### Б. Честная сверка KMS-состояния `Z(β)` с `Θ_{⟨v⟩}(i β / 2π) = (ϑ₃ + ϑ₄)/2` из `Bridge F1`
| `β` | `Z_flat(β)` на ячейку | `S_flat(β)` на ячейку | `Z_12band(β)` на ячейку | `Bridge F1`: `Θ_{⟨v⟩}(i β / 2π)` | `Z_flat / (2 · Θ_{⟨v⟩})` |
| --- | --- | --- | --- | --- | --- |
| `0.50` | `2.000000` | `0.693147` (`= ln 2`) | `13.6993` | `1.7726372048` | `0.56413123` |
| `1.00` | `2.000000` | `0.693147` (`= ln 2`) | `19.5935` | `1.2713415222` | `0.78657071` |
| `2.00` | `2.000000` | `0.693147` (`= ln 2`) | `58.8494` | `1.0366315028` | `0.96466295` |
| `4.00` | `2.000000` | `0.693147` (`= ln 2`) | `915.4057` | `1.0006709253` | `0.99932952` |
| `6.00` | `2.000000` | `0.693147` (`= ln 2`) | `17897.9875` | `1.0000122884` | `0.99998771` |
| `10.00` | `2.000000` | `0.693147` (`= ln 2`) | `8449432.4086` | `1.0000000041` | `1.00000000` |
### Честный итог проверки (граница между тем, что родилось, и тем, что нет)
1. **Что точно родилось без подгонки:**
    - Точная плоская зона (`max E₀ = 2.97 × 10⁻⁸`) при магическом угле `α₁ = 0.58566` (`θ₁ = 1.063°`).
    - В самой плоской зоне KMS-состояние даёт точную вырожденную энтропию `S_flat = ln(2) = 0.693147` на муаровую ячейку для всех `β` (прямой отголосок `ln(2)` из `Bridge D2` и `Bridge E`).
    - В блоховской волновой функции плоской зоны на гексагональном торе `τ = e^{2πi/3}` рождается **точный вихревой нуль типа нечётной** `ϑ₁` (обход фазы `+1.000000000000` в точке AB-укладки `(1/3, 2/3)`).
2. **Честная граница (что НЕ рождается само в 2D-объёме):**
    - Объёмная 2D-статсумма `Z_TBG(β) = ∑ 2 cosh(β E_n(k))` — целая сумма гиперболических косинусов (как 2D-объём Хофштадтера в [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)), поэтому она **сама по себе не порождает** модулярный числитель `ϑ₃(0 | 4τ) = (ϑ₃ + ϑ₄)/2 = 1 + 2 q² + 2 q⁸ + …` при конечных `β` (при `β → ∞` оба стремятся к вакуумной константе `1`, но при малых `β` ведут себя по-разному).
    - Картина точно повторяет разделение из `Bridge C` и `Bridge D`: **нечётная** `ϑ₁(z | τ)` **живёт прямо в 2D блоховской волновой функции плоской Черн-зоны (**`C = ±1`**)**, а **чётный ряд** `ϑ₃` **(**`Θ_{⟨v⟩} = (ϑ₃ + ϑ₄)/2`**) принадлежит 1D киральной границе**, если вырезать край этого топологического материала.
---
## 3. Theoretical Analysis & Working Hypotheses
Подробный разбор разделения «`ϑ₁` в 2D-объёме vs `ϑ₃` на 1D киральной границе», гипотеза единой модулярной структуры и непроверенная гипотеза связи с эллиптической K3 и группой кос `B₂₄` вынесены на отдельную страницу: [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014).
---
## 4. Full Source Code (`k3_bridge_g_twisted_bilayer.py`)
Полный код скрипта вынесен в GitHub: [`k3_bridge_g_twisted_bilayer.py`](https://github.com/semjoninkin/embeddings/blob/main/G/G1/k3_bridge_g_twisted_bilayer.py)
---
## 5. Related Pages (Full Bridge Spine)
- [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [\[044\] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)
- [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [\[044\] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f)
- [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [\[044\] Bridge B: V\_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [\[042\] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
- 📄 [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](%5B044%5D%20Bridge%20G1_%20Twisted%20Bilayer%20Hexagonal%20Lattice%20%E2%80%94%20Flat%20Zone%20and%20Theta%20One%20Vortex%2043e90e85/%5B044%5D%20Bridge%20G1%20Analysis_%20Theta%20One%20in%202D%20Bulk%20vs%20Theta%20Three%20on%201D%20Edge%20%E2%80%94%20Path%20to%20B24%2043e90e85.md)
