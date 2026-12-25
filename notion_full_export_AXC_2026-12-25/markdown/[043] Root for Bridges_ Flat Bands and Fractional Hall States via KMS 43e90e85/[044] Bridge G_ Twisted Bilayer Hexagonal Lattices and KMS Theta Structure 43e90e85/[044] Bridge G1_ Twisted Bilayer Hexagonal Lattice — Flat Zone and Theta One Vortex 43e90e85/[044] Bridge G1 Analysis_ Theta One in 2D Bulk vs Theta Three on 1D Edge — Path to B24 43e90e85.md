# [044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24

**Status:** Analysis & Unverified Working Hypotheses (based on verified experiment [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)).
**Format:** Clean Unicode math, no LaTeX.
**Experiment Page:** [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
---
## 1. `ϑ₁` в 2D плоской зоне скрученного бислоя (установленный результат `Bridge G1`)
В чистом тесте [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) (`k3_bridge_g_twisted_bilayer.py`, ноль подгоночных параметров) на магическом угле `θ₁ = 1.06326°` (`α₁ = 0.58566356`, ширина зоны `max E₀(k) = 2.97 × 10⁻⁸`, щель `Δ_remote = 0.547143`) нечётная структура типа `ϑ₁(z | e^{2πi/3})` живёт **непосредственно внутри самой двумерной плоской зоны**:
- В блоховской волновой функции плоской зоны обе спинорные компоненты одновременно зануляются в точке AB-укладки `(u, v) = (1/3, 2/3)` (`|ψ₁| = 1.69 × 10⁻⁸`, `|ψ₂| = 2.45 × 10⁻⁸`).
- Вокруг этого нуля фаза `arg ψ₂(r)` совершает точный топологический обход `+1.000000000000` — точечный вихревой нуль, точно воспроизводящий поведение нечётной тета-функции Якоби `ϑ₁` на гексагональном торе `τ = e^{2πi/3}`.
---
## 2. Почему `ϑ₃` не рождается из 2D объёмной статсуммы, а живёт на 1D киральной границе (установленная граница)
- При наложении KMS-состояния `ρ_β = e^{−β H} / Z(β)` на спектр скрученного бислоя в плоской зоне получается точная энтропия `S_flat = ln(2) = 0.693147` на муаровую ячейку для всех `β`.
- Однако сама **двумерная объёмная статсумма** `Z_TBG(β) = ∑ 2 cosh(β E_n(k))` при конечных `β` является целой суммой гиперболических косинусов и **не рождает** чётный модулярный числитель `ϑ₃(0 | 4τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2 = 1 + 2 q² + 2 q⁸ + …` из [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60).
- Это в точности повторяет спектральную границу, установленную для решётки Хофштадтера в [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7) и [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90): чётный модулярный ряд `ϑ₃` появляется **только на одномерной киральной границе** (`c = 1` CFT), тогда как нечётная `ϑ₁` живёт в 2D-объёме плоской Черн-зоны.
---
## 3. Рабочая гипотеза: `ϑ₁` и `ϑ₃` как два сечения одной модулярной структуры
> **Статус: непроверенная рабочая гипотеза.**
- `ϑ₁` (в 2D-объёме плоской зоны) и `ϑ₃` (на 1D киральной границе) — это не два независимых объекта, а **два разных сечения одной и той же модулярной структуры Якоби** (в [\[044\] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60) уже проверено с точностью `10⁻¹⁶`, что `ϑ₃` переходит в `ϑ₁` сдвигом аргумента на полупериод тора `(1 + τ)/2`, а `∂_z ϑ₁(0 | τ) = 2π η(τ)³` жёстко связывает `ϑ₁` со знаменателем характера `χ₀ = Θ_{⟨v⟩} / η`).
- 2D плоская зона (с вихревыми нулями `ϑ₁` и энтропией `ln 2`) и 1D киральная граница (с вакуумным характером `ϑ₃ / η`) могут быть связаны через **одно и то же KMS-состояние** посредством соответствия «объём–граница» (`Bridge D` + `Bridge F`).
---
## 4. Непроверенная гипотеза связи с эллиптической K3 и группой кос `B₂₄`
> **Статус: непроверенная рабочая гипотеза (не доказано и не выведено из материала).**
- Монодромия группы кос `B₂₄` из [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) (действующая в 4-мерном модулярном представлении `U(1)₄` на `SL(2, ℤ)`-уровне 4) может оказаться геометрическим действием того же самого плетения / вихревой топологии, которая в реальном пространстве материала порождает вихревые нули типа `ϑ₁` (и неабелево плетение майоран в [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)).
- Прямой мост от 2D скрученного бислоя к 24 особым слоям `I₁` эллиптической K3 и решётке Пикара пока отсутствует и требует отдельного численного и алгебраического теста.
---
## 5. Честное ограничение
- Угол скручивания `θ` — внешний физический управляющий параметр материала, а не подгоночный параметр (все постоянные графена фиксированы заранее, и магический угол `1.06326°` находится сам).
- При этом **вывод группы кос** `B₂₄` **и монодромии K3 из гамильтониана скрученного бислоя пока НЕ доказан**: текущий эксперимент `Bridge G1` подтвердил только плоскую зону, вихревой нуль `+1` типа `ϑ₁`, энтропию `ln(2)` и границу «2D-объём vs 1D-граница» для KMS.
---
## 6. Related Pages (Full Bridge Spine)
- [\[044\] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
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
