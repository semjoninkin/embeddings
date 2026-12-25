# [044] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure

**Status:** Thesis Hub (Bridge G — Active; G1, G1 Analysis, G2 & G3 completed; G4–G5 reserved for concrete 2D materials & experimental verification merged from former H).
**Format:** Clean Unicode math, no LaTeX.
**Parent / Reference:** [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e) · [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60) · [\[044\] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f) · [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
---
## 1. Тезис моста G
Два скрученных слоя гексагональной решётки топологического двумерного материала (при внешнем физическом угле скручивания `θ`, без подгоночных параметров) через KMS-состояние `ρ_β = e^{−β H} / Z(β)` порождают структуру тета-функций и произведений Якоби:
- В двумерной плоской зоне при магическом угле — нечётную структуру `ϑ₁(z | τ)` с точечным вихревым нулём (обход фазы `+1`) и вырожденную энтропию `ln(2)`.
- На одномерной киральной границе — чётный модулярный ряд `ϑ₃` (вакуумный характер `Θ_{⟨v⟩} / η = (ϑ₃ + ϑ₄) / (2η)` из [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)).
> **Непроверенная рабочая гипотеза:** связь с эллиптической поверхностью K3 (`y² = x³ + (t⁸ − 1)x + t¹²`, 24 особых слоя `I₁`) и монодромией группы кос `B₂₄` из [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) остаётся **непроверенной гипотезой** и пока не выведена из гамильтониана материала.
---
## 2. Эксперименты и разборы моста G
### Выполненные
- **G1 (эксперимент, выполнен):** [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) — хиральный скрученный бислой (`dim H = 244`, ноль свободных параметров кроме угла `θ`): магический угол `α₁ = 0.58566356` (`θ₁ = 1.06326°`), точная плоская зона (`max E₀ = 2.97 × 10⁻⁸`), вихрь `+1` типа `ϑ₁` в точке AB-укладки `(1/3, 2/3)`, энтропия `S_flat = ln(2)`, и честная проверка, что 2D объёмная статсумма `Z_TBG(β)` не рождает `ϑ₃` при конечных `β`.
- **G1 Analysis (разбор, выполнен):** [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014) — разбор разделения «`ϑ₁` в 2D-объёме vs `ϑ₃` на 1D киральной границе», рабочая гипотеза двух сечений одной модулярной структуры через KMS-состояние, непроверенная гипотеза пути к `B₂₄` и честные ограничения.
- **G2 (эксперимент, выполнен):** [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c) — проверка чётного ряда `ϑ₃` (`χ₀ = (ϑ₃ + ϑ₄)/(2η)`) на 1D киральной границе скрученного бислоя при `θ₁ = 1.06326°` без свободных параметров: объёмное `C = +1.000000`, экспоненциальная локализация `ξ_edge = 1.442695` муаровых периодов (`R² = 1.0`, `75%` на `y = 0`), совпадение `Z_edge` с `χ₀` во всех 6 точках `F1/F2/F3` до `3.238 × 10⁻¹⁶` и корреляция на 1D-границе с единичным дефектом `+1` равная `+0.993745` (`99.37%`).
- **G3 (эксперимент, выполнен — чистая фальсификация):** [\[044\] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad) — прямой тест `H_TBG` (`θ₁ = 1.06326°`, `N_y = 24`, ноль свободных параметров): подтверждены `C = +1.000000`, единичный дефект `+1` вокруг AB (`winding = +1.000000000000`), спектральный поток Вильсона `|dW₁/dk₂| = 1` и 1 киральная ветвь на край (`c = 1`, `U(1)₁`); опровергнуто возникновение `B₂₄` / `U(1)₄` из одного невзаимодействующего слоя (`rank = 1`, коммутатор `|W₁ W₂ W₁⁻¹ W₂⁻¹ − 1| = 4.441 × 10⁻¹⁶`, прямое `Z_H(β)` зависит только от `Im(τ)`).
### Зарезервированные будущие эксперименты
- **Тезис по конкретным 2D-материалам и лабораторной проверке (перенесён из бывшего хаба** `H` **как зарезервированные будущие эксперименты):** перенос проверенной без свободных параметров структуры KMS / тета-функций Якоби из идеального хирального бислоя на реальные двумерные материалы и измеримые в лаборатории сигнатуры:
    - **G4 (зарезервирован — бывший резерв** `H2`**):** нехиральный скрученный бислой графена (TBG, `w₀ > 0`, `w₀ / w₁ ≈ 0.7–0.8`) — проверка топологической устойчивости единичного дефекта (`unit defect`, вихрь `+1` в точке AB-укладки) при включении реального AA-туннелирования и моделирование **STM-карты нуля в точке AB**.
    - **G5 (зарезервирован — бывший резерв** `H3`**):** скрученный дителлурид молибдена (`tMoTe₂`) с дробными изоляторами Черна (FCI) без внешнего магнитного поля и **тепловой эффект Холла (**`κ_xy`**) на 1D киральной границе** (проверка центрального заряда `c = 1`, отвечающего за множитель `e^{−2πi/24}` в KMS-характере `χ_a = θ_a / η`).
---
## 3. Related Pages (Full Bridge Spine)
- [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [\[044\] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)
- [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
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
- 📄 [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](%5B044%5D%20Bridge%20G_%20Twisted%20Bilayer%20Hexagonal%20Lattices%20and%20KMS%20Theta%20Structure%2043e90e85/%5B044%5D%20Bridge%20G1_%20Twisted%20Bilayer%20Hexagonal%20Lattice%20%E2%80%94%20Flat%20Zone%20and%20Theta%20One%20Vortex%2043e90e85.md)
- 📄 [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](%5B044%5D%20Bridge%20G_%20Twisted%20Bilayer%20Hexagonal%20Lattices%20and%20KMS%20Theta%20Structure%2043e90e85/%5B044%5D%20Bridge%20G2_%20Theta%203%20on%201D%20Boundary%20of%20Twisted%20Bilayer%20%E2%80%94%20Bulk-Edge%20KMS%20Correspondence%2043f90e85.md)
- 📄 [\[044\] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](%5B044%5D%20Bridge%20G_%20Twisted%20Bilayer%20Hexagonal%20Lattices%20and%20KMS%20Theta%20Structure%2043e90e85/%5B044%5D%20Bridge%20G3_%20Direct%20Hamiltonian%20Monodromy%20%E2%80%94%20Testing%20B24%20and%20U%281%294%20Without%20Intermediate%20Theta%20Series%2043f90e85.md)
- 📄 [\[044\] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](%5B044%5D%20Bridge%20G_%20Twisted%20Bilayer%20Hexagonal%20Lattices%20and%20KMS%20Theta%20Structure%2043e90e85/%5B044%5D%20Bridge%20GG_%203D%20Bulk%20Defect%20Geometry%20%E2%80%94%20Chiral%20Bobber,%20%7B7,%203,%203%7D%20Honeycomb%20and%20Non-Abelian%20Monodromy%2043f90e85.md)
