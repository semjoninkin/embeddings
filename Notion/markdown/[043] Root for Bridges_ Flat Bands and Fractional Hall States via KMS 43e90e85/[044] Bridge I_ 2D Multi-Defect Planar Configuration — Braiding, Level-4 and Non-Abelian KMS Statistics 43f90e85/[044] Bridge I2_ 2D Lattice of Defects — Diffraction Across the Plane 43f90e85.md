# [044] Bridge I2: 2D Lattice of Defects — Diffraction Across the Plane

**Status:** Completed — Executed with Zero Free Parameters (`k3_bridge_i2_defect_lattice.py`).
**Format:** Clean Unicode math, no LaTeX.
**Parent Thesis / Cross-References:** [\[044\] Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419) · [\[044\] Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test](https://app.notion.com/p/43f90e851bce81bbab21f3accbdfdefa) · `Bridge I3` (резерв на странице `Bridge I`) · [\[044\] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad) · [\[044\] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)
---
## 1. Тезис эксперимента `Bridge I2`
Переход от одномерной цепочки дефектов в плоскости (`Bridge I1`) к **полноценной 2D-репрезентации взаимодействия дефектов**: периодической двумерной решётке `4 × 4` (16 единичных вихрей `+1`) на плоскости, построенной без свободных подгоночных параметров.
- Вместо одномерной дифракции (как на щели) 2D-решётка порождает **полную двумерную дифракционную решётку Брэгга по всей плоскости** `(k_x, k_y)` с точной 2D-изотропией.
- Проверяется, сохраняются ли на 2D-решётке неабелевы `2 × 2` матрицы Берри при горизонтально-вертикальных обменах на плакете и точный 4-секторный уровень `U(1)₄` (включая устойчивость при деформации 2D-решётки).
---
## 2. Verified Numerical Results (Zero Free Parameters)
![bridge_i2_defect_lattice.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/I/I2/bridge_i2_defect_lattice.png)
### 0) Контрольный базис из `Bridge G3`
- Хиральный бислой при `α₁ = 0.58566356` (`θ₁ = 1.06326°`): `E₀(K) = 3.720 × 10⁻¹⁵`, `Δ_remote = 0.788087`, `AB winding(ψ₂) = +1.000000000000`, цилиндр `N_y = 24` → `2` моды (`U(1)₁`, абелев ранг `1`).
### 1) Блок 1: Периодическая 2D-решётка `4 × 4` единичных дефектов `+1` (16 вихрей)
- Прямой обход фазы вокруг каждого из 16 вихрей решётки Абрикосова / `ϑ₁`: `min = +1.000000000000`, `max = +1.000000000000` (максимальное отклонение от `+1` по всем 16 ядрам: `2.220 × 10⁻¹⁶`).
- Связанная 2D `π`-потоковая решётка майорановских мод: ширина блоховской зоны `2.828427` (`= 2√2`), `4` дираковских узла; ранг вырожденного подпространства на элементарном `2 × 2` плакете: `d = 2 (> 1)`.
### 2) Блок 2: Полная 2D-дифракционная картина `I(k_x, k_y)` по плоскости (против 1D-цепочки)
| Метрика 2D-дифракции | 2D-решётка `4 × 4` (`Bridge I2`) | 1D-цепочка (`Bridge I1` контроль) |
| --- | --- | --- |
| Изотропия `min(⟨k_x²⟩, ⟨k_y²⟩) / max` | `1.000000` (точная 2D-симметрия) | `0.674751` (одномерная анизотропия) |
| Число 2D-пиков Брэгга (`I > 1% max`) | `8` (`4` осевых + `4` диагональных) | — |
| Доля внеосевой 2D-дифракции (`k_x ≠ 0, k_y ≠ 0`) | `0.041427` | — |
| Главные пики `(±1, 0), (0, ±1) · (2π/a)` | `I_norm = 1.000000` | — |
| Диагональные пики `(±1, ±1) · (2π/a)` | `I_norm = 0.043214` (`= e^{−π}`) | — |
### 3) Блок 3: Сохранение неабелевых матриц Берри и уровня `U(1)₄` на 2D-решётке
#### (а) 2D-плетение на плакете (горизонтальный обмен `σ_x`, вертикальный `σ_y`, противоположное ребро `σ_x'`)
| Метрика 2D-плетения Берри | Измеренное значение | Вывод |
| --- | --- | --- |
| Постоянная адиабатическая щель `min(Δ)` | `2.0000` на всех трёх контурах | Адиабатичность соблюдена |
| Ошибка унитарности `max ‖U† U − I₂‖_F` | `1.167 × 10⁻¹⁴` | Строго унитарно |
| 2D-коммутатор `‖U(σ_x) U(σ_y) − U(σ_y) U(σ_x)‖_F` | `1.414214` (`= √2`) | **Неабелевость сохраняется** |
| Ошибка соотношения Артина `‖U_x U_y U_x − U_y U_x U_y‖_F` | `6.974 × 10⁻¹⁵` | **Точное плетение** |
| Локальность противоположных рёбер `‖[U(σ_x), U(σ_x')]‖_F` | `3.355 × 10⁻¹⁵` | **Точная 2D-локальность** |
#### (б) Устойчивость уровня `U(1)₄` на 2D-торе (`ν = 1/4`, `N_b = 2`, `N_φ = 8`)
| Геометрия 2D-решётки | `d_gs` | Щель `Δ_mb` | `‖[W₁, W₂]‖_F` | Ошибка `W₁ W₂ = (−i) W₂ W₁` | Фаза `/ 2π` | Низкотемп. KMS (`20 / Δ_mb`) |
| --- | --- | --- | --- | --- | --- | --- |
| Квадратная (`L_x / L_y = 1.00`) | `4` | `0.047285` | `2.828427` | `6.460 × 10⁻¹⁶` | `−0.250000` | `Z = 4.000000`, `S = 1.386294 = ln(4)` |
| Деформированная (`L_x / L_y = 1.25`) | `4` | `0.040062` | `2.828427` | `2.408 × 10⁻¹⁵` | `−0.250000` | `Z = 4.000000`, `S = 1.386294 = ln(4)` |
### 4) Честный вердикт `Bridge I2`
- **Подтверждено напрямую:** (а) периодическая 2D-решётка `4 × 4` из 16 единичных вихрей `+1` (точность накрутки `2.220 × 10⁻¹⁶` по всем 16 ядрам) даёт полноценную 2D-дифракционную решётку Брэгга по всей плоскости (`8` пиков `> 1%`, точная 2D-изотропия `1.000000` против `0.674751` у 1D-цепочки, диагональные пики `I = e^{−π} = 0.043214`); (б) неабелевы `2 × 2` матрицы Берри на 2D-плакете полностью сохраняются (`‖[U_x, U_y]‖_F = 1.414214`, ошибка Артина `6.974 × 10⁻¹⁵`, локальность противоположных рёбер `3.355 × 10⁻¹⁵`); (в) точное 4-кратное вырождение `U(1)₄` (`d_gs = 4`), алгебра `W₁ W₂ = (−i) W₂ W₁` (ошибка `≤ 2.408 × 10⁻¹⁵`) и низкотемпературное прямое KMS-состояние `Z → 4`, `S → ln(4)` устойчиво сохраняются как на квадратной, так и на деформированной 2D-решётке.
---
## 3. Full Executed Source Code (`/workspace/k3_bridge_i2_defect_lattice.py`, verbatim)
Полный код скрипта вынесен в GitHub: [`k3_bridge_i2_defect_lattice.py`](https://github.com/semjoninkin/embeddings/blob/main/I/I2/k3_bridge_i2_defect_lattice.py)
---
## 4. Related Pages (Cross-References)
- [\[044\] Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419) (включая зарезервированный тезис `Bridge I3`)
- [\[044\] Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test](https://app.notion.com/p/43f90e851bce81bbab21f3accbdfdefa)
- [\[044\] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad)
- [\[044\] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
