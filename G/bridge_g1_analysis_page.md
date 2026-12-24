# [044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24

Status: Analysis & Unverified Working Hypotheses (based on verified experiment [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)).<br>Format: Clean Unicode math, no LaTeX.<br>Experiment Page: [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)

---

## 1. <code>ϑ₁</code> в 2D плоской зоне скрученного бислоя (установленный результат <code>Bridge G1</code>)

В чистом тесте [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) (<code>k3_bridge_g_twisted_bilayer.py</code>, ноль подгоночных параметров) на магическом угле <code>θ₁ = 1.06326°</code> (<code>α₁ = 0.58566356</code>, ширина зоны <code>max E₀(k) = 2.97 × 10⁻⁸</code>, щель <code>Δ_remote = 0.547143</code>) нечётная структура типа <code>ϑ₁(z | e^{2πi/3})</code> живёт непосредственно внутри самой двумерной плоской зоны:

- В блоховской волновой функции плоской зоны обе спинорные компоненты одновременно зануляются в точке AB-укладки <code>(u, v) = (1/3, 2/3)</code> (<code>|ψ₁| = 1.69 × 10⁻⁸</code>, <code>|ψ₂| = 2.45 × 10⁻⁸</code>).
- Вокруг этого нуля фаза <code>arg ψ₂(r)</code> совершает точный топологический обход <code>+1.000000000000</code> — точечный вихревой нуль, точно воспроизводящий поведение нечётной тета-функции Якоби <code>ϑ₁</code> на гексагональном торе <code>τ = e^{2πi/3}</code>.

---

## 2. Почему <code>ϑ₃</code> не рождается из 2D объёмной статсуммы, а живёт на 1D киральной границе (установленная граница)

- При наложении KMS-состояния <code>ρ_β = e^{−β H} / Z(β)</code> на спектр скрученного бислоя в плоской зоне получается точная энтропия <code>S_flat = ln(2) = 0.693147</code> на муаровую ячейку для всех <code>β</code>.
- Однако сама двумерная объёмная статсумма <code>Z_TBG(β) = ∑ 2 cosh(β E_n(k))</code> при конечных <code>β</code> является целой суммой гиперболических косинусов и не рождает чётный модулярный числитель <code>ϑ₃(0 | 4τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2 = 1 + 2 q² + 2 q⁸ + …</code> из [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60).
- Это в точности повторяет спектральную границу, установленную для решётки Хофштадтера в [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7) и [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90): чётный модулярный ряд <code>ϑ₃</code> появляется только на одномерной киральной границе (<code>c = 1</code> CFT), тогда как нечётная <code>ϑ₁</code> живёт в 2D-объёме плоской Черн-зоны.

---

## 3. Рабочая гипотеза: <code>ϑ₁</code> и <code>ϑ₃</code> как два сечения одной модулярной структуры

> Статус: непроверенная рабочая гипотеза.

- <code>ϑ₁</code> (в 2D-объёме плоской зоны) и <code>ϑ₃</code> (на 1D киральной границе) — это не два независимых объекта, а два разных сечения одной и той же модулярной структуры Якоби (в [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60) уже проверено с точностью <code>10⁻¹⁶</code>, что <code>ϑ₃</code> переходит в <code>ϑ₁</code> сдвигом аргумента на полупериод тора <code>(1 + τ)/2</code>, а <code>∂_z ϑ₁(0 | τ) = 2π η(τ)³</code> жёстко связывает <code>ϑ₁</code> со знаменателем характера <code>χ₀ = Θ_{⟨v⟩} / η</code>).
- 2D плоская зона (с вихревыми нулями <code>ϑ₁</code> и энтропией <code>ln 2</code>) и 1D киральная граница (с вакуумным характером <code>ϑ₃ / η</code>) могут быть связаны через одно и то же KMS-состояние посредством соответствия «объём–граница» (<code>Bridge D</code> + <code>Bridge F</code>).

---

## 4. Непроверенная гипотеза связи с эллиптической K3 и группой кос <code>B₂₄</code>

> Статус: непроверенная рабочая гипотеза (не доказано и не выведено из материала).

- Монодромия группы кос <code>B₂₄</code> из [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) (действующая в 4-мерном модулярном представлении <code>U(1)₄</code> на <code>SL(2, ℤ)</code>-уровне 4) может оказаться геометрическим действием того же самого плетения / вихревой топологии, которая в реальном пространстве материала порождает вихревые нули типа <code>ϑ₁</code> (и неабелево плетение майоран в [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)).
- Прямой мост от 2D скрученного бислоя к 24 особым слоям <code>I₁</code> эллиптической K3 и решётке Пикара пока отсутствует и требует отдельного численного и алгебраического теста.

---

## 5. Честное ограничение

- Угол скручивания <code>θ</code> — внешний физический управляющий параметр материала, а не подгоночный параметр (все постоянные графена фиксированы заранее, и магический угол <code>1.06326°</code> находится сам).
- При этом вывод группы кос <code>B₂₄</code> и монодромии K3 из гамильтониана скрученного бислоя пока НЕ доказан: текущий эксперимент <code>Bridge G1</code> подтвердил только плоскую зону, вихревой нуль <code>+1</code> типа <code>ϑ₁</code>, энтропию <code>ln(2)</code> и границу «2D-объём vs 1D-граница» для KMS.

---

## 6. Related Pages (Full Bridge Spine)

- [[044] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [[044] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f)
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
