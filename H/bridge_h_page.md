# [044] Bridge H: Jacobi Identities and Theta Functions

Status: Reference page (Справочный раздел — не мост).<br>Format: Clean Unicode math, no LaTeX.<br>Related: [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e) · [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) · [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b) · [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)

---

## 1. Четыре классические тета-функции Якоби (<code>ϑ₁, ϑ₂, ϑ₃, ϑ₄</code>)

Обозначим <code>q = e^{2πi τ}</code> (<code>Im(τ) > 0</code>, так что <code>q^{1/2} = e^{πi τ}</code>). Четыре классические тета-функции Якоби — это ряды по одномерной решётке, отличающиеся сдвигом индекса (<code>n</code> vs <code>n + 1/2</code>) и знаком <code>(−1)^n</code>:

- <code>ϑ₁(z | τ) = −i ∑_{n ∈ ℤ} (−1)^n q^{(n + 1/2)² / 2} e^{(2n + 1) πi z} = 2 q^{1/8} sin(π z) ∏_{n ≥ 1} (1 − q^n)(1 − e^{2πi z} q^n)(1 − e^{−2πi z} q^n)</code>
- <code>ϑ₂(z | τ) = ∑_{n ∈ ℤ} q^{(n + 1/2)² / 2} e^{(2n + 1) πi z}</code>
- <code>ϑ₃(z | τ) = ∑_{n ∈ ℤ} q^{n² / 2} e^{2n πi z}</code>
- <code>ϑ₄(z | τ) = ∑_{n ∈ ℤ} (−1)^n q^{n² / 2} e^{2n πi z}</code>

Главное структурное отличие:

- <code>ϑ₂, ϑ₃, ϑ₄</code> — чётные по <code>z</code> (<code>ϑ_j(−z | τ) = +ϑ_j(z | τ)</code>): при <code>z = 0</code> они не зануляются (давая «тета-константы» <code>ϑ_j(0 | τ)</code>), а под действием модулярной группы <code>SL(2, ℤ)</code> переставляются друг с другом (<code>T: ϑ₃ ↔ ϑ₄</code>, <code>S: ϑ₂ ↔ ϑ₄</code>), отвечая трём спин-структурам без нулевой моды (<code>NS–NS</code>, <code>NS–R</code>, <code>R–NS</code>).
- <code>ϑ₁(z | τ)</code> — единственная нечётная (<code>ϑ₁(−z | τ) = −ϑ₁(z | τ)</code>): при <code>z = 0</code> (и в каждом узле решётки <code>z ∈ ℤ + τ ℤ</code> на торе) она имеет простой нуль с обходом фазы на <code>2π</code> вокруг нуля. Под действием <code>SL(2, ℤ)</code> она не переходит в <code>ϑ₂, ϑ₃, ϑ₄</code>, а остаётся инвариантной с точностью до фазы и множителя.

---

## 2. Наш вакуумный ряд из <code>Pre-Bridge 0</code> — чётная <code>ϑ₃</code>

В [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) ортогональный вектор <code>v = P − S − 2F</code> в решётке Пикара нашей K3 имеет норму <code>|v²| = 4</code>. Тета-ряд его чётной подрешётки ранга 1 <code>Λ = ⟨v⟩</code> равен:

- <code>Θ_{⟨v⟩}(q) = ∑_{n ∈ ℤ} q^{2 n²} = 1 + 2 q² + 2 q⁸ + 2 q¹⁸ + … = ϑ₃(0 | 4τ)</code>

То есть числитель вакуумного характера <code>χ₀(τ) = Θ_{⟨v⟩}(q) / η(τ)</code> топологического порядка <code>U(1)₄</code> — это именно чётная тета-функция Якоби <code>ϑ₃</code> (вакуумный сектор без нулевой моды).

---

## 3. Роль <code>ϑ₁</code>: точечные топологические дефекты, майорановские квазичастицы и K3

- Точечные топологические дефекты на торе: любая квазипериодическая волновая функция на торе, которая обязана зануляться в точке дефекта <code>z = z₀</code> с вихревым обходом фазы <code>2π</code>, строится из <code>ϑ₁(z − z₀ | τ)</code>. В дробном квантовом эффекте Холла на торе плоский фактор <code>∏_{i < j} (z_i − z_j)</code> заменяется на <code>∏_{i < j} ϑ₁(z_i − z_j | τ)</code> — каждый нуль <code>ϑ₁</code> задаёт локализованный дефект / квазичастицу.
- Майорановские нулевые моды в секторе Рамона–Рамона (<code>R–R</code>): для свободного фермиона с периодическими граничными условиями по обоим циклам тора <code>Tr_R((−1)^F q^{L₀ − c/24}) = ϑ₁(0 | τ) / η(τ) = 0</code>. Зануление при <code>z = 0</code> вызвано именно нулевой модой Майораны (<code>E = 0</code>, как в [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)): парные состояния <code>+1</code> и <code>−1</code> сокращаются, пока не добавлен дефект/твист <code>z ≠ 0</code> или производная по <code>z</code>.
- Поверхности K3 ([[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)): для K3 именно <code>ϑ₁(z | τ)</code> входит в базовую слабую форму Якоби <code>ϕ_{−2,1}(τ, z) = −ϑ₁(z | τ)² / η(τ)⁶</code> (генератор эллиптического рода K3 и знаменателя Борчердса), где нули <code>ϑ₁</code> задают дивизоры особых циклов.

---

## 4. Тождества Якоби и разложение тета-ряда от <code>v</code>

Алгебраические связи между четырьмя функциями Якоби:

- Знаменитое тождество Якоби (<code>aequatio identica satis abstrusa</code>):<br><code>ϑ₃(0 | τ)⁴ = ϑ₂(0 | τ)⁴ + ϑ₄(0 | τ)⁴</code>
- Тождество для производной <code>ϑ₁</code> в нуле (связь с функцией Дедекинда <code>η(τ)</code>):<br><code>∂_z ϑ₁(0 | τ) = π ϑ₂(0 | τ) ϑ₃(0 | τ) ϑ₄(0 | τ) = 2π η(τ)³</code>
- Тождества удвоения (разложение нашего тета-ряда <code>Θ_{⟨v⟩}(q)</code> из <code>Pre-Bridge 0</code>):
  - <code>Θ_{⟨v⟩}(q) = ϑ₃(0 | 4τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2</code>  (сумма по чётным <code>n = 2m</code>, дающая <code>q^{2 m²}</code>)
  - <code>ϑ₂(0 | 4τ) = (ϑ₃(0 | τ) − ϑ₄(0 | τ)) / 2</code>  (сумма по нечётным <code>n = 2m + 1</code>, отвечающая смежному классу решётки)
  - <code>ϑ₃(0 | 2τ)² = (ϑ₃(0 | τ)² + ϑ₄(0 | τ)²) / 2</code> и <code>ϑ₂(0 | 2τ)² = (ϑ₃(0 | τ)² − ϑ₄(0 | τ)²) / 2</code>

Эти тождества напрямую выражают разложение решёточного тета-ряда от <code>v</code> (и смежных классов дискриминантной группы <code>A_M ≅ ℤ/4ℤ</code>) через базовые тета-константы <code>ϑ₂, ϑ₃, ϑ₄</code>, а производная <code>∂_z ϑ₁(0 | τ) = 2π η(τ)³</code> связывает их со знаменателем <code>η(τ)</code> в характере <code>χ₀(τ) = Θ_{⟨v⟩}(q) / η(τ)</code>.

---

## 5. Проверенные обзорные источники

1. [Don Zagier — 1-2-3 of Modular Forms (Utrecht Lectures, MPIM Bonn, PDF)](https://people.mpim-bonn.mpg.de/zagier/files/tex/UtrechtLectures/UtBook.pdf) — классический тета-ряд Якоби <code>θ(τ) = ∑_{m ∈ ℤ} q^{m²}</code>, преобразования на уровне <code>Γ₀(4)</code>, суммы квадратов и связь с модулярными формами.
2. [Noam Elkies — Lattices, Linear Codes, and Invariants (Harvard Math 272, PDF)](https://people.math.harvard.edu/~elkies/M272.19/sep04.pdf) — тета-ряды решёток <code>Θ_L(q) = ∑_{x ∈ L} q^{Q(x)/2}</code> от простейших чётных решёток до <code>E₈</code>, вес <code>rank(L) / 2</code> и уровень.
3. [Wolfram MathWorld — Jacobi Theta Functions](https://mathworld.wolfram.com/JacobiThetaFunctions.html) — справочник по всем четырём функциям <code>ϑ₁, ϑ₂, ϑ₃, ϑ₄</code>, тета-константам при <code>z = 0</code>, тождествам и различиям обозначений в учебниках.
4. [Alexei N. Skorobogatov — Mainz Lectures on K3 Surfaces and the Kuga–Satake Variety (Imperial College, PDF)](https://www.ma.ic.ac.uk/~anskor/mainz1.pdf) — связь решётки <code>H²(X, ℤ)</code> поверхности K3, алгебры Клиффорда <code>C⁺(P)</code> и абелева многообразия Куги–Сатаке <code>KS_X</code>.

---

## 6. Related Pages (Full Bridge Spine)

- [[044] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
- [[044] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [[044] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [[044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [[044] Bridge B: V_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[042] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
