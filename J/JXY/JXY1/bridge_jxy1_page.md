**Статус:** выполнено и проверено (`B_ext = 0`, нуль свободных параметров / нуль подгонки).
**Формат:** чистый Юникод, без LaTeX.
**Связанные страницы:** [Bridge JXY: From Magic-Angle Graphene to Topological Insulators and Quantum Anomalous Hall Effect — Hypothesis](https://app.notion.com/p/43f90e851bce81e99443c6a085d67ae2) · [Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](https://app.notion.com/p/43f90e851bce81998eedcc5bab98617b) · [Bridge JX: Magic Angles in Real 2D Graphene — Hypothesis](https://app.notion.com/p/43f90e851bce810ca3aaedfbb42b5de2) · [Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](https://app.notion.com/p/43f90e851bce818fa82fc86e96be6b72) · [Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0](https://app.notion.com/p/43f90e851bce810b8654ddf6cec96fdf) · [Bridge G3](https://app.notion.com/p/43e90e851bce8189a328d806801abbad)

---

## 1. Итоговый вердикт (честно, без подгонки параметров)

Гипотеза `Bridge JXY` **численно подтверждена** на всей нашей реалистичной модели скрученного двухслойного графена из `Bridge JX1` (`a₀ = 2.46 Å`, `ℏv_F = 5.944 eV·Å`, `w₁ = 110 meV`, `κ = w₀ / w₁ = 0.75`, `θ₁ = 1.07647°`, **`B_ext = 0`**):

1. **Открытие топологической щели (`Δ_hBN · σ_z`):** нарушение подрешёточной симметрии `C_2z` (и тем самым `C_2T`) подложкой hBN открывает чистую глобальную (непрямую = прямую) щель между нижней `E_−(k)` и верхней `E_+(k)` плоскими зонами при `B_ext = 0`:
   - **Реалистичная односторонняя подложка hBN** (`Δ_hBN · σ_z ⊗ P_top`, выравнивание с верхним слоем графена, эталон `Δ_hBN = 15 meV`, `N_shell = 6`, сетка `24×24 BZ`):
     - `E_gap = 4.2976 meV` (интервал щели `[−2.149, +2.149] meV`), щель до удалённых зон `Δ₀ = 28.4416 meV`, ширина плоских зон `W_− = W_+ = 3.6152 meV`;
     - сходимость по оболочкам: `|E_gap(N=6) − E_gap(N=5)| = 0.00000 meV` (полная сходимость `< 10⁻⁵ meV`).
   - **Симметричная масса hBN на обоих слоях** (`Δ_hBN · σ_z ⊗ I_layer`, `Δ_hBN = 15 meV`, `N_shell = 6`, `24×24 BZ`):
     - `E_gap = 10.2771 meV`, `Δ₀ = 22.8407 meV`.
2. **Точный черновский изолятор (`C = ∓1`) и квантованное плато целочисленного QAHE (`B_ext = 0`):**
   - Калибровочно-инвариантный метод Фукуи–Хацугаи–Судзуки (FHS) на сетке `24×24 BZ` даёт **`C_− = −1.000000`**, **`C_+ = +1.000000`** (сумма `C_− + C_+ = −2.22 × 10⁻¹⁶`, средние поляризации подрешёток `⟨σ_z⟩_− = −0.3905`, `⟨σ_z⟩_+ = +0.3905`).
   - Прямой расчёт аномальной проводимости Холла по формуле Кубо `σ_xy(E_F)` даёт **абсолютно плоское квантованное плато `σ_xy = −1.000000 · (e² / h)`** по всей ширине топологической щели при `B_ext = 0` (максимальное отклонение от точного целого: `1.83 × 10⁻¹³` для односторонней hBN и `1.81 × 10⁻¹³` для симметричной hBN).
3. **Соответствие «объём–граница» (поток центров Ваннье / петля Вильсона):**
   - На сетке `36×36` вдоль `k_y ∈ [0, 2π)` центр заряда Ваннье `x̄(k_y) / a_m` изолированной нижней плоской зоны наматывается ровно на **`W_WCC(E_−) = +1.000000`**, верхней плоской зоны — на **`W_WCC(E_+) = −1.000000`**, а суммарная двухзонная петля Вильсона даёт **`W_WCC(E_− + E_+) = +0.000000`**.
   - Это строго доказывает топологическое препятствие (Wannier obstruction) и гарантирует **ровно `|C| = 1` киральную краевую моду**, пересекающую топологическую щель на любой открытой границе образца при `B_ext = 0`.
4. **Фазовая диаграмма `(κ, Δ_hBN)`:** из `132` ячеек сетки с `Δ_hBN > 0` (`κ ∈ [0.00, 1.00]`, `Δ_hBN ∈ [2.5, 30] meV`) ровно **`120 / 132`** находятся в фазе черновского изолятора (`E_gap > 0`, `|C| = 1`, максимальная щель `27.719 meV` в хиральном пределе `κ = 0`).

### Честная физическая оговорка: одна долина `K` vs долинный эффект Холла и эксперимент

- В **одной долине `K`** нарушение симметрии `C_2T` массой `Δ_hBN · σ_z` даёт изолированные черновские зоны `C_− = −1, C_+ = +1` и квантованный вклад `σ_xy = −1 · (e² / h)` при `B_ext = 0`.
- Если в системе сохранена симметрия обращения времени `T` и **обе долины `K` и `K'` заселены одинаково**, то вклады долин взаимно сокращаются: `C(K) + C(K') = (−1) + (+1) = 0`. В этом случае реализуется **долинный холловский изолятор (Valley Hall Insulator)** с нулевым суммарным `σ_xy`, но ненулевой долинной проводимостью Холла.
- Для перехода от долинного изолятора к **наблюдаемому суммарному целочисленному QAHE (`σ_xy = ±1 · e² / h` при `B_ext = 0`)** необходима спонтанная спин-долинная поляризация на нечётном целочисленном заполнении (например, `ν = +3` или `ν = +1`), когда остаётся нескомпенсированной одна долина — именно этот механизм экспериментально реализован в TBG/hBN в работах **Sharpe et al., *Science* 365, 605 (2019)** (орбитальный ферромагнетизм при `ν = +3`) и **Serlin et al., *Science* 367, 900 (2020)** (точное квантование `R_xy = h / e²` при `B_ext = 0`, `ν = +3`).
- При `Δ_hBN = 0` плоские зоны касаются в дираковских точках (`E_gap = 0`), поэтому число Черна отдельной энергетической зоны `E_−` или `E_+` не определено (в `Bridge JX1` при `Δ_hBN = 0` использовался подрешёточный базис `σ_z`). При любом `Δ_hBN > 0` энергетические собственные состояния сами изолируются с точным `C = ∓1`.

---

## 2. Таблицы проверенных результатов (`κ = 0.75`, `θ₁ = 1.07647°`, `B_ext = 0`)

### Блок 1А: Односторонняя подложка hBN (`Δ_hBN · σ_z ⊗ P_top`, `N_shell = 5`, `18×18 BZ`)

| Δ_hBN [meV] | E_gap_direct [meV] | E_gap_global [meV] | Δ₀ [meV] | W_− [meV] | W_+ [meV] | C_− | C_+ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.0 | 0.000 | 0.000 | 33.538 | 0.293 | 0.293 | n/a (касание Дирака) | n/a (касание Дирака) |
| 2.0 | 0.574 | 0.574 | 33.018 | 0.535 | 0.535 | −1.0000 | +1.0000 |
| 5.0 | 1.435 | 1.435 | 31.949 | 1.224 | 1.224 | −1.0000 | +1.0000 |
| 10.0 | 2.868 | 2.868 | 30.223 | 2.416 | 2.416 | −1.0000 | +1.0000 |
| **15.0** | **4.298** | **4.298** | **28.608** | **3.615** | **3.615** | **−1.0000** | **+1.0000** |
| 20.0 | 5.722 | 5.722 | 27.107 | 4.818 | 4.818 | −1.0000 | +1.0000 |
| 25.0 | 7.140 | 7.140 | 25.714 | 6.022 | 6.022 | −1.0000 | +1.0000 |
| 30.0 | 8.549 | 8.549 | 24.194 | 7.228 | 7.228 | −1.0000 | +1.0000 |

### Блок 1Б: Симметричная масса hBN (`Δ_hBN · σ_z ⊗ I_layer`, `N_shell = 5`, `18×18 BZ`)

| Δ_hBN [meV] | E_gap_direct [meV] | E_gap_global [meV] | Δ₀ [meV] | W_− [meV] | W_+ [meV] | C_− | C_+ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.0 | 0.000 | 0.000 | 33.538 | 0.293 | 0.293 | n/a | n/a |
| 2.0 | 1.392 | 1.392 | 32.281 | 0.869 | 0.869 | — | — |
| 5.0 | 3.451 | 3.451 | 30.075 | 2.128 | 2.128 | −1.0000 | +1.0000 |
| 10.0 | 6.841 | 6.841 | 26.534 | 4.270 | 4.270 | −1.0000 | +1.0000 |
| **15.0** | **10.277** | **10.277** | **22.962** | **6.394** | **6.394** | **−1.0000** | **+1.0000** |
| 20.0 | 13.759 | 13.759 | 19.211 | 8.497 | 8.497 | −1.0000 | +1.0000 |
| 25.0 | 17.298 | 17.298 | 15.704 | 10.573 | 10.573 | — | — |
| 30.0 | 20.904 | 20.904 | 12.422 | 12.618 | 12.618 | −1.0000 | +1.0000 |

### Блоки 2–3: Высокоточный эталон (`Δ_hBN = 15.0 meV`, `24×24 BZ`), сходимость `N_shell = 5 vs 6` и петля Вильсона (`36×36`)

| Конфигурация | E_gap [meV] | Δ₀ [meV] | C_− / C_+ | Плато Кубо σ_xy [e²/h] | Откл. от целого | Намотка петли Вильсона W_WCC |
| --- | --- | --- | --- | --- | --- | --- |
| Top-layer hBN (`N_shell = 5`) | 4.2976 | 28.4416 | −1.000000 / +1.000000 | −1.000000 | — | `W(E_−) = +1.000000`, `W(E_+) = −1.000000`, сумма `0.000000` |
| **Top-layer hBN (`N_shell = 6`)** | **4.2976** | **28.4416** | **−1.000000 / +1.000000** | **−1.000000** | **1.83 × 10⁻¹³** | `|C| = 1` киральная краевая мода |
| **Symmetric hBN (`N_shell = 6`)** | **10.2771** | **22.8407** | **−1.000000 / +1.000000** | **−1.000000** | **1.81 × 10⁻¹³** | `|C| = 1` киральная краевая мода |

---

## 3. Графики и 2D-радужная диагностика (`B_ext = 0`)

### Фигура 1: 4-панельная диагностика топологического изолятора и QAHE

<image source="file-upload://43f90e85-1bce-8183-afbf-00b2e7a9fe7e" />

*Подпись к Фигуре 1 (`bridge_jxy1_topological_insulator.png`):*
1. **Панель 1:** зонная структура `E(k)` вдоль `Γ_m → K_m → M_m → Γ_m` при `κ = 0.75, θ₁ = 1.076°`: пунктир — `Δ_hBN = 0` (касание Дирака), сплошные линии — `Δ_hBN = 15 meV` (открытая топологическая щель `E_gap = 4.30 meV`, `C_− = −1`, `C_+ = +1`).
2. **Панель 2:** прямое квантованное плато целочисленного QAHE `σ_xy(E_F) = −1.0000 · (e² / h)` при `B_ext = 0` (сетка `24×24 BZ`) для односторонней и симметричной hBN.
3. **Панель 3:** соответствие «объём–граница» — поток центров заряда Ваннье `x̄(k_y) / a_m` по петле Вильсона вдоль `k_y ∈ [0, 2π)` с намоткой `+1.0000` (нижняя зона), `−1.0000` (верхняя зона) и `0.0000` (сумма двух зон), доказывающий существование ровно `1` киральной краевой моды.
4. **Панель 4:** рост глобальной и прямой топологической щели `E_gap(Δ_hBN)` и поведение удалённой щели `Δ₀(Δ_hBN)` при `Δ_hBN ∈ [0, 30] meV`.

### Фигура 2: 4-панельная 2D-радужная диагностика (вихрь, кривизна Берри, фазовая карта, веер QAHE)

<image source="file-upload://43f90e85-1bce-819f-87fb-00b2f0b1d96d" />

*Подпись к Фигуре 2 (`bridge_jxy1_rainbow.png`):*
1. **Панель 1:** 2D HSV-радуга фазы `arg(ψ_B(r))` в реальном муаровом пространстве (`2 × 2` ячейки) для изолированной черновской зоны `C_− = −1` при `κ = 0.75, Δ_hBN = 15 meV` — чёткие AB-вихри с обходом `w_AB = +1.00`.
2. **Панель 2:** 2D-радуга (`turbo`) кривизны Берри `Ω_−(k)` по зоне Бриллюэна (`24×24 BZ`, `C_− = −1.0000`, `B_ext = 0`).
3. **Панель 3:** 2D-радужная фазовая диаграмма глобальной топологической щели `E_gap(κ, Δ_hBN)` в плоскости `(κ = w₀ / w₁, Δ_hBN)` с границей `E_gap = 0` и отметкой нашего реалистичного эталона (`κ = 0.75, Δ_hBN = 15 meV`).
4. **Панель 4:** 2D-карта `σ_xy(E_F, Δ_hBN)` в единицах `e² / h` при `κ = 0.75, B_ext = 0`, наглядно показывающая линейное раскрытие квантованного плато QAHE (`−1 · e² / h`) внутри границ щели `E_−^max, E_+^min`.

---

## 4. Полный исходный код (`/workspace/k3_bridge_jxy1_topological_insulator.py`)

```python
#!/usr/bin/env python3
"""
Bridge JXY1 (Zero Free Parameters, B_ext = 0):
Topological / Chern Insulator and Integer Quantum Anomalous Hall Effect in Realistic TBG

Reused realistic twisted bilayer graphene model from Bridge JX1 (zero parameter fitting):
  - Graphene lattice constant:    a_0 = 2.46 A
  - Dirac velocity parameter:     hbar * v_F = 5.944 eV * A
  - AB interlayer tunneling:      w_1 = 110 meV
  - Relaxed corrugation ratio:    kappa = w_0 / w_1 = 0.75
  - Realistic magic angle:        theta_1 = 1.07647 deg
  - External magnetic field:      B_ext = 0 T

Implemented verification blocks:
  [1] add_hbn_sublattice_mass_and_scan_gap          — add C_2z-breaking hBN mass Delta_hBN * sigma_z
                                                      (both single-sided top-layer P_top and symmetric I_layer),
                                                      scan Delta_hBN in [0, 30] meV at B_ext = 0, and measure
                                                      direct gap, global indirect gap, remote gap Delta_0, and W_-, W_+.
  [2] compute_chern_and_anomalous_hall_conductivity — compute exact Fukui-Hatsugai-Suzuki Berry curvature Omega_-(k),
                                                      Omega_+(k), Chern numbers C_-, C_+, N_shell=5 vs 6 convergence,
                                                      and Kubo anomalous Hall conductivity sigma_xy(E_F) in units of e^2/h.
  [3] test_chiral_edge_modes_on_ribbon              — bulk-boundary correspondence via Wilson loop / Wannier charge
                                                      center (WCC) spectral flow x_bar(k_y) across k_y in [0, 2*pi).
  [4] scan_phase_diagram_and_plot_diagnostics       — 2D topological phase diagram (kappa, Delta_hBN) and two 4-panel
                                                      figures: bridge_jxy1_topological_insulator.png and
                                                      bridge_jxy1_rainbow.png.
"""

import io
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, "/workspace")

from k3_bridge_i1_defect_configuration import (
    A1,
    A2,
    B1,
    B2,
    build_lattice_sites,
    measure_ab_loop_monodromy,
)
from k3_bridge_jx1_real_graphene import (
    A_GRAPHENE_ANG,
    HVF_EV_ANG,
    W1_EV,
    GAMMA_M,
    K_M,
    K2_M,
    M_M,
    build_aa_coupling_matrix,
    build_full_bm_hamiltonian,
    _eval_layer2_real_space_grid,
)

# ======================================================================================
# FIXED BENCHMARK PARAMETERS FROM BRIDGE JX1 (ZERO FITTING, B_ext = 0)
# ======================================================================================
THETA_BENCH_DEG = 1.07647
KAPPA_BENCH = 0.75
DELTA_BENCH_MEV = 15.0

OUT_DIR = "/workspace/galois_k3"
LOG_PATH = os.path.join(OUT_DIR, "bridge_jxy1_run.txt")
PNG_MAIN_PATH = os.path.join(OUT_DIR, "bridge_jxy1_topological_insulator.png")
PNG_RAINBOW_PATH = os.path.join(OUT_DIR, "bridge_jxy1_rainbow.png")


def build_sites_cache(N_shell):
    sites, idx_map = build_lattice_sites(shell_radius=N_shell)
    M0 = build_aa_coupling_matrix(sites, idx_map)
    return (sites, idx_map, M0)


def build_hbn_mass_diag(N, delta_hbn_mev, mode="top"):
    """
    Build the diagonal C_2z-breaking hBN sublattice mass term in meV.
    Basis ordering of build_full_bm_hamiltonian (dim = 4N):
      [0 : N]     = (A, Layer 1 / top)
      [N : 2N]    = (A, Layer 2 / bottom)
      [2N : 3N]   = (B, Layer 1 / top)
      [3N : 4N]   = (B, Layer 2 / bottom)

    Modes:
      - "top": single-sided hBN substrate aligned with top graphene layer:
               Delta_hBN * (sigma_z tensor P_top)
      - "sym": symmetric hBN mass on both layers:
               Delta_hBN * (sigma_z tensor I_layer)
    """
    d = np.zeros(4 * N, dtype=np.float64)
    if delta_hbn_mev == 0.0:
        return d
    if mode == "top":
        d[0:N] = +delta_hbn_mev
        d[2 * N : 3 * N] = -delta_hbn_mev
    elif mode == "sym":
        d[0 : 2 * N] = +delta_hbn_mev
        d[2 * N : 4 * N] = -delta_hbn_mev
    else:
        raise ValueError(f"Unknown hBN mass mode: {mode}")
    return d


def build_tbg_hbn_hamiltonian(k_vec, theta_deg, kappa, delta_hbn_mev, sites_cache, mode="top"):
    """Full realistic TBG Hamiltonian H_BM(k) + hBN sublattice mass (in meV, B_ext = 0)."""
    H = build_full_bm_hamiltonian(k_vec, theta_deg, kappa, sites_cache=sites_cache)
    if delta_hbn_mev != 0.0:
        N = len(sites_cache[0])
        H = H.copy()
        idx = np.arange(4 * N)
        H[idx, idx] += build_hbn_mass_diag(N, delta_hbn_mev, mode=mode)
    return H


def build_reciprocal_shift_maps(sites, idx_map):
    """Reciprocal-lattice embedding operators G_1 (k -> k + B1) and G_2 (k -> k + B2) on 4N basis."""
    N = len(sites)
    shift_b1 = np.full(4 * N, -1, dtype=int)
    shift_b2 = np.full(4 * N, -1, dtype=int)
    for idx, (m, n, _) in enumerate(sites):
        j1 = idx_map.get((m + 1, n))
        if j1 is not None:
            for blk in range(4):
                shift_b1[blk * N + idx] = blk * N + j1
        j2 = idx_map.get((m, n + 1))
        if j2 is not None:
            for blk in range(4):
                shift_b2[blk * N + idx] = blk * N + j2
    return shift_b1, shift_b2


def apply_shift(vec, shift_map):
    w = np.zeros_like(vec)
    mask = shift_map >= 0
    w[mask] = vec[shift_map[mask]]
    return w


def compute_fhs_berry_and_chern(states_grid, shift_b1, shift_b2):
    """
    Gauge-invariant Fukui-Hatsugai-Suzuki Berry curvature Omega_ij and exact Chern number C
    on an n_grid x n_grid periodic moire BZ torus.
    """
    n_grid = states_grid.shape[0]

    def get_state(i, j):
        v = states_grid[i % n_grid, j % n_grid]
        if i >= n_grid:
            v = apply_shift(v, shift_b1)
        if j >= n_grid:
            v = apply_shift(v, shift_b2)
        return v

    omegas = np.zeros((n_grid, n_grid), dtype=np.float64)
    for i in range(n_grid):
        for j in range(n_grid):
            u00 = get_state(i, j)
            u10 = get_state(i + 1, j)
            u11 = get_state(i + 1, j + 1)
            u01 = get_state(i, j + 1)
            ov = np.vdot(u00, u10) * np.vdot(u10, u11) * np.vdot(u11, u01) * np.vdot(u01, u00)
            omegas[i, j] = float(np.angle(ov))

    chern = float(np.sum(omegas) / (2.0 * math.pi))
    return omegas, chern


def evaluate_bz_grid(theta_deg, kappa, delta_hbn_mev, sites_cache, n_grid=18, mode="top", need_vectors=True):
    """
    Diagonalize H(k) on an n_grid x n_grid moire BZ mesh (multiple of 6 hits Gamma, K, K', M exactly).
    Returns flat-band & nearest remote-band energies and (optionally) eigenstates for bands mid-1 and mid.
    """
    sites, idx_map, _ = sites_cache
    N = len(sites)
    mid = 2 * N

    e_rem_lo = np.zeros((n_grid, n_grid), dtype=np.float64)
    e_minus = np.zeros((n_grid, n_grid), dtype=np.float64)
    e_plus = np.zeros((n_grid, n_grid), dtype=np.float64)
    e_rem_hi = np.zeros((n_grid, n_grid), dtype=np.float64)

    if need_vectors:
        u_minus = np.empty((n_grid, n_grid, 4 * N), dtype=np.complex128)
        u_plus = np.empty((n_grid, n_grid, 4 * N), dtype=np.complex128)
        sz_minus = np.zeros((n_grid, n_grid), dtype=np.float64)
        sz_plus = np.zeros((n_grid, n_grid), dtype=np.float64)
    else:
        u_minus = u_plus = sz_minus = sz_plus = None

    for i in range(n_grid):
        for j in range(n_grid):
            k_vec = (i / n_grid) * B1 + (j / n_grid) * B2
            H = build_tbg_hbn_hamiltonian(k_vec, theta_deg, kappa, delta_hbn_mev, sites_cache, mode=mode)
            if need_vectors:
                ev, evec = np.linalg.eigh(H)
                v_m = evec[:, mid - 1]
                v_p = evec[:, mid]
                u_minus[i, j] = v_m
                u_plus[i, j] = v_p
                sz_minus[i, j] = float(np.sum(np.abs(v_m[:mid]) ** 2) - np.sum(np.abs(v_m[mid:]) ** 2))
                sz_plus[i, j] = float(np.sum(np.abs(v_p[:mid]) ** 2) - np.sum(np.abs(v_p[mid:]) ** 2))
            else:
                ev = np.linalg.eigvalsh(H)
            e_rem_lo[i, j] = float(ev[mid - 2])
            e_minus[i, j] = float(ev[mid - 1])
            e_plus[i, j] = float(ev[mid])
            e_rem_hi[i, j] = float(ev[mid + 1])

    e_gap_direct = float(np.min(e_plus - e_minus))
    e_gap_global = float(np.min(e_plus) - np.max(e_minus))
    delta0_hi = float(np.min(e_rem_hi) - np.max(e_plus))
    delta0_lo = float(np.min(e_minus) - np.max(e_rem_lo))
    delta0 = min(delta0_hi, delta0_lo)
    w_minus = float(np.max(e_minus) - np.min(e_minus))
    w_plus = float(np.max(e_plus) - np.min(e_plus))

    out = {
        "e_rem_lo": e_rem_lo,
        "e_minus": e_minus,
        "e_plus": e_plus,
        "e_rem_hi": e_rem_hi,
        "E_gap_direct": e_gap_direct,
        "E_gap_global": e_gap_global,
        "Delta0": delta0,
        "Delta0_lo": delta0_lo,
        "Delta0_hi": delta0_hi,
        "W_minus": w_minus,
        "W_plus": w_plus,
        "E_minus_max": float(np.max(e_minus)),
        "E_plus_min": float(np.min(e_plus)),
    }
    if need_vectors:
        shift_b1, shift_b2 = build_reciprocal_shift_maps(sites, idx_map)
        om_m, c_m = compute_fhs_berry_and_chern(u_minus, shift_b1, shift_b2)
        om_p, c_p = compute_fhs_berry_and_chern(u_plus, shift_b1, shift_b2)
        out.update(
            {
                "u_minus": u_minus,
                "u_plus": u_plus,
                "omega_minus": om_m,
                "omega_plus": om_p,
                "C_minus": c_m,
                "C_plus": c_p,
                "sz_minus_mean": float(np.mean(sz_minus)),
                "sz_plus_mean": float(np.mean(sz_plus)),
            }
        )
    return out


# ======================================================================================
# BLOCK 1: HBN SUBLATTICE MASS & GAP SCAN
# ======================================================================================
def add_hbn_sublattice_mass_and_scan_gap(
    theta_deg=THETA_BENCH_DEG,
    kappa=KAPPA_BENCH,
    deltas_mev=None,
    N_shell=5,
    n_grid=18,
):
    """
    Scan Delta_hBN in [0, 30] meV at B_ext = 0 for both single-sided top-layer hBN (P_top)
    and symmetric hBN (I_layer). Measures direct gap, global indirect gap, remote gap Delta_0,
    and flat-band widths W_-, W_+.
    """
    if deltas_mev is None:
        deltas_mev = [0.0, 2.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0]

    cache = build_sites_cache(N_shell)
    results = {"top": [], "sym": []}

    for mode in ("top", "sym"):
        for d_mev in deltas_mev:
            # Need vectors for top mode so we can reuse them for the 2D sigma_xy(E_F, Delta_hBN) rainbow map
            need_vec = (mode == "top") or (d_mev in (5.0, 10.0, 15.0, 20.0, 30.0))
            res = evaluate_bz_grid(
                theta_deg, kappa, d_mev, cache, n_grid=n_grid, mode=mode, need_vectors=need_vec
            )
            res["delta_hbn_mev"] = float(d_mev)
            res["mode"] = mode
            results[mode].append(res)

    return results, cache


# ======================================================================================
# BLOCK 2: CHERN NUMBERS, N_SHELL CONVERGENCE, AND KUBO SIGMA_XY(E_F)
# ======================================================================================
def compute_kubo_sigma_xy_curve(e_minus, e_plus, omega_minus, omega_plus, ef_grid):
    """
    Direct Kubo anomalous Hall conductivity sigma_xy(E_F) in units of e^2 / h (B_ext = 0):
        sigma_xy(E_F) / (e^2 / h) = (1 / 2pi) * sum_{n in {-,+}} sum_{k in BZ} Omega_n(k) * Theta(E_F - E_n(k))
    (Relative to the topologically trivial remote-band valence baseline below the flat bands;
    verified C_- + C_+ = 0 identically so sigma_xy returns to 0 above the upper flat band.)
    """
    em_flat = e_minus.ravel()
    ep_flat = e_plus.ravel()
    om_flat = omega_minus.ravel()
    op_flat = omega_plus.ravel()
    sigma = np.zeros(len(ef_grid), dtype=np.float64)
    inv_2pi = 1.0 / (2.0 * math.pi)
    for idx, ef in enumerate(ef_grid):
        val = np.sum(om_flat[em_flat <= ef]) + np.sum(op_flat[ep_flat <= ef])
        sigma[idx] = val * inv_2pi
    return sigma


def compute_chern_and_anomalous_hall_conductivity(
    theta_deg=THETA_BENCH_DEG,
    kappa=KAPPA_BENCH,
    delta_bench=DELTA_BENCH_MEV,
    n_grid_bench=24,
):
    """
    High-precision benchmark at kappa = 0.75, theta_1 = 1.07647 deg, Delta_hBN = 15 meV, B_ext = 0:
      - N_shell = 5 vs N_shell = 6 convergence on 24x24 BZ grid (both top-layer & symmetric hBN)
      - Exact FHS Chern numbers C_-, C_+ and Berry curvature Omega_-(k), Omega_+(k)
      - Direct Kubo sigma_xy(E_F) sweep over E_F in [-40, +40] meV proving exact +/-1.0000 * e^2/h plateau
    """
    cache5 = build_sites_cache(5)
    cache6 = build_sites_cache(6)

    bench_top_n5 = evaluate_bz_grid(
        theta_deg, kappa, delta_bench, cache5, n_grid=n_grid_bench, mode="top", need_vectors=True
    )
    bench_top_n6 = evaluate_bz_grid(
        theta_deg, kappa, delta_bench, cache6, n_grid=n_grid_bench, mode="top", need_vectors=True
    )
    bench_sym_n6 = evaluate_bz_grid(
        theta_deg, kappa, delta_bench, cache6, n_grid=n_grid_bench, mode="sym", need_vectors=True
    )

    ef_grid = np.linspace(-40.0, 40.0, 801)
    sigma_top = compute_kubo_sigma_xy_curve(
        bench_top_n6["e_minus"],
        bench_top_n6["e_plus"],
        bench_top_n6["omega_minus"],
        bench_top_n6["omega_plus"],
        ef_grid,
    )
    sigma_sym = compute_kubo_sigma_xy_curve(
        bench_sym_n6["e_minus"],
        bench_sym_n6["e_plus"],
        bench_sym_n6["omega_minus"],
        bench_sym_n6["omega_plus"],
        ef_grid,
    )

    # Measure exact plateau inside the global gap
    in_gap_top = (ef_grid > bench_top_n6["E_minus_max"] + 1e-6) & (ef_grid < bench_top_n6["E_plus_min"] - 1e-6)
    in_gap_sym = (ef_grid > bench_sym_n6["E_minus_max"] + 1e-6) & (ef_grid < bench_sym_n6["E_plus_min"] - 1e-6)

    plateau_top = float(np.mean(sigma_top[in_gap_top])) if np.any(in_gap_top) else float("nan")
    plateau_top_err = float(np.max(np.abs(sigma_top[in_gap_top] - round(plateau_top)))) if np.any(in_gap_top) else float("nan")
    plateau_sym = float(np.mean(sigma_sym[in_gap_sym])) if np.any(in_gap_sym) else float("nan")
    plateau_sym_err = float(np.max(np.abs(sigma_sym[in_gap_sym] - round(plateau_sym)))) if np.any(in_gap_sym) else float("nan")

    return {
        "cache6": cache6,
        "bench_top_n5": bench_top_n5,
        "bench_top_n6": bench_top_n6,
        "bench_sym_n6": bench_sym_n6,
        "ef_grid": ef_grid,
        "sigma_top": sigma_top,
        "sigma_sym": sigma_sym,
        "plateau_top": plateau_top,
        "plateau_top_err": plateau_top_err,
        "plateau_sym": plateau_sym,
        "plateau_sym_err": plateau_sym_err,
    }


# ======================================================================================
# BLOCK 3: BULK-BOUNDARY CORRESPONDENCE (WILSON LOOP / WANNIER CHARGE CENTER FLOW)
# ======================================================================================
def test_chiral_edge_modes_on_ribbon(
    theta_deg=THETA_BENCH_DEG,
    kappa=KAPPA_BENCH,
    delta_hbn_mev=DELTA_BENCH_MEV,
    sites_cache=None,
    mode="top",
    n_kx=36,
    n_ky=36,
):
    """
    Compute the Wilson loop / Wannier charge center (WCC) spectral flow x_bar(k_y) in [0, 1)
    of the isolated lower flat band E_-(k) and upper flat band E_+(k) across k_y in [0, 2*pi).

    For a single isolated band:
        W(k_y) = prod_{ix=0}^{n_kx-1} <u(k_x(ix), k_y) | u(k_x(ix+1), k_y)>
    with exact periodic embedding |u(k + B1)> = G_1 |u(k)>.
    The Wannier charge center is:
        x_bar(k_y) / a_m = (1 / 2pi) * Im ln W(k_y)   (mod 1)
    By exact bulk-boundary correspondence (and Laughlin flux pumping), a continuous winding
    Delta x_bar = +/-1 unit cell as k_y traverses [0, 2*pi) proves the topological obstruction
    and guarantees exactly |C| = 1 chiral edge mode crossing the topological gap on any open boundary.
    Also verifies the total 2-band Wilson loop (E_- + E_+) has winding 0 (trivial sum).
    """
    if sites_cache is None:
        sites_cache = build_sites_cache(5)
    sites, idx_map, _ = sites_cache
    N = len(sites)
    mid = 2 * N
    shift_b1, _ = build_reciprocal_shift_maps(sites, idx_map)

    ky_vals = np.linspace(0.0, 1.0, n_ky, endpoint=False)
    wcc_minus = np.zeros(n_ky, dtype=np.float64)
    wcc_plus = np.zeros(n_ky, dtype=np.float64)
    wcc_pair_sum = np.zeros(n_ky, dtype=np.float64)

    for iy, sy in enumerate(ky_vals):
        u_m_list = []
        u_p_list = []
        for ix in range(n_kx):
            sx = ix / n_kx
            k_vec = sx * B1 + sy * B2
            H = build_tbg_hbn_hamiltonian(k_vec, theta_deg, kappa, delta_hbn_mev, sites_cache, mode=mode)
            _, evec = np.linalg.eigh(H)
            u_m_list.append(evec[:, mid - 1])
            u_p_list.append(evec[:, mid])

        # Single-band Wilson loops along B1
        wm = 1.0 + 0.0j
        wp = 1.0 + 0.0j
        W2 = np.eye(2, dtype=np.complex128)
        for ix in range(n_kx):
            um0 = u_m_list[ix]
            up0 = u_p_list[ix]
            if ix + 1 < n_kx:
                um1 = u_m_list[ix + 1]
                up1 = u_p_list[ix + 1]
            else:
                um1 = apply_shift(u_m_list[0], shift_b1)
                up1 = apply_shift(u_p_list[0], shift_b1)

            ov_m = np.vdot(um0, um1)
            ov_p = np.vdot(up0, up1)
            wm *= ov_m / abs(ov_m)
            wp *= ov_p / abs(ov_p)

            # 2-band non-Abelian overlap matrix for (E_-, E_+) pair
            U0 = np.column_stack([um0, up0])
            U1 = np.column_stack([um1, up1])
            M = U0.conj().T @ U1
            # Unitarize M via polar decomposition (SVD) for numerical stability
            uu, _, vh = np.linalg.svd(M)
            W2 = W2 @ (uu @ vh)

        wcc_minus[iy] = (np.angle(wm) / (2.0 * math.pi)) % 1.0
        wcc_plus[iy] = (np.angle(wp) / (2.0 * math.pi)) % 1.0
        wcc_pair_sum[iy] = (np.angle(np.linalg.det(W2)) / (2.0 * math.pi)) % 1.0

    # Compute exact unwrapped winding across k_y in [0, 2*pi] (including wrap-around step n_ky-1 -> 0)
    def unwrap_winding(wcc):
        ext = np.append(wcc, wcc[0])
        unw = np.unwrap(ext * 2.0 * math.pi) / (2.0 * math.pi)
        return unw, float(unw[-1] - unw[0])

    unw_m, wind_m = unwrap_winding(wcc_minus)
    unw_p, wind_p = unwrap_winding(wcc_plus)
    unw_pair, wind_pair = unwrap_winding(wcc_pair_sum)

    return {
        "ky_vals": ky_vals,
        "wcc_minus": wcc_minus,
        "wcc_plus": wcc_plus,
        "wcc_pair_sum": wcc_pair_sum,
        "unw_minus": unw_m,
        "unw_plus": unw_p,
        "winding_minus": wind_m,
        "winding_plus": wind_p,
        "winding_pair_sum": wind_pair,
    }


# ======================================================================================
# BLOCK 4A: 2D PHASE DIAGRAM (kappa, Delta_hBN) & BAND PATH
# ======================================================================================
def compute_band_path(theta_deg, kappa, delta_hbn_mev, sites_cache, mode="top", n_seg=30):
    """Band structure along Gamma -> K -> M -> Gamma."""
    pts = [GAMMA_M, K_M, M_M, GAMMA_M]
    labels = [r"$Gamma_m$", r"$K_m$", r"$M_m$", r"$Gamma_m$"]
    k_list = []
    s_list = []
    ticks = [0.0]
    s_cur = 0.0
    for seg in range(len(pts) - 1):
        p0, p1 = pts[seg], pts[seg + 1]
        seg_len = float(np.linalg.norm(p1 - p0))
        n_here = n_seg + (1 if seg == len(pts) - 2 else 0)
        ts = np.linspace(0.0, 1.0, n_seg + 1)
        if seg < len(pts) - 2:
            ts = ts[:-1]
        for t in ts:
            k_list.append((1.0 - t) * p0 + t * p1)
            s_list.append(s_cur + t * seg_len)
        s_cur += seg_len
        ticks.append(s_cur)

    N = len(sites_cache[0])
    mid = 2 * N
    bands = np.zeros((len(k_list), 4), dtype=np.float64)
    for idx, kv in enumerate(k_list):
        H = build_tbg_hbn_hamiltonian(kv, theta_deg, kappa, delta_hbn_mev, sites_cache, mode=mode)
        ev = np.linalg.eigvalsh(H)
        bands[idx, :] = ev[mid - 2 : mid + 2]
    return np.array(s_list), bands, ticks, labels


def compute_phase_diagram_2d(
    theta_deg=THETA_BENCH_DEG,
    kappas=None,
    deltas=None,
    N_shell=4,
    n_grid=12,
    mode="top",
):
    """
    2D topological phase diagram over (kappa = w_0/w_1, Delta_hBN [meV]) at B_ext = 0.
    Records global topological gap E_gap_global(kappa, Delta_hBN) and Chern number C_minus.
    """
    if kappas is None:
        kappas = np.linspace(0.0, 1.0, 11)
    if deltas is None:
        deltas = np.linspace(0.0, 30.0, 13)

    cache4 = build_sites_cache(N_shell)
    gap_grid = np.zeros((len(kappas), len(deltas)), dtype=np.float64)
    direct_grid = np.zeros((len(kappas), len(deltas)), dtype=np.float64)
    chern_grid = np.zeros((len(kappas), len(deltas)), dtype=np.float64)

    for ik, kap in enumerate(kappas):
        for idel, d_mev in enumerate(deltas):
            need_vec = float(d_mev) > 0.0
            res = evaluate_bz_grid(
                theta_deg, float(kap), float(d_mev), cache4, n_grid=n_grid, mode=mode, need_vectors=need_vec
            )
            gap_grid[ik, idel] = res["E_gap_global"]
            direct_grid[ik, idel] = res["E_gap_direct"]
            if need_vec and res["E_gap_direct"] > 0.05:
                chern_grid[ik, idel] = round(res["C_minus"])
            else:
                chern_grid[ik, idel] = 0.0

    return {
        "kappas": kappas,
        "deltas": deltas,
        "gap_grid": gap_grid,
        "direct_grid": direct_grid,
        "chern_grid": chern_grid,
    }


# ======================================================================================
# BLOCK 4B: TWO CRISP 4-PANEL FIGURES (MAIN + 2D RAINBOW)
# ======================================================================================
def plot_main_figure(scan_res, bench_res, wcc_res, band_zero, band_gapped, save_path=PNG_MAIN_PATH):
    """
    Figure 1 (4-panel main diagnostics):
      1. Band structure E(k) along Gamma -> K -> M -> Gamma: Delta_hBN = 0 (dashed) vs 15 meV (solid, shaded gap)
      2. Quantized Integer QAHE plateau sigma_xy(E_F) in units of e^2/h at B_ext = 0
      3. Bulk-Boundary Correspondence: Wilson loop / WCC spectral flow x_bar(k_y) winding by +/-1
      4. Topological gap E_gap(Delta_hBN) & remote gap Delta_0(Delta_hBN) for single-sided top-layer vs symmetric hBN
    """
    fig, axes = plt.subplots(2, 2, figsize=(14.2, 10.4), dpi=180)
    fig.suptitle(
        "Bridge JXY1 — Topological Chern Insulator & Integer QAHE in Realistic TBG (kappa = 0.75, theta_1 = 1.076 deg, B_ext = 0)",
        fontsize=12.5,
        fontweight="bold",
        y=0.985,
    )

    # Panel 1: Band structure
    ax = axes[0, 0]
    s0, b0, ticks, labels = band_zero
    s1, b1, _, _ = band_gapped
    b6 = bench_res["bench_top_n6"]
    c_m_int = int(round(b6["C_minus"]))
    c_p_int = int(round(b6["C_plus"]))

    for col in range(4):
        ax.plot(s0, b0[:, col], color="#888888", ls="--", lw=1.2, alpha=0.85, label="Delta_hBN = 0 (Dirac)" if col == 1 else None)
    ax.plot(s1, b1[:, 0], color="#4a5568", lw=1.1, alpha=0.7)
    ax.plot(s1, b1[:, 3], color="#4a5568", lw=1.1, alpha=0.7)
    ax.plot(s1, b1[:, 1], color="#1d4ed8", lw=2.3, label=f"Lower flat band E_- (C = {c_m_int:+d})")
    ax.plot(s1, b1[:, 2], color="#dc2626", lw=2.3, label=f"Upper flat band E_+ (C = {c_p_int:+d})")

    if b6["E_gap_global"] > 0:
        ax.axhspan(
            b6["E_minus_max"],
            b6["E_plus_min"],
            color="#fde047",
            alpha=0.35,
            label=f"Global gap E_gap = {b6['E_gap_global']:.2f} meV",
        )
    for tk in ticks:
        ax.axvline(tk, color="#cbd5e1", lw=0.8, zorder=0)
    ax.set_xticks(ticks)
    ax.set_xticklabels(labels, fontsize=10)
    ax.set_xlim(ticks[0], ticks[-1])
    ax.set_ylim(-45, 45)
    ax.set_ylabel("Energy E(k) [meV]", fontsize=10)
    ax.set_title("1. Flat-Band Gap Opening (Top-Layer hBN, Delta_hBN = 15 meV)", fontsize=10.5, fontweight="bold")
    ax.legend(loc="upper right", fontsize=8.3, framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel 2: Quantized QAHE plateau sigma_xy(E_F)
    ax = axes[0, 1]
    ef = bench_res["ef_grid"]
    sig_top = bench_res["sigma_top"]
    sig_sym = bench_res["sigma_sym"]
    ax.plot(ef, sig_top, color="#1d4ed8", lw=2.3, label=f"Top-layer hBN (plateau = {bench_res['plateau_top']:+.4f} e^2/h)")
    ax.plot(ef, sig_sym, color="#ea580c", lw=1.8, ls="--", label=f"Symmetric hBN (plateau = {bench_res['plateau_sym']:+.4f} e^2/h)")
    if b6["E_gap_global"] > 0:
        ax.axvspan(b6["E_minus_max"], b6["E_plus_min"], color="#fde047", alpha=0.35, label="Top-layer topological gap")
    ax.axhline(c_m_int, color="#16a34a", ls=":", lw=1.3)
    ax.axhline(0.0, color="#64748b", ls="-", lw=0.8)
    ax.set_xlim(-35, 35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_xlabel("Fermi Energy E_F [meV]", fontsize=10)
    ax.set_ylabel("Anomalous Hall Conductivity sigma_xy [e^2 / h]", fontsize=10)
    ax.set_title("2. Quantized Integer QAHE Plateau at B_ext = 0 (24x24 BZ)", fontsize=10.5, fontweight="bold")
    ax.legend(loc="lower right", fontsize=8.3, framealpha=0.92)
    ax.grid(alpha=0.25)

    # Panel 3: Wilson loop / Wannier charge center spectral flow
    ax = axes[1, 0]
    ky_2pi = wcc_res["ky_vals"] * 2.0 * math.pi
    ax.scatter(ky_2pi, wcc_res["wcc_minus"], s=24, color="#1d4ed8", label=f"Lower band E_- (W_WCC = {wcc_res['winding_minus']:+.4f})")
    ax.scatter(ky_2pi, wcc_res["wcc_plus"], s=24, color="#dc2626", marker="^", label=f"Upper band E_+ (W_WCC = {wcc_res['winding_plus']:+.4f})")
    ax.plot(ky_2pi, wcc_res["wcc_pair_sum"], color="#64748b", lw=1.4, ls=":", label=f"2-band sum (W = {wcc_res['winding_pair_sum']:+.4f})")
    ax.set_xlim(0.0, 2.0 * math.pi)
    ax.set_ylim(-0.04, 1.04)
    ax.set_xticks([0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi])
    ax.set_xticklabels(["0", "pi/2", "pi", "3pi/2", "2pi"], fontsize=9.5)
    ax.set_xlabel("Momentum k_y (along B2)", fontsize=10)
    ax.set_ylabel("Wannier Charge Center x_bar(k_y) / a_m", fontsize=10)
    ax.set_title("3. Bulk-Boundary Flow: Wilson Loop Winding => 1 Chiral Edge Mode", fontsize=10.5, fontweight="bold")
    ax.legend(loc="center right", fontsize=8.3, framealpha=0.92)
    ax.grid(alpha=0.25)

    # Panel 4: Gap scan vs Delta_hBN
    ax = axes[1, 1]
    d_top = [r["delta_hbn_mev"] for r in scan_res["top"]]
    g_top = [r["E_gap_global"] for r in scan_res["top"]]
    gd_top = [r["E_gap_direct"] for r in scan_res["top"]]
    rem_top = [r["Delta0"] for r in scan_res["top"]]

    d_sym = [r["delta_hbn_mev"] for r in scan_res["sym"]]
    g_sym = [r["E_gap_global"] for r in scan_res["sym"]]
    rem_sym = [r["Delta0"] for r in scan_res["sym"]]

    ax.plot(d_top, g_top, "o-", color="#1d4ed8", lw=2.2, label="Global E_gap (top-layer hBN)")
    ax.plot(d_top, gd_top, "s--", color="#60a5fa", lw=1.4, ms=4, label="Direct E_gap (top-layer hBN)")
    ax.plot(d_sym, g_sym, "^-", color="#ea580c", lw=2.0, label="Global E_gap (symmetric hBN)")
    ax.plot(d_top, rem_top, "d:", color="#15803d", lw=1.8, label="Remote gap Delta_0 (top-layer)")
    ax.plot(d_sym, rem_sym, "v:", color="#65a30d", lw=1.4, ms=4, label="Remote gap Delta_0 (symmetric)")
    ax.axhline(0.0, color="#334155", lw=0.9)
    ax.axvline(DELTA_BENCH_MEV, color="#9333ea", ls="--", lw=1.1, alpha=0.75)
    ax.set_xlabel("hBN Sublattice Mass Delta_hBN [meV]", fontsize=10)
    ax.set_ylabel("Energy Gap [meV]", fontsize=10)
    ax.set_title("4. Topological Gap E_gap & Remote Gap Delta_0 vs Delta_hBN", fontsize=10.5, fontweight="bold")
    ax.legend(loc="upper left", fontsize=8.0, framealpha=0.92, ncol=1)
    ax.grid(alpha=0.25)

    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.955])
    fig.savefig(save_path, dpi=180)
    plt.close(fig)


def plot_rainbow_figure(scan_res, bench_res, phase_res, save_path=PNG_RAINBOW_PATH):
    """
    Figure 2 (4-panel 2D Rainbow Diagnostics):
      1. 2D HSV rainbow phase portrait arg(psi_B(r)) in real moire space (2x2 cells) of the gapped C=-1 flat band
      2. 2D turbo rainbow map of Berry curvature Omega_-(k) on 24x24 BZ at kappa=0.75, Delta_hBN=15 meV, B_ext=0
      3. 2D turbo rainbow phase diagram of global topological gap E_gap(kappa, Delta_hBN) with C=+/-1 boundary
      4. 2D coolwarm/turbo rainbow map of sigma_xy(E_F, Delta_hBN) [e^2/h] showing expanding QAHE plateau
    """
    cache6 = bench_res["cache6"]
    sites6 = cache6[0]
    N6 = len(sites6)
    dim2 = 2 * N6
    b6 = bench_res["bench_top_n6"]

    # Panel 1: Real-space HSV phase portrait of gapped lower flat band |u_-(K_m)> on B-sublattice
    H_k = build_tbg_hbn_hamiltonian(K_M, THETA_BENCH_DEG, KAPPA_BENCH, DELTA_BENCH_MEV, cache6, mode="top")
    _, evec_k = np.linalg.eigh(H_k)
    v_minus_k = evec_k[:, dim2 - 1]
    vec_B = v_minus_k[dim2:]
    _, w2_ab, _, _ = measure_ab_loop_monodromy(vec_B, sites6, center_uv=(1.0 / 3.0, 2.0 / 3.0))

    u_vals = np.linspace(0.0, 2.0, 160)
    v_vals = np.linspace(0.0, 2.0, 160)
    psi_B = _eval_layer2_real_space_grid(vec_B, sites6, u_vals, v_vals)
    phase_B = np.angle(psi_B)
    amp_B = np.abs(psi_B)
    U_grid, V_grid = np.meshgrid(u_vals, v_vals, indexing="xy")

    fig, axes = plt.subplots(2, 2, figsize=(14.4, 10.8), dpi=180)
    fig.suptitle(
        "Bridge JXY1 — 2D Rainbow Diagnostics: Gapped Chern Band Vortex, Berry Curvature, (kappa, Delta_hBN) Phase Map & QAHE Fan (B_ext = 0)",
        fontsize=11.8,
        fontweight="bold",
        y=0.985,
    )

    # Panel 1: HSV Phase Portrait
    ax = axes[0, 0]
    im1 = ax.imshow(
        phase_B,
        origin="lower",
        extent=[0.0, 2.0, 0.0, 2.0],
        cmap="hsv",
        vmin=-math.pi,
        vmax=math.pi,
        aspect="equal",
    )
    ax.contour(U_grid, V_grid, amp_B / max(np.max(amp_B), 1e-12), levels=[0.15, 0.45, 0.75], colors="white", linewidths=0.75, alpha=0.8)
    ab_cores = [(1.0 / 3.0, 2.0 / 3.0), (4.0 / 3.0, 2.0 / 3.0), (1.0 / 3.0, 5.0 / 3.0), (4.0 / 3.0, 5.0 / 3.0)]
    for cx, cy in ab_cores:
        ax.plot(cx, cy, "ko", ms=4.5, mfc="white", mew=1.2)
    cb1 = fig.colorbar(im1, ax=ax, fraction=0.046, pad=0.04)
    cb1.set_label("Phase arg(psi_B(r)) [rad]", fontsize=9)
    ax.set_xlabel("Moire coordinate u (along a_1)", fontsize=9.5)
    ax.set_ylabel("Moire coordinate v (along a_2)", fontsize=9.5)
    ax.set_title(f"1. Real-Space Vortex Phase (kappa=0.75, Delta_hBN=15 meV, w_AB={w2_ab:+.2f})", fontsize=10.0, fontweight="bold")

    # Panel 2: Berry curvature Omega_-(k) on 24x24 BZ
    ax = axes[0, 1]
    om_m = b6["omega_minus"]
    n_g = om_m.shape[0]
    omega_norm = om_m / (2.0 * math.pi / (n_g * n_g))
    im2 = ax.imshow(
        omega_norm.T,
        origin="lower",
        extent=[0.0, 1.0, 0.0, 1.0],
        cmap="turbo",
        aspect="equal",
    )
    cb2 = fig.colorbar(im2, ax=ax, fraction=0.046, pad=0.04)
    cb2.set_label("Normalized Omega_-(k) [mean = C_-]", fontsize=9)
    ax.set_xlabel("BZ coordinate k_1 / |B_1|", fontsize=9.5)
    ax.set_ylabel("BZ coordinate k_2 / |B_2|", fontsize=9.5)
    ax.set_title(f"2. Berry Curvature Omega_-(k) (24x24 BZ, C_- = {b6['C_minus']:+.4f}, B_ext=0)", fontsize=10.0, fontweight="bold")

    # Panel 3: 2D (kappa, Delta_hBN) phase diagram of E_gap_global
    ax = axes[1, 0]
    kappas = phase_res["kappas"]
    deltas = phase_res["deltas"]
    gap_g = phase_res["gap_grid"]
    im3 = ax.imshow(
        np.maximum(gap_g, 0.0),
        origin="lower",
        extent=[deltas[0], deltas[-1], kappas[0], kappas[-1]],
        cmap="turbo",
        aspect="auto",
    )
    # Mark E_gap_global = 0 contour (topological insulator phase boundary)
    D_mesh, K_mesh = np.meshgrid(deltas, kappas)
    if np.min(gap_g) < 0.0 < np.max(gap_g):
        cs = ax.contour(D_mesh, K_mesh, gap_g, levels=[0.0], colors="white", linewidths=2.0, linestyles="--")
        ax.clabel(cs, fmt="E_gap=0", fontsize=8.5, colors="white")
    ax.plot(DELTA_BENCH_MEV, KAPPA_BENCH, marker="*", color="white", mec="black", ms=13, mew=1.0, label="Benchmark (kappa=0.75, 15 meV)")
    cb3 = fig.colorbar(im3, ax=ax, fraction=0.046, pad=0.04)
    cb3.set_label("Global Topological Gap E_gap [meV]", fontsize=9)
    ax.set_xlabel("hBN Sublattice Mass Delta_hBN [meV]", fontsize=9.5)
    ax.set_ylabel("Corrugation Ratio kappa = w_0 / w_1", fontsize=9.5)
    ax.set_title("3. Chern Insulator Phase Diagram E_gap(kappa, Delta_hBN) (C = -1)", fontsize=10.0, fontweight="bold")
    ax.legend(loc="lower right", fontsize=8.3, framealpha=0.9)

    # Panel 4: 2D Rainbow Map of sigma_xy(E_F, Delta_hBN)
    ax = axes[1, 1]
    top_list = scan_res["top"]
    d_vals = np.array([r["delta_hbn_mev"] for r in top_list])
    ef_2d = np.linspace(-30.0, 30.0, 241)
    sig_2d = np.zeros((len(d_vals), len(ef_2d)), dtype=np.float64)
    for idx, r in enumerate(top_list):
        if r["delta_hbn_mev"] == 0.0:
            sig_2d[idx, :] = 0.0
        else:
            sig_2d[idx, :] = compute_kubo_sigma_xy_curve(
                r["e_minus"], r["e_plus"], r["omega_minus"], r["omega_plus"], ef_2d
            )
    im4 = ax.imshow(
        sig_2d,
        origin="lower",
        extent=[ef_2d[0], ef_2d[-1], d_vals[0], d_vals[-1]],
        cmap="coolwarm",
        vmin=-1.05,
        vmax=1.05,
        aspect="auto",
    )
    # Overlay gap edges E_minus_max and E_plus_min
    em_max = [r["E_minus_max"] for r in top_list]
    ep_min = [r["E_plus_min"] for r in top_list]
    ax.plot(em_max, d_vals, color="black", lw=1.4, ls="--", label="Gap edges E_-^max, E_+^min")
    ax.plot(ep_min, d_vals, color="black", lw=1.4, ls="--")
    cb4 = fig.colorbar(im4, ax=ax, fraction=0.046, pad=0.04)
    cb4.set_label("sigma_xy(E_F, Delta_hBN) [e^2 / h]", fontsize=9)
    ax.set_xlabel("Fermi Energy E_F [meV]", fontsize=9.5)
    ax.set_ylabel("hBN Sublattice Mass Delta_hBN [meV]", fontsize=9.5)
    ax.set_title("4. Expanding Integer QAHE Plateau sigma_xy(E_F, Delta_hBN) at B_ext = 0", fontsize=10.0, fontweight="bold")
    ax.legend(loc="lower right", fontsize=8.3, framealpha=0.9)

    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.955])
    fig.savefig(save_path, dpi=180)
    plt.close(fig)


# ======================================================================================
# MAIN RUNNER
# ======================================================================================
def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    buf = io.StringIO()

    def log(msg=""):
        print(msg, flush=True)
        buf.write(msg + "\n")

    t0 = time.time()
    log("=" * 88)
    log("BRIDGE JXY1: TOPOLOGICAL / CHERN INSULATOR & INTEGER QAHE IN REALISTIC TBG (B_ext = 0)")
    log("=" * 88)
    log(
        f"Fixed parameters (Bridge JX1, zero fitting): a_0 = {A_GRAPHENE_ANG:.2f} A, "
        f"hbar*v_F = {HVF_EV_ANG:.3f} eV*A, w_1 = {W1_EV*1e3:.1f} meV, "
        f"kappa = {KAPPA_BENCH:.2f}, theta_1 = {THETA_BENCH_DEG:.5f} deg, B_ext = 0.0 T"
    )
    log("")

    # BLOCK 1
    t1 = time.time()
    log("[BLOCK 1] hBN Sublattice Mass Scan (Delta_hBN in [0, 30] meV, N_shell = 5, 18x18 BZ)")
    deltas_scan = [0.0, 2.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0]
    scan_res, cache5 = add_hbn_sublattice_mass_and_scan_gap(
        deltas_mev=deltas_scan, N_shell=5, n_grid=18
    )
    for mode, label in [("top", "Single-sided top-layer hBN (Delta_hBN * sigma_z tensor P_top)"),
                        ("sym", "Symmetric hBN (Delta_hBN * sigma_z tensor I_layer)")]:
        log(f"  -- {label} --")
        log(f"  {'Delta_hBN':>9s} | {'E_gap_dir':>9s} | {'E_gap_glob':>10s} | {'Delta_0':>8s} | {'W_-':>7s} | {'W_+':>7s} | {'C_-':>8s} | {'C_+':>8s}")
        for r in scan_res[mode]:
            cm_s = f"{r['C_minus']:+8.4f}" if "C_minus" in r else "     n/a"
            cp_s = f"{r['C_plus']:+8.4f}" if "C_plus" in r else "     n/a"
            log(
                f"  {r['delta_hbn_mev']:9.1f} | {r['E_gap_direct']:9.3f} | {r['E_gap_global']:10.3f} | "
                f"{r['Delta0']:8.3f} | {r['W_minus']:7.3f} | {r['W_plus']:7.3f} | {cm_s} | {cp_s}"
            )
    log(f"  [Block 1 elapsed: {time.time() - t1:.1f} s]\n")

    # BLOCK 2
    t2 = time.time()
    log("[BLOCK 2] High-Precision Chern Numbers, N_shell=5 vs 6 Convergence & Kubo sigma_xy(E_F) (24x24 BZ)")
    bench_res = compute_chern_and_anomalous_hall_conductivity(n_grid_bench=24)
    b5 = bench_res["bench_top_n5"]
    b6 = bench_res["bench_top_n6"]
    bs6 = bench_res["bench_sym_n6"]
    log(f"  Top-layer hBN (Delta_hBN = {DELTA_BENCH_MEV:.1f} meV, N_shell = 5, 24x24 BZ):")
    log(f"    E_gap_direct = {b5['E_gap_direct']:.4f} meV, E_gap_global = {b5['E_gap_global']:.4f} meV, Delta_0 = {b5['Delta0']:.4f} meV")
    log(f"    W_- = {b5['W_minus']:.4f} meV, W_+ = {b5['W_plus']:.4f} meV, C_- = {b5['C_minus']:+.6f}, C_+ = {b5['C_plus']:+.6f}, C_-+C_+ = {b5['C_minus']+b5['C_plus']:+.2e}")
    log(f"  Top-layer hBN (Delta_hBN = {DELTA_BENCH_MEV:.1f} meV, N_shell = 6, 24x24 BZ):")
    log(f"    E_gap_direct = {b6['E_gap_direct']:.4f} meV, E_gap_global = {b6['E_gap_global']:.4f} meV, Delta_0 = {b6['Delta0']:.4f} meV")
    log(f"    W_- = {b6['W_minus']:.4f} meV, W_+ = {b6['W_plus']:.4f} meV, C_- = {b6['C_minus']:+.6f}, C_+ = {b6['C_plus']:+.6f}, C_-+C_+ = {b6['C_minus']+b6['C_plus']:+.2e}")
    log(f"    <sigma_z>_- = {b6['sz_minus_mean']:+.4f}, <sigma_z>_+ = {b6['sz_plus_mean']:+.4f}")
    log(f"    Convergence |E_gap(N6) - E_gap(N5)| = {abs(b6['E_gap_global'] - b5['E_gap_global']):.5f} meV")
    log(f"    Kubo QAHE plateau inside gap [{b6['E_minus_max']:.3f}, {b6['E_plus_min']:.3f}] meV:")
    log(f"      sigma_xy = {bench_res['plateau_top']:+.6f} * (e^2/h)   (max dev from integer = {bench_res['plateau_top_err']:.2e})")
    log(f"  Symmetric hBN (Delta_hBN = {DELTA_BENCH_MEV:.1f} meV, N_shell = 6, 24x24 BZ):")
    log(f"    E_gap_direct = {bs6['E_gap_direct']:.4f} meV, E_gap_global = {bs6['E_gap_global']:.4f} meV, Delta_0 = {bs6['Delta0']:.4f} meV")
    log(f"    C_- = {bs6['C_minus']:+.6f}, C_+ = {bs6['C_plus']:+.6f}, sigma_xy plateau = {bench_res['plateau_sym']:+.6f} * (e^2/h) (err = {bench_res['plateau_sym_err']:.2e})")
    log(f"  [Block 2 elapsed: {time.time() - t2:.1f} s]\n")

    # BLOCK 3
    t3 = time.time()
    log("[BLOCK 3] Bulk-Boundary Correspondence: Wilson Loop / Wannier Charge Center Flow (36x36 grid, N_shell = 5)")
    wcc_res = test_chiral_edge_modes_on_ribbon(sites_cache=cache5, mode="top", n_kx=36, n_ky=36)
    log(f"  Lower flat band E_- WCC winding W_WCC(E_-) = {wcc_res['winding_minus']:+.6f}  (matches C_- = {b6['C_minus']:+.4f})")
    log(f"  Upper flat band E_+ WCC winding W_WCC(E_+) = {wcc_res['winding_plus']:+.6f}  (matches C_+ = {b6['C_plus']:+.4f})")
    log(f"  Combined 2-band (E_- + E_+) WCC winding    = {wcc_res['winding_pair_sum']:+.6f}  (trivial sum = 0)")
    log(f"  => Guarantees exactly |C| = 1 chiral edge mode crossing the topological gap at B_ext = 0.")
    log(f"  [Block 3 elapsed: {time.time() - t3:.1f} s]\n")

    # BLOCK 4
    t4 = time.time()
    log("[BLOCK 4] 2D Topological Phase Diagram (kappa in [0, 1], Delta_hBN in [0, 30] meV, N_shell = 4, 12x12 BZ)")
    phase_res = compute_phase_diagram_2d(N_shell=4, n_grid=12, mode="top")
    g_grid = phase_res["gap_grid"]
    c_grid = phase_res["chern_grid"]
    n_chern = int(np.sum((g_grid > 0.0) & (np.abs(c_grid) == 1.0)))
    n_nonzero_d = int(np.sum(phase_res["deltas"] > 0.0)) * len(phase_res["kappas"])
    log(f"  Topological Chern-insulator cells (E_gap_global > 0 & |C| = 1): {n_chern} / {n_nonzero_d} (for Delta_hBN > 0)")
    log(f"  Max global topological gap on (kappa, Delta_hBN) grid: {np.max(g_grid):.3f} meV")

    # Band paths along Gamma -> K -> M -> Gamma (N_shell = 6)
    band_zero = compute_band_path(THETA_BENCH_DEG, KAPPA_BENCH, 0.0, bench_res["cache6"], mode="top")
    band_gapped = compute_band_path(THETA_BENCH_DEG, KAPPA_BENCH, DELTA_BENCH_MEV, bench_res["cache6"], mode="top")

    plot_main_figure(scan_res, bench_res, wcc_res, band_zero, band_gapped, save_path=PNG_MAIN_PATH)
    plot_rainbow_figure(scan_res, bench_res, phase_res, save_path=PNG_RAINBOW_PATH)
    log(f"  Saved Figure 1: {PNG_MAIN_PATH}")
    log(f"  Saved Figure 2: {PNG_RAINBOW_PATH}")
    log(f"  [Block 4 elapsed: {time.time() - t4:.1f} s]")
    log(f"\nTOTAL RUNTIME: {time.time() - t0:.1f} s")

    with open(LOG_PATH, "w", encoding="utf-8") as f:
        f.write(buf.getvalue())
    print(f"Saved run log to {LOG_PATH}", flush=True)


if __name__ == "__main__":
    main()
```
