# [044] Bridge H: Jacobi Identities and Theta Functions

**Status:** Reference page (Справочный раздел — не мост).
**Format:** Clean Unicode math, no LaTeX.
**Related:** [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e) · [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) · [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b) · [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
---
## 1. Четыре классические тета-функции Якоби (`ϑ₁, ϑ₂, ϑ₃, ϑ₄`)
Обозначим `q = e^{2πi τ}` (`Im(τ) > 0`, так что `q^{1/2} = e^{πi τ}`). Четыре классические тета-функции Якоби — это ряды по одномерной решётке, отличающиеся сдвигом индекса (`n` vs `n + 1/2`) и знаком `(−1)^n`:
- `ϑ₁(z | τ) = −i ∑_{n ∈ ℤ} (−1)^n q^{(n + 1/2)² / 2} e^{(2n + 1) πi z} = 2 q^{1/8} sin(π z) ∏_{n ≥ 1} (1 − q^n)(1 − e^{2πi z} q^n)(1 − e^{−2πi z} q^n)`
- `ϑ₂(z | τ) = ∑_{n ∈ ℤ} q^{(n + 1/2)² / 2} e^{(2n + 1) πi z}`
- `ϑ₃(z | τ) = ∑_{n ∈ ℤ} q^{n² / 2} e^{2n πi z}`
- `ϑ₄(z | τ) = ∑_{n ∈ ℤ} (−1)^n q^{n² / 2} e^{2n πi z}`
**Главное структурное отличие:**
- `ϑ₂, ϑ₃, ϑ₄` **— чётные по** `z` **(**`ϑ_j(−z | τ) = +ϑ_j(z | τ)`**):** при `z = 0` они **не зануляются** (давая «тета-константы» `ϑ_j(0 | τ)`), а под действием модулярной группы `SL(2, ℤ)` переставляются друг с другом (`T: ϑ₃ ↔ ϑ₄`, `S: ϑ₂ ↔ ϑ₄`), отвечая трём спин-структурам без нулевой моды (`NS–NS`, `NS–R`, `R–NS`).
- `ϑ₁(z | τ)` **— единственная нечётная (**`ϑ₁(−z | τ) = −ϑ₁(z | τ)`**):** при `z = 0` (и в каждом узле решётки `z ∈ ℤ + τ ℤ` на торе) она имеет **простой нуль** с обходом фазы на `2π` вокруг нуля. Под действием `SL(2, ℤ)` она не переходит в `ϑ₂, ϑ₃, ϑ₄`, а остаётся инвариантной с точностью до фазы и множителя.
---
## 2. Наш вакуумный ряд из `Pre-Bridge 0` — чётная `ϑ₃`
В [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) ортогональный вектор `v = P − S − 2F` в решётке Пикара нашей K3 имеет норму `|v²| = 4`. Тета-ряд его чётной подрешётки ранга 1 `Λ = ⟨v⟩` равен:
- `Θ_{⟨v⟩}(q) = ∑_{n ∈ ℤ} q^{2 n²} = 1 + 2 q² + 2 q⁸ + 2 q¹⁸ + … = ϑ₃(0 | 4τ)`
То есть числитель вакуумного характера `χ₀(τ) = Θ_{⟨v⟩}(q) / η(τ)` топологического порядка `U(1)₄` — это именно **чётная тета-функция Якоби** `ϑ₃` (вакуумный сектор без нулевой моды).
---
## 3. Роль `ϑ₁`: точечные топологические дефекты, майорановские квазичастицы и K3
- **Точечные топологические дефекты на торе:** любая квазипериодическая волновая функция на торе, которая обязана зануляться в точке дефекта `z = z₀` с вихревым обходом фазы `2π`, строится из `ϑ₁(z − z₀ | τ)`. В дробном квантовом эффекте Холла на торе плоский фактор `∏_{i < j} (z_i − z_j)` заменяется на `∏_{i < j} ϑ₁(z_i − z_j | τ)` — каждый нуль `ϑ₁` задаёт локализованный дефект / квазичастицу.
- **Майорановские нулевые моды в секторе Рамона–Рамона (**`R–R`**):** для свободного фермиона с периодическими граничными условиями по обоим циклам тора `Tr_R((−1)^F q^{L₀ − c/24}) = ϑ₁(0 | τ) / η(τ) = 0`. Зануление при `z = 0` вызвано именно нулевой модой Майораны (`E = 0`, как в [\[044\] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)): парные состояния `+1` и `−1` сокращаются, пока не добавлен дефект/твист `z ≠ 0` или производная по `z`.
- **Поверхности K3 (**[**\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3**](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)**):** для K3 именно `ϑ₁(z | τ)` входит в базовую слабую форму Якоби `ϕ_{−2,1}(τ, z) = −ϑ₁(z | τ)² / η(τ)⁶` (генератор эллиптического рода K3 и знаменателя Борчердса), где нули `ϑ₁` задают дивизоры особых циклов.
---
## 4. Тождества Якоби и разложение тета-ряда от `v`
Алгебраические связи между четырьмя функциями Якоби:
- **Знаменитое тождество Якоби (**`aequatio identica satis abstrusa`**):**
`ϑ₃(0 | τ)⁴ = ϑ₂(0 | τ)⁴ + ϑ₄(0 | τ)⁴`
- **Тождество для производной** `ϑ₁` **в нуле (связь с функцией Дедекинда** `η(τ)`**):**
`∂_z ϑ₁(0 | τ) = π ϑ₂(0 | τ) ϑ₃(0 | τ) ϑ₄(0 | τ) = 2π η(τ)³`
- **Тождества удвоения (разложение нашего тета-ряда** `Θ_{⟨v⟩}(q)` **из** `Pre-Bridge 0`**):**
    - `Θ_{⟨v⟩}(q) = ϑ₃(0 | 4τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2`  *(сумма по чётным* `n = 2m`*, дающая* `q^{2 m²}`*)*
    - `ϑ₂(0 | 4τ) = (ϑ₃(0 | τ) − ϑ₄(0 | τ)) / 2`  *(сумма по нечётным* `n = 2m + 1`*, отвечающая смежному классу решётки)*
    - `ϑ₃(0 | 2τ)² = (ϑ₃(0 | τ)² + ϑ₄(0 | τ)²) / 2` и `ϑ₂(0 | 2τ)² = (ϑ₃(0 | τ)² − ϑ₄(0 | τ)²) / 2`
Эти тождества напрямую выражают разложение решёточного тета-ряда от `v` (и смежных классов дискриминантной группы `A_M ≅ ℤ/4ℤ`) через базовые тета-константы `ϑ₂, ϑ₃, ϑ₄`, а производная `∂_z ϑ₁(0 | τ) = 2π η(τ)³` связывает их со знаменателем `η(τ)` в характере `χ₀(τ) = Θ_{⟨v⟩}(q) / η(τ)`.
---
## 5. Проверенные обзорные источники
1. [Don Zagier — 1-2-3 of Modular Forms (Utrecht Lectures, MPIM Bonn, PDF)](https://people.mpim-bonn.mpg.de/zagier/files/tex/UtrechtLectures/UtBook.pdf) — классический тета-ряд Якоби `θ(τ) = ∑_{m ∈ ℤ} q^{m²}`, преобразования на уровне `Γ₀(4)`, суммы квадратов и связь с модулярными формами.
2. [Noam Elkies — Lattices, Linear Codes, and Invariants (Harvard Math 272, PDF)](https://people.math.harvard.edu/~elkies/M272.19/sep04.pdf) — тета-ряды решёток `Θ_L(q) = ∑_{x ∈ L} q^{Q(x)/2}` от простейших чётных решёток до `E₈`, вес `rank(L) / 2` и уровень.
3. [Wolfram MathWorld — Jacobi Theta Functions](https://mathworld.wolfram.com/JacobiThetaFunctions.html) — справочник по всем четырём функциям `ϑ₁, ϑ₂, ϑ₃, ϑ₄`, тета-константам при `z = 0`, тождествам и различиям обозначений в учебниках.
4. [Alexei N. Skorobogatov — Mainz Lectures on K3 Surfaces and the Kuga–Satake Variety (Imperial College, PDF)](https://www.ma.ic.ac.uk/~anskor/mainz1.pdf) — связь решётки `H²(X, ℤ)` поверхности K3, алгебры Клиффорда `C⁺(P)` и абелева многообразия Куги–Сатаке `KS_X`.
---
## 6. Related Pages (Full Bridge Spine)
- [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
- [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [\[044\] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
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
