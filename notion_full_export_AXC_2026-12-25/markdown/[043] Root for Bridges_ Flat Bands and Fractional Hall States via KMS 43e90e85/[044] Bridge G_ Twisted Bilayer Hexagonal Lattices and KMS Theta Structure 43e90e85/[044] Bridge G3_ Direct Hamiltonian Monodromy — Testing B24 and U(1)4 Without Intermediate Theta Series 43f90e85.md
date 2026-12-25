# [044] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series

**Status:** Completed — Clean Falsification Test Executed (Zero Free Parameters; `k3_bridge_g3_monodromy_hamiltonian.py`).
**Format:** Clean Unicode math, no LaTeX.
**Parent / Reference:** [\[044\] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4) · [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) · [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c) · [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506) · [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a) · [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
---
## 1. Тезис `Bridge G3` (прямая фальсификационная проверка без промежуточных тета-рядов и без K3)
Проверялся главный открытый вопрос серии `G`: порождает ли **сама динамика одиночного модельного гамильтониана** хирального скрученного бислоя `H_TBG` (`θ₁ = 1.06326°`, `α₁ = 0.58566356`, плоская 2D евклидова гексагональная решётка, муаровый тор `τ = e^{2πi/3}`, цилиндр `N_y = 24`) напрямую **монодромию группы кос** `B₂₄`**, 24 параболические матрицы Пикара–Лефшеца и уровень** `U(1)₄` — без подстановки промежуточных тета-рядов и без внешней K3-поверхности?
---
## 2. Verified Numerical Results (Zero Free Parameters)
![bridge_g3_monodromy_hamiltonian.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/G/G3/bridge_g3_monodromy_hamiltonian.png)
> **Примечание к Панели 4 (**`2D Phase Portrait of psi_2 Around AB`**):** циклическая цветовая карта фазы `arg(ψ₂)` (`−π…+π`), линии уровня амплитуды `|ψ₂|` вокруг нуля в точке `AB = (1/3, 2/3)` (белая звезда) и нормированные стрелки поля `(Re ψ₂, Im ψ₂) / |ψ₂|` наглядно показывают один полный оборот (`360°`, `winding = +1`) всех цветов и стрелок вокруг точки AB.
### 1) Прямая монодромия вокруг точки AB `(1/3, 2/3)` из `H_TBG` (`dim D = 122`, `dim H_TBG = 244`)
- Число нулевых мод оператора `D` в точке `K`: `1` (в полном `H_TBG`: `2`), `E₀(K) = 6.052 × 10⁻¹³`, щель до удалённых зон `Δ_remote = 0.788087`.
| Радиус обхода `r` (доля муаровой ячейки) | Обход `winding(ψ₁)` | Обход `winding(ψ₂)` | `min |ψ₂|` на контуре |
| --- | --- | --- | --- |
| `0.02` | `0.000000000000` | `+1.000000000000` | `3.015 × 10⁻²` |
| `0.05` | `0.000000000000` | `+1.000000000000` | `7.537 × 10⁻²` |
| `0.10` | `0.000000000000` | `+1.000000000000` | `1.507 × 10⁻¹` |
| `0.15` | `0.000000000000` | `+1.000000000000` | `2.256 × 10⁻¹` |
Линейный рост `min |ψ₂| ∝ r` и стабильный обход `+1.000000000000` на всех четырёх радиусах подтверждают простой единичный вихрь (`unit defect` `+1`) на слое 2 напрямую из `H_TBG`.
### 2) Прямые петли Вильсона `W(γ₁)`, `W(γ₂)` и их коммутатор на торе Бриллюэна `T²`
- Число Черна (плакеты Фукуи–Хацугаи–Судзуки): `C = +1.000000`.
- Спектральный поток петли Вильсона `d(W₁)/dk₂`: `−1.000000` (`|поток| = 1`, совпадает с `|C| = 1`).
- Ранг расслоения плоской зоны в одной долине: `1` (строго абелева `U(1)`-голономия).
- Коммутатор `|W₁ W₂ W₁⁻¹ W₂⁻¹ − 1|`: `4.441 × 10⁻¹⁶` (ноль в пределах машинной точности).
### 3) Прямой подсчёт числа краевых ветвей на цилиндре `N_y = 24`
- Нулевых мод внутри щели при `k_u = 0` (на обоих краях суммарно): `2` (то есть ровно `1` киральная ветвь на каждый край → `c = 1`, уровень `k = 1`, сектор `U(1)₁`).
- Для уровня `U(1)₄` требуются **4** независимых топологических сектора (4-кратное вырождение основного состояния на `T²`), а для монодромии K3 / `B₂₄` — **24** особых слоя `I₁` (23 образующих Гурвица `σ₁…σ₂₃`).
### 4) Прямое KMS-состояние `Z_H(β) = Tr(e^{−β H})` без промежуточных тета-рядов
| Модуль `τ` | `β = 2π Im(τ)` | `Z_TBG(β)` | `Z_rib(|E|, β)` |
| --- | --- | --- | --- |
| `0.3i` | `1.8850` | `4.045578` | `12.611662` |
| `0.5i` | `3.1416` | `2.505525` | `6.557988` |
| `1.0i` | `6.2832` | `2.029378` | `2.763627` |
| `2.0i` | `12.5664` | `2.000149` | `2.038416` |
| `0.25 + 0.3i` | `1.8850` | `4.045578` | `12.611662` |
| `e^{2πi/3}` | `5.4414` | `2.061112` | `3.192146` |
Прямая статсумма `Z_H(β)` зависит только от `Im(τ)` (точки `0.3i` и `0.25 + 0.3i` дают тождественные значения), монотонно сходится к `2.0` при `β → ∞` и сама по себе не генерирует модулярное действие `SL(2, ℤ)` или `U(1)₄`.
### 5) Честный фальсификационный вердикт `Bridge G3`
- **Подтверждено напрямую из динамики** `H_TBG`**:** `C = +1.000000`, единичный дефект `+1` вокруг AB (`winding = +1.000000000000`), спектральный поток Вильсона `|dW₁/dk₂| = 1`, и ровно `1` киральная ветвь на край цилиндра (`c = 1`, `U(1)₁`).
- **Опровергнуто для одиночного невзаимодействующего бислоя:** сама по себе динамика одного гамильтониана `H_TBG` (без промежуточных тета-рядов и без внешней K3-поверхности) даёт **строго абелеву** `U(1)`**-голономию ранга 1** (`|W₁ W₂ W₁⁻¹ W₂⁻¹ − 1| = 4.441 × 10⁻¹⁶`) и **НЕ порождает** ни неабелеву группу кос `B₂₄`, ни 24 параболические матрицы Пикара–Лефшеца, ни 4-секторный уровень `U(1)₄`.
- **Что необходимо физически для выхода на** `U(1)₄` **и** `B₂₄`**:** дополнительная структура сверх одного невзаимодействующего слоя — межэлектронные взаимодействия / дробное заполнение `ν = 1/4` (дробный изолятор Черна, зарезервировано в `G5`) и/или семейство из 24 независимых дефектов (как в алгебраической конструкции [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)).
### 6) Непроверенные гипотезы (ремарка)
> **Статус: непроверенная рабочая гипотеза (не выведена и не проверена численно в** `Bridge G3`**).**
>
> - **Переход в 3D-объём, киральный боббер и** `{7, 3, 3}`**:** киральный боббер (`chiral bobber`, Zhao–Yan–Dong, `arXiv:2607.04266`) и символ Шлефли `{7, 3, 3}` (трёхмерные гиперболические соты) могут быть связаны с единичным вихрем `+1` из `Bridge G3` через переход в 3D-объём. В 2D боббер схлопывается в обычный вихрь (фаза делает один полный оборот `360°` вокруг оси), но третья координата и точка Блоха, делающие дефект боббером, пропадают. Геометрия `{7, 3, 3}` рассматривается как кандидат на геометрию 3D-объёма, в которой боббер мог бы существовать целиком, а не как двумерная проекция.
> - **Взаимодействие нескольких дефектов и неабелева монодромия:** конфигурация нескольких дефектов, встроенных в геометрическую структуру, может порождать унитарную переменную, задающую неабелеву монодромию следующего уровня; одного изолированного дефекта недостаточно для суждения об унитарности.
> - **Направление причинности:** KMS-состояние и неабелева статистика должны рождаться из взаимодействия дефектов, а не наоборот.
---
## 3. Full Source Code (`k3_bridge_g3_monodromy_hamiltonian.py`, exact executed code)
Полный код скрипта вынесен в GitHub: [`k3_bridge_g3_monodromy_hamiltonian.py`](https://github.com/semjoninkin/embeddings/blob/main/G/G3/k3_bridge_g3_monodromy_hamiltonian.py)
---
## 4. Related Pages (Full Bridge Spine)
- [\[044\] Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419)
- [\[044\] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)
- [\[044\] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)
- [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
- [\[044\] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f)
- [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
