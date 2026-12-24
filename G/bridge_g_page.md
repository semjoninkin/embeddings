# [044] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure

Status: Thesis Hub (Bridge G — Active; G1, G1 Analysis, G2 & G3 completed; G4–G5 reserved for concrete 2D materials & experimental verification merged from former H).<br>Format: Clean Unicode math, no LaTeX.<br>Parent / Reference: [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e) · [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60) · [[044] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f) · [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)

---

## 1. Тезис моста G

Два скрученных слоя гексагональной решётки топологического двумерного материала (при внешнем физическом угле скручивания <code>θ</code>, без подгоночных параметров) через KMS-состояние <code>ρ_β = e^{−β H} / Z(β)</code> порождают структуру тета-функций и произведений Якоби:

- В двумерной плоской зоне при магическом угле — нечётную структуру <code>ϑ₁(z | τ)</code> с точечным вихревым нулём (обход фазы <code>+1</code>) и вырожденную энтропию <code>ln(2)</code>.
- На одномерной киральной границе — чётный модулярный ряд <code>ϑ₃</code> (вакуумный характер <code>Θ_{⟨v⟩} / η = (ϑ₃ + ϑ₄) / (2η)</code> из [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)).

> Непроверенная рабочая гипотеза: связь с эллиптической поверхностью K3 (<code>y² = x³ + (t⁸ − 1)x + t¹²</code>, 24 особых слоя <code>I₁</code>) и монодромией группы кос <code>B₂₄</code> из [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) остаётся непроверенной гипотезой и пока не выведена из гамильтониана материала.

---

## 2. Эксперименты и разборы моста G

### Выполненные

- G1 (эксперимент, выполнен): [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) — хиральный скрученный бислой (<code>dim H = 244</code>, ноль свободных параметров кроме угла <code>θ</code>): магический угол <code>α₁ = 0.58566356</code> (<code>θ₁ = 1.06326°</code>), точная плоская зона (<code>max E₀ = 2.97 × 10⁻⁸</code>), вихрь <code>+1</code> типа <code>ϑ₁</code> в точке AB-укладки <code>(1/3, 2/3)</code>, энтропия <code>S_flat = ln(2)</code>, и честная проверка, что 2D объёмная статсумма <code>Z_TBG(β)</code> не рождает <code>ϑ₃</code> при конечных <code>β</code>.
- G1 Analysis (разбор, выполнен): [[044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014) — разбор разделения «<code>ϑ₁</code> в 2D-объёме vs <code>ϑ₃</code> на 1D киральной границе», рабочая гипотеза двух сечений одной модулярной структуры через KMS-состояние, непроверенная гипотеза пути к <code>B₂₄</code> и честные ограничения.
- G2 (эксперимент, выполнен): [[044] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c) — проверка чётного ряда <code>ϑ₃</code> (<code>χ₀ = (ϑ₃ + ϑ₄)/(2η)</code>) на 1D киральной границе скрученного бислоя при <code>θ₁ = 1.06326°</code> без свободных параметров: объёмное <code>C = +1.000000</code>, экспоненциальная локализация <code>ξ_edge = 1.442695</code> муаровых периодов (<code>R² = 1.0</code>, <code>75%</code> на <code>y = 0</code>), совпадение <code>Z_edge</code> с <code>χ₀</code> во всех 6 точках <code>F1/F2/F3</code> до <code>3.238 × 10⁻¹⁶</code> и корреляция на 1D-границе с единичным дефектом <code>+1</code> равная <code>+0.993745</code> (<code>99.37%</code>).
- G3 (эксперимент, выполнен — чистая фальсификация): [[044] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad) — прямой тест <code>H_TBG</code> (<code>θ₁ = 1.06326°</code>, <code>N_y = 24</code>, ноль свободных параметров): подтверждены <code>C = +1.000000</code>, единичный дефект <code>+1</code> вокруг AB (<code>winding = +1.000000000000</code>), спектральный поток Вильсона <code>|dW₁/dk₂| = 1</code> и 1 киральная ветвь на край (<code>c = 1</code>, <code>U(1)₁</code>); опровергнуто возникновение <code>B₂₄</code> / <code>U(1)₄</code> из одного невзаимодействующего слоя (<code>rank = 1</code>, коммутатор <code>|W₁ W₂ W₁⁻¹ W₂⁻¹ − 1| = 4.441 × 10⁻¹⁶</code>, прямое <code>Z_H(β)</code> зависит только от <code>Im(τ)</code>).

### Зарезервированные будущие эксперименты

- Тезис по конкретным 2D-материалам и лабораторной проверке (перенесён из бывшего хаба <code>H</code> как зарезервированные будущие эксперименты): перенос проверенной без свободных параметров структуры KMS / тета-функций Якоби из идеального хирального бислоя на реальные двумерные материалы и измеримые в лаборатории сигнатуры:
  - G4 (зарезервирован — бывший резерв <code>H2</code>): нехиральный скрученный бислой графена (TBG, <code>w₀ > 0</code>, <code>w₀ / w₁ ≈ 0.7–0.8</code>) — проверка топологической устойчивости единичного дефекта (<code>unit defect</code>, вихрь <code>+1</code> в точке AB-укладки) при включении реального AA-туннелирования и моделирование STM-карты нуля в точке AB.
  - G5 (зарезервирован — бывший резерв <code>H3</code>): скрученный дителлурид молибдена (<code>tMoTe₂</code>) с дробными изоляторами Черна (FCI) без внешнего магнитного поля и тепловой эффект Холла (<code>κ_xy</code>) на 1D киральной границе (проверка центрального заряда <code>c = 1</code>, отвечающего за множитель <code>e^{−2πi/24}</code> в KMS-характере <code>χ_a = θ_a / η</code>).

---

## 3. Related Pages (Full Bridge Spine)

- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [[044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [[044] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)
- [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [[044] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [[044] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
- [[044] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126)
- [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [[044] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2)
- [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [[044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](https://app.notion.com/p/43e90e851bce8199b9f2ce2d2869373b)
- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [[044] Bridge B: V_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[042] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)

- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)

- [[044] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)

- [[044] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad)

- [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)
