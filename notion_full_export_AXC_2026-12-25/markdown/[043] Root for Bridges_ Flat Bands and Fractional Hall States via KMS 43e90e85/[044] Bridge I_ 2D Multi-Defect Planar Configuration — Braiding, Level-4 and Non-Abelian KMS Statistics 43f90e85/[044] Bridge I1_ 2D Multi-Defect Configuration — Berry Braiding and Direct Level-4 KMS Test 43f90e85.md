# [044] Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test

**Status:** Completed — Executed with Zero Free Parameters (`k3_bridge_i1_defect_configuration.py`).
**Format:** Clean Unicode math, no LaTeX.
**Parent Thesis / Cross-References:** [\[044\] Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419) · [\[044\] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad) · [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c) · [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506) · [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a) · [\[044\] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)
---
## 1. Тезис эксперимента `Bridge I1`
Первый вычислительный тест под тезисом [\[044\] Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419): проверить напрямую в 2D-плоскости без свободных подгоночных параметров, как переход от **одиночного невзаимодействующего бислоя** (`Bridge G3`, абелев ранг `1`, `U(1)₁`) к **совместной 2D-конфигурации нескольких единичных дефектов** `+1` **и взаимодействующей плоской зоне** `C = +1` порождает:
1. неабелевы унитарные матрицы Берри–Вильчека–Зи `U(σ₁), U(σ₂) ∈ U(2)` при адиабатическом обмене дефектов (`[U(σ₁), U(σ₂)] ≠ 0`, соотношение Артина `σ₁ σ₂ σ₁ = σ₂ σ₁ σ₂`);
2. точный 4-секторный уровень `U(1)₄` (`d_gs = 4`, некоммутирующая матричная алгебра петель Вильсона `W₁ W₂ = (−i) W₂ W₁`) и прямое KMS-состояние `Z_conf(β) → 4`, `S_KMS → ln(4)` без подстановки промежуточных тета-рядов.
---
## 2. Verified Numerical Results (Zero Free Parameters)
![bridge_i1_defect_configuration.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/I/I1/bridge_i1_defect_configuration.png)
### 0) Контрольный базис из `Bridge G3` (одиночный невзаимодействующий слой)
- Хиральный бислой при `α₁ = 0.58566356` (`θ₁ = 1.06326°`): `E₀(K) = 6.052 × 10⁻¹³`, `Δ_remote = 0.788087`, `winding(ψ₂)` вокруг точки AB `= +1.000000000000`.
- Открытый цилиндр `N_y = 24`: `2` нулевые моды в щели (`1` киральная ветвь на край → `U(1)₁`, абелева голономия ранга `1`).
### 1) Блок 1: 2D-конфигурация `N = 4` единичных дефектов `+1` в плоскости
- Положения четырёх вихрей в плоскости: `v₁ = (−2.4, 0)`, `v₂ = (−0.8, 0)`, `v₃ = (+0.8, 0)`, `v₄ = (+2.4, 0)`.
- Прямой обход фазы вокруг каждого из 4 ядер: `+1.000000000000` на всех четырёх дефектах.
- Ранг вырожденного подпространства чётной чётности (4 спаренных вихря в хиральной `C = +1` зоне): `d = 2 (> 1)`.
### 2) Блок 2: Адиабатический обмен дефектов — неабелевы `2 × 2` матрицы Берри–Вильчека–Зи
- Постоянная адиабатическая щель вдоль обоих замкнутых Y-контуров обмена: `min(Δ₁) = 2.000000`, `min(Δ₂) = 2.000000`.
- Вычисленные прямым численным параллельным переносом (SVD-проекция собственных векторов `H(t)`):
    - `U(σ₁) = [[+0.707107 − 0.707107i, 0], [0, +0.707107 + 0.707107i]]` (`= diag(e^{−iπ/4}, e^{+iπ/4})`),
    - `U(σ₂) = [[+0.707107, −0.707107i], [−0.707107i, +0.707107]]` (`= (1/√2) [[1, −i], [−i, 1]]`).
| Метрика плетения (`2 × 2` матрицы Берри) | Измеренное значение | Вывод |
| --- | --- | --- |
| Ошибка унитарности `max ‖U† U − I₂‖_F` | `1.224 × 10⁻¹⁴` | Строго унитарно |
| Коммутатор `‖U(σ₁) U(σ₂) − U(σ₂) U(σ₁)‖_F` | `1.414214` (`= √2`) | **Строго неабелево** (`≠ 0`) |
| Ошибка соотношения Артина `‖U₁ U₂ U₁ − U₂ U₁ U₂‖_F` | `1.066 × 10⁻¹⁴` | **Точное плетение** (`σ₁ σ₂ σ₁ = σ₂ σ₁ σ₂`) |
### 3) Блок 3: Взаимодействующая плоская зона `C = +1` на торе `T²` при `ν = 1/4` (`N_b = 2`, `N_φ = 8`, `dim = 36`, псевдопотенциал Халдейна `V₀ + V₂`)
- Точное вырождение основного состояния (`E − E₀ < 10⁻⁶`): `d_gs = 4` (точный уровень `4`, `U(1)₄`!).
- Многочастичная топологическая щель: `Δ_mb = 0.047285`.
- Коммутатор `4 × 4` петель Вильсона / магнитных трансляций: `‖W₁ W₂ − W₂ W₁‖_F = 2.828427` (`= 2√2`, некоммутирующие!).
- Точная алгебра уровня 4: `‖W₁ W₂ W₁⁻¹ W₂⁻¹ − (−i) I₄‖_F = 6.460 × 10⁻¹⁶` (измеренная фаза плетения на торе `−0.250000`, `|phase / 2π| = 1/4`!).
| Модуль `τ` / режим | `β` | `Z_conf(β)` (без тета-рядов) | `S_KMS(β)` | Сравнение с `ln(4) = 1.386294` |
| --- | --- | --- | --- | --- |
| `0.3i` | `1.8850` | `31.556329` | `3.581894` | возбуждённые состояния активны (`β Δ_mb < 1`) |
| `0.5i` | `3.1416` | `28.956004` | `3.578867` | возбуждённые состояния активны |
| `1.0i` | `6.2832` | `23.516261` | `3.563498` | возбуждённые состояния активны |
| `2.0i` | `12.5664` | `16.034577` | `3.492175` | убывание к основному мультиплету |
| `0.25 + 0.3i` | `1.8850` | `31.556329` | `3.581894` | зависит только от `Im(τ)` |
| `e^{2πi/3}` | `5.4414` | `24.839654` | `3.568789` | возбуждённые состояния активны |
| `low-T (20 / Δ_mb)` | `422.9703` | `4.000000` | `1.386294` | **Точное совпадение** `Z → 4`**,** `S → ln(4)` |
### 4) Честный вердикт `Bridge I1`
- **Подтверждено напрямую:** (а) 2D-конфигурация из 4 спаренных единичных дефектов `+1` напрямую порождает точные неабелевы `2 × 2` матрицы Берри–Вильчека–Зи (`‖[U₁, U₂]‖_F = 1.414214`, ошибка соотношения Артина `1.066 × 10⁻¹⁴`); (б) взаимодействующая плоская зона `C = +1` на торе при `ν = 1/4` напрямую даёт точное 4-кратное вырождение `U(1)₄` (`d_gs = 4`), некоммутирующую алгебру `W₁ W₂ = (−i) W₂ W₁` (ошибка `6.460 × 10⁻¹⁶`) и низкотемпературный предел прямого KMS-состояния `Z_conf → 4.000000`, `S_KMS → ln(4) = 1.386294` без вставки тета-рядов.
- **Важная оговорка (граница между** `G3` **и** `I1`**):** неабелево плетение (`d = 2`) и уровень 4 (`d = 4`) возникают **только** при включении спаривания / межчастичного взаимодействия в многодефектной системе (подтверждая тезис `Bridge I` и объясняя отрицательный результат для одиночного невзаимодействующего слоя в `Bridge G3`). Кроме того, при конечных `β = 2π Im(τ)` прямая статсумма `Z_conf(β)` по-прежнему зависит только от `Im(τ)` и выходит на ровно 4 сектора при `β ≫ 1 / Δ_mb`.
---
## 3. Full Executed Source Code (`k3_bridge_i1_defect_configuration.py`, verbatim)
Полный код скрипта вынесен в GitHub: [`k3_bridge_i1_defect_configuration.py`](https://github.com/semjoninkin/embeddings/blob/main/I/I1/k3_bridge_i1_defect_configuration.py)
---
## 4. Related Pages (Cross-References)
- [\[044\] Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419)
- [\[044\] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad)
- [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)
- [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
- [\[044\] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
