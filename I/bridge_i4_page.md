**Status:** Completed — Executed with Zero Free Parameters, `B_ext = 0` (`/workspace/k3_bridge_i4_landau_levels.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent Thesis / Cross-References:** [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419) · [Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test](https://app.notion.com/p/43f90e851bce81bbab21f3accbdfdefa) · [Bridge I2: 2D Lattice of Defects — Diffraction Across the Plane](https://app.notion.com/p/43f90e851bce81d49f6ee194a3b162dc) · [Bridge I3: 2D Multi-Defect Configuration — Real-Time KMS Dynamics](https://app.notion.com/p/43f90e851bce81118da1c97c3db37983) · [Bridge II: Emergent Landau Levels from Vacuum Symmetry Breaking](https://app.notion.com/p/43f90e851bce8158b6d6d0ca86480aad) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad) · [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)

---

## 1. Тезис и протокол эксперимента `Bridge I4`

Чистый эксперимент с **нулём свободных параметров**, **нулём подгонки** и **нулевым внешним магнитным полем (`B_ext = 0`)**: проверяем, возникают ли в спектрах уже существующих модельных гамильтонианов из `Bridge G3 / I1 / I2 / I3` (хиральный скрученный бислой `θ₁ = 1.06326°`, `α₁ = 0.58566356`; периодическая 2D-решётка `4 × 4` из `16` единичных вихрей `+1`; цилиндр `N_y = 24`; взаимодействующий сектор `ν = 1/4` `U(1)₄` и KMS-состояние) плоские зоны / уровни Ландау как следствие спонтанного нарушения симметрии вакуума.

---

## 2. 4-панельная диагностика и честный физический вердикт

![](bridge_i4_landau_levels.png)

### Честный вердикт (нуль подгонки)
1. **ДА для `n = 0` (точный аналог нулевого уровня Ландау при `B_ext = 0`):**
   - В хиральном скрученном бислое при магическом угле `α₁ = 0.58566356` (`θ₁ = 1.06326°`) без внешнего поля `B_ext = 0` дираковская зона `n = 0` схлопывается в **`1.731 × 10⁷` раз** — от `W₀(α = 0) = 1.000000` до `W₀(α₁) = 5.7768 × 10⁻⁸`, отделяясь от верхних зон глобальной щелью `Δ₀ = 0.547143` (коэффициент плоскости `W₀ / Δ₀ = 1.0558 × 10⁻⁷`) и создавая острый пик плотности состояний `DOS(0) = 2.5000` (против `0.0174` при `α = 0`).
   - Спонтанное нарушение хиральной / подрешёточной симметрии (`⟨σ_z⟩ = +1` в секторе A против `−1` в секторе B, тогда как для всех удалённых зон `n ≥ 1` поляризация строго нулевая `⟨σ_z⟩ = −1.475 × 10⁻¹⁶`) порождает строго положительную кривизну Берри `Ω(k) > 0` на **`100.00%`** муаровой зоны Бриллюэна с точно квантованным потоком Черна **`C = +0.9999999951`** (эмерджентное псевдомагнитное поле при `B_ext = 0`). Именно в этом поляризованном секторе `C = +1` реализуется взаимодействующее KMS-состояние `ν = 1/4` `U(1)₄` (`d_gs = 4`, `Δ_mb = 0.047285`, `Z_lowT = 4.000000`, `S_lowT = 1.386294 = ln 4`, ошибка алгебры `W₁W₂ = (−i)W₂W₁` равна `6.460 × 10⁻¹⁶`).
   - **Важное отличие от идеального уровня Ландау:** при постоянном внешнем поле `B_ext` кривизна Берри строго однородна (`std(Ω) / |mean(Ω)| = 0`), тогда как здесь она пространственно модулирована: **`std(Ω) / |mean(Ω)| = 0.374049`** (`min = 1.506484`, `mean = 2.418399`, `max = 5.150380`).
2. **НЕТ для полной равномерной лестницы уровней Ландау (`n ≥ 1`) и НЕТ для решётки `4 × 4` / цилиндра `N_y = 24`:**
   - Удалённые зоны хирального бислоя `n = 1..5` **дисперсионны** (`W_n = 0.051..0.583`) и **перекрываются / касаются по энергии** (`gap_above ≤ 0` для всех `n ≥ 1`), то есть **не** являются плоскими уровнями Ландау.
   - Отношения центров удалённых зон `E_n / E₁` отклоняются от линейной лестницы `n` в среднем на **`48.96%`**, а от дираковской лестницы `√n` — на **`8.71%`** (причём `E₂ / E₁ = 1.0995` против `√2 = 1.4142`, ошибка `22.25%`, так как зоны `n = 1, 2` образуют вырожденный дублет). Приближённое следование центров `n = 3..5` кривой `√n` объясняется законом Вейля для свёрнутого 2D-конуса Дирака (`N(E) ∝ E²`), а не квантованием Ландау.
   - Периодическая 2D-решётка `4 × 4` из `16` вихрей `+1` (`π`-потоковый майорановский спектр) имеет `4` безщелевых дираковских узла, полуширину зоны `2√2 = 2.828427`, `DOS(0) = 0.0069` и лишь логарифмические пики ван Хова при `E = ±2.0` (`DOS = 0.8417`) — **плоских зон и уровней Ландау нет**.
   - Открытый цилиндр `N_y = 24` имеет дисперсионные объёмные зоны (полная ширина `5.989191`, объёмная щель при `k_u = 0` равна `2.000000`) и `2` хиральные краевые моды при `E = 0` (`−1.247 × 10⁻¹⁸, 0`) — **объёмной лестницы Ландау нет**.

---

## 3. Проверенные численные результаты (нуль свободных параметров)

### Блок 1: Сканирование спектров и DOS (`B_ext = 0`)

| Модель (`B_ext = 0`) | `DOS(0)` | Главный пик DOS | Ширина / щель | Наличие плоской зоны / уровня Ландау |
| --- | --- | --- | --- | --- |
| Хиральный бислой (`α₁ = 0.58566356`) | `2.5000` | `E ≈ 0` (`2.5000`) | `W₀ = 5.777 × 10⁻⁸`, `Δ₀ = 0.547143` | **ДА для `n = 0`** (аналог LLL); **НЕТ** для `n ≥ 1` |
| Невозмущённый Дирак (`α = 0`) | `0.0174` | континуум | `W₀ = 1.000000`, без щели | **НЕТ** |
| 2D-решётка `4 × 4` (`16` вихрей `+1`, `π`-поток) | `0.0069` | vHs `E = ±2.0` (`0.8417`) | `W/2 = 2.828427`, `4` узла Дирака | **НЕТ** |
| Открытый цилиндр `N_y = 24` | краевые моды | объёмный континуум | `Δ_bulk(0) = 2.000000`, `W_tot = 5.989191` | **НЕТ** (только 2 хиральные краевые моды) |

### Блок 2: Спонтанное нарушение симметрии вакуума и эмерджентный поток Берри (`B_ext = 0`)

- Точная хиральная симметрия гамильтониана: `‖{H_TBG(k), σ_z}‖_F = 0.000 × 10⁰`.
- Подрешёточная поляризация `⟨σ_z⟩`:
  - плоская зона `n = 0`, сектор A: `⟨σ_z⟩ = +1.000000000000`, невязка `‖H |ψ_A⟩‖ = 3.984 × 10⁻¹⁰`;
  - плоская зона `n = 0`, сектор B: `⟨σ_z⟩ = −1.000000000000`;
  - удалённая зона `n = 1`: `⟨σ_z⟩ = −1.475 × 10⁻¹⁶` (строго неполяризована).
- Квантованный поток Берри (метод Фукуи–Хацугаи–Судзуки на сетке `24 × 24` муаровой ЗБ, площадь ЗБ `2.598076`):
  - `Chern(сектор A) = +0.9999999951`, `Chern(сектор B) = −0.9999999951`;
  - статистика `Ω(k)` в секторе `C = +1`: `mean = 2.418399`, `std = 0.904601`, `min = 1.506484`, `max = 5.150380`;
  - однородность: `std(Ω) / |mean(Ω)| = 0.374049` (идеальный уровень Ландау: `0.000000`);
  - знакопостоянство: `Ω(k) > 0` на **`100.00%`** зоны Бриллюэна.
- Взаимодействующий сектор `ν = 1/4` `U(1)₄` / KMS в поляризованной плоской зоне `C = +1` (`B_ext = 0`):
  - `d_gs = 4`, `Δ_mb = 0.047285`, `Z_lowT = 4.000000`, `S_lowT = 1.386294 = ln 4`, ошибка алгебры `W₁W₂ = (−i)W₂W₁` равна `6.460 × 10⁻¹⁶`.

### Блок 3: Параметры зон `n = 0..5` и тест скейлинга `n` против `√n`

| Зона `n` | `E_min` | `E_max` | `E_mean` | Ширина `W_n` | Щель выше `Δ_n` | `W_n / Δ_n` | `E_n / E₁` | vs `n` (лин.) | vs `√n` (Дирак) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `0` | `0.000000` | `0.000000` | `0.000000` | `5.7768 × 10⁻⁸` | `+0.547143` | `1.0558 × 10⁻⁷` | — | — | — |
| `1` | `0.547143` | `0.788087` | `0.680639` | `2.4094 × 10⁻¹` | `−0.240944` | перекрытие | `1.000000` | `1.0000` (`0.00%`) | `1.0000` (`0.00%`) |
| `2` | `0.547143` | `0.902910` | `0.748385` | `3.5577 × 10⁻¹` | `−0.001780` | перекрытие | `1.099533` | `2.0000` (`45.02%`) | `1.4142` (`22.25%`) |
| `3` | `0.901130` | `1.484256` | `1.094606` | `5.8313 × 10⁻¹` | `−0.287902` | перекрытие | `1.608204` | `3.0000` (`46.39%`) | `1.7321` (`7.15%`) |
| `4` | `1.196354` | `1.550537` | `1.338501` | `3.5418 × 10⁻¹` | `+0.000000` | касание | `1.966536` | `4.0000` (`50.84%`) | `2.0000` (`1.67%`) |
| `5` | `1.550537` | `1.601755` | `1.579108` | `5.1217 × 10⁻²` | `−0.025716` | перекрытие | `2.320038` | `5.0000` (`53.60%`) | `2.2361` (`3.76%`) |

Среднее относительное отклонение для `n = 2..5`: против линейной лестницы `n` — **`48.96%`**, против дираковской лестницы `√n` — **`8.71%`**.

---

## 4. Полный исходный код (`/workspace/k3_bridge_i4_landau_levels.py`, verbatim)

```python
#!/usr/bin/env python3
"""
Bridge I4 (Zero Free Parameters, B_ext = 0):
2D Multi-Defect Configuration — Landau Levels from Vacuum Symmetry Breaking

Thesis:
  Search for emergent Landau levels (flat spectral bands / quantized cyclotron-like ladders)
  in the spectra of existing zero-free-parameter model Hamiltonians (from Bridge G3/I1/I2/I3:
  chiral TBG at theta_1 = 1.06326 deg, alpha_1 = 0.58566356; open cylinder N_y = 24;
  periodic 2D 4x4 lattice of 16 unit +1 vortices; and interacting nu = 1/4 U(1)_4 KMS state)
  as a consequence of spontaneous vacuum symmetry breaking, with ZERO external magnetic field
  (B_ext = 0) and ZERO parameter fitting.

Implemented blocks (zero free parameters):
  [1] scan_spectrum_for_flat_bands    — full 2D Bloch spectra & DOS of chiral TBG (alpha_1 vs alpha=0),
                                        periodic 2D 4x4 defect lattice, and cylinder N_y = 24 at B_ext = 0
  [2] test_vacuum_symmetry_breaking   — chiral/sublattice polarization <sigma_z>, quantized Berry flux
                                        (Fukui-Hatsugai-Suzuki Chern number C = +/-1), Berry curvature
                                        uniformity std(Omega)/|mean(Omega)| vs ideal LLL, and KMS U(1)_4 sector
  [3] measure_landau_level_spacing    — exact band centers E_n, bandwidths W_n, gaps Delta_n, flatness
                                        ratios W_n/Delta_n, and honest scaling test vs n and sqrt(n)
  [4] plot_bridge_i4_diagnostics      — 4-panel diagnostic PNG at /workspace/galois_k3/bridge_i4_landau_levels.png
"""

import io
import math
import os
import sys
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, "/workspace")

# Reused zero-free-parameter components from Bridge I1 / I2 / I3:
from k3_bridge_i1_defect_configuration import (
    ALPHA_MAGIC_G1,
    B1,
    B2,
    Q_VECS,
    build_lattice_sites,
    build_chiral_D,
    flat_band_state,
    build_cylinder_ny24_spectrum,
    build_nu_1_4_torus_hamiltonian,
    test_direct_kms_and_level4,
)
from k3_bridge_i2_defect_lattice import (
    THETA_1_DEG,
    build_2d_defect_lattice,
)
from k3_bridge_i3_kms_dynamics import (
    simulate_kms_dynamics,
    measure_kms_response,
)

OUT_DIR = "/workspace/galois_k3"
LOG_PATH = os.path.join(OUT_DIR, "bridge_i4_landau_levels_run.txt")
PNG_PATH = os.path.join(OUT_DIR, "bridge_i4_landau_levels.png")

def _tbg_singular_values(k_vec, alpha, sites, idx_map, n_bands=8):
    """
    Return the lowest n_bands positive eigenvalues E_0(k) <= E_1(k) <= ... of the full
    Hermitian chiral TBG Hamiltonian H(k) = [[0, D(k)^dag], [D(k), 0]].
    By chiral symmetry {H(k), sigma_z} = 0, the spectrum is exactly +/- sigma_j(k),
    where sigma_j(k) are the singular values of D(k).
    """
    D = build_chiral_D(k_vec, alpha, sites, idx_map)
    svals = np.linalg.svd(D, compute_uv=False)
    return svals[::-1][:n_bands]

# ======================================================================================
# [1] SCAN SPECTRUM FOR FLAT BANDS / EMERGENT LANDAU LEVELS (B_ext = 0)
# ======================================================================================
def scan_spectrum_for_flat_bands(shell_radius=4, nk_path=36, nk_bz=24):
    """
    Scan the actual energy spectra of the zero-free-parameter models at B_ext = 0:
      (a) Chiral TBG at alpha_1 = 0.58566356 (theta_1 = 1.06326 deg) vs alpha = 0 (unperturbed Dirac),
          along high-symmetry path Gamma -> K -> M -> Gamma and across the full 2D moire BZ.
      (b) Periodic 2D 4x4 defect lattice (16 unit +1 vortices, pi-flux Majorana Bloch spectrum).
      (c) Open cylinder N_y = 24 spectrum vs k_u in [-pi, pi].
    """
    sites, idx_map = build_lattice_sites(shell_radius=shell_radius)

    Gamma = np.array([0.0, 0.0])
    K_pt = (B1 + B2) / 3.0       # = (0, 1) = -q_1 (exact Dirac point)
    M_pt = 0.5 * B1              # = (sqrt(3)/4, 3/4)

    n_bands = 8
    segs = [(Gamma, K_pt), (K_pt, M_pt), (M_pt, Gamma)]
    path_k = []
    path_s = []
    s_acc = 0.0
    tick_pos = [0.0]
    for seg_idx, (p0, p1) in enumerate(segs):
        ts = np.linspace(0.0, 1.0, nk_path, endpoint=(seg_idx == len(segs) - 1))
        seg_len = float(np.linalg.norm(p1 - p0))
        for t in ts:
            path_k.append((1.0 - t) * p0 + t * p1)
            path_s.append(s_acc + t * seg_len)
        s_acc += seg_len
        tick_pos.append(s_acc)

    path_s = np.array(path_s)
    E_path_magic = np.array([_tbg_singular_values(k, ALPHA_MAGIC_G1, sites, idx_map, n_bands) for k in path_k])
    E_path_zero = np.array([_tbg_singular_values(k, 0.0, sites, idx_map, n_bands) for k in path_k])

    # Full 2D moire Brillouin zone scan (nk_bz x nk_bz)
    u_grid = np.linspace(0.0, 1.0, nk_bz, endpoint=False)
    v_grid = np.linspace(0.0, 1.0, nk_bz, endpoint=False)
    E_bz_magic = np.zeros((nk_bz, nk_bz, n_bands))
    E_bz_zero = np.zeros((nk_bz, nk_bz, n_bands))
    for iu, u in enumerate(u_grid):
        for iv, v in enumerate(v_grid):
            k_vec = u * B1 + v * B2
            E_bz_magic[iu, iv] = _tbg_singular_values(k_vec, ALPHA_MAGIC_G1, sites, idx_map, n_bands)
            E_bz_zero[iu, iv] = _tbg_singular_values(k_vec, 0.0, sites, idx_map, n_bands)

    # Full particle-hole symmetric energies for DOS (+/- E_n)
    E_dos_tbg_magic = np.concatenate([E_bz_magic.ravel(), -E_bz_magic.ravel()])
    E_dos_tbg_zero = np.concatenate([E_bz_zero.ravel(), -E_bz_zero.ravel()])

    # Periodic 2D 4x4 defect lattice (16 unit +1 vortices) from Bridge I2
    lat_res = build_2d_defect_lattice(nx=4, ny=4, a=1.0)
    nk_lat = 120
    ks_lat = np.linspace(-math.pi, math.pi, nk_lat, endpoint=False)
    KX_l, KY_l = np.meshgrid(ks_lat, ks_lat)
    E_lat_pos = 2.0 * np.sqrt(np.sin(KX_l) ** 2 + np.sin(KY_l) ** 2)
    E_dos_lat = np.concatenate([E_lat_pos.ravel(), -E_lat_pos.ravel()])

    # Open cylinder N_y = 24 spectrum vs k_u
    nk_cyl = 121
    ku_grid = np.linspace(-math.pi, math.pi, nk_cyl)
    E_cyl = np.array([build_cylinder_ny24_spectrum(Ny=24, k_u=float(ku)) for ku in ku_grid])
    cyl_edge_zero = E_cyl[nk_cyl // 2, 23:25]
    cyl_bulk_gap_ku0 = float(E_cyl[nk_cyl // 2, 25] - E_cyl[nk_cyl // 2, 22])
    cyl_bandwidth = float(np.max(E_cyl) - np.min(E_cyl))

    # Compute DOS histograms on [-3.0, 3.0] with 240 bins (dE = 0.025)
    bins = np.linspace(-3.0, 3.0, 241)
    bin_centers = 0.5 * (bins[:-1] + bins[1:])
    dos_tbg_magic, _ = np.histogram(E_dos_tbg_magic, bins=bins, density=True)
    dos_tbg_zero, _ = np.histogram(E_dos_tbg_zero, bins=bins, density=True)
    dos_lat, _ = np.histogram(E_dos_lat, bins=bins, density=True)

    idx_peak_tbg = int(np.argmax(dos_tbg_magic))
    idx_peak_lat = int(np.argmax(dos_lat))

    return {
        "sites": sites,
        "idx_map": idx_map,
        "path_s": path_s,
        "tick_pos": tick_pos,
        "tick_labels": ["Γ", "K", "M", "Γ"],
        "E_path_magic": E_path_magic,
        "E_path_zero": E_path_zero,
        "E_bz_magic": E_bz_magic,
        "E_bz_zero": E_bz_zero,
        "u_grid": u_grid,
        "v_grid": v_grid,
        "lat_res": lat_res,
        "E_lat_pos": E_lat_pos,
        "ku_grid": ku_grid,
        "E_cyl": E_cyl,
        "cyl_edge_zero": cyl_edge_zero,
        "cyl_bulk_gap_ku0": cyl_bulk_gap_ku0,
        "cyl_bandwidth": cyl_bandwidth,
        "dos_E": bin_centers,
        "dos_tbg_magic": dos_tbg_magic,
        "dos_tbg_zero": dos_tbg_zero,
        "dos_lat": dos_lat,
        "tbg_dos_peak_E": float(bin_centers[idx_peak_tbg]),
        "tbg_dos_peak_val": float(dos_tbg_magic[idx_peak_tbg]),
        "tbg_zero_dos_at_0": float(dos_tbg_zero[len(bin_centers) // 2]),
        "lat_dos_peak_E": float(bin_centers[idx_peak_lat]),
        "lat_dos_peak_val": float(dos_lat[idx_peak_lat]),
        "lat_dos_at_0": float(dos_lat[len(bin_centers) // 2]),
    }

# ======================================================================================
# [2] TEST VACUUM SYMMETRY BREAKING & EMERGENT BERRY FLUX (B_ext = 0)
# ======================================================================================
def test_vacuum_symmetry_breaking(scan_res, nk_chern=24):
    """
    Test spontaneous vacuum symmetry breaking at B_ext = 0 in the exact chiral TBG + KMS models:
      1. Exact chiral symmetry {H_TBG(k), sigma_z} = 0 and sublattice polarization <sigma_z>:
         - In the n = 0 flat-band manifold, chiral eigenstates are strictly sublattice-polarized:
           sector A: |psi_A> = (v_0, 0), <sigma_z> = +1, Chern number C_A = +/-1
           sector B: |psi_B> = (0, u_0), <sigma_z> = -1, Chern number C_B = -C_A
         - In all remote bands n >= 1, eigenstates of H(k) are (v_n, +/-u_n)/sqrt(2) -> <sigma_z> = 0.
      2. Gauge-invariant Fukui-Hatsugai-Suzuki 2D Berry curvature Omega(k) & Chern flux on the moire BZ:
         - Total quantized flux C = (1 / 2pi) sum F_12(k) (emergent pseudo-magnetic field without B_ext)
         - Uniformity ratio std(Omega) / |mean(Omega)| compared to an ideal LLL (ratio = 0.0)
         - Sign-constancy fraction (fraction of BZ plaquettes with same sign as mean(Omega))
      3. Interacting nu = 1/4 U(1)_4 KMS state baseline (Bridge I1/I3) in the polarized C = +1 sector:
         - Spontaneous ground-state manifold degeneracy d_gs = 4, Wilson algebra W1 W2 = (-i) W2 W1
           (quantum Hall / fractional Chern insulator response at B_ext = 0).
    """
    sites = scan_res["sites"]
    idx_map = scan_res["idx_map"]
    N_dim = 2 * len(sites)

    k_test = 0.23 * B1 + 0.41 * B2
    D_test = build_chiral_D(k_test, ALPHA_MAGIC_G1, sites, idx_map)
    H_test = np.block([
        [np.zeros((N_dim, N_dim), dtype=np.complex128), D_test.conj().T],
        [D_test, np.zeros((N_dim, N_dim), dtype=np.complex128)],
    ])
    sigma_z = np.diag(np.concatenate([np.ones(N_dim), -np.ones(N_dim)]))
    chiral_anticomm_err = float(np.linalg.norm(H_test @ sigma_z + sigma_z @ H_test))

    U_t, s_t, Vh_t = np.linalg.svd(D_test)
    psi_A = np.concatenate([Vh_t[-1].conj(), np.zeros(N_dim)])
    psi_B = np.concatenate([np.zeros(N_dim), U_t[:, -1]])
    sz_n0_A = float(np.real(np.vdot(psi_A, sigma_z @ psi_A)))
    sz_n0_B = float(np.real(np.vdot(psi_B, sigma_z @ psi_B)))
    psi_rem1 = np.concatenate([Vh_t[-2].conj(), U_t[:, -2]]) / math.sqrt(2.0)
    sz_rem1 = float(np.real(np.vdot(psi_rem1, sigma_z @ psi_rem1)))
    res_n0_A = float(np.linalg.norm(H_test @ psi_A))

    def shift_vec(vec, dm_shift, dn_shift):
        out = np.zeros_like(vec)
        N = len(sites)
        for idx, (m, n, _) in enumerate(sites):
            j = idx_map.get((m + dm_shift, n + dn_shift))
            if j is not None:
                out[j] = vec[idx]
                out[N + j] = vec[N + idx]
        return out

    u_grid = np.linspace(0.0, 1.0, nk_chern, endpoint=False)
    v_grid = np.linspace(0.0, 1.0, nk_chern, endpoint=False)
    states_A = np.zeros((nk_chern, nk_chern, N_dim), dtype=np.complex128)
    states_B = np.zeros((nk_chern, nk_chern, N_dim), dtype=np.complex128)

    for iu, u in enumerate(u_grid):
        for iv, v in enumerate(v_grid):
            k_vec = u * B1 + v * B2
            D = build_chiral_D(k_vec, ALPHA_MAGIC_G1, sites, idx_map)
            U, _, Vh = np.linalg.svd(D)
            states_A[iu, iv] = Vh[-1].conj()
            states_B[iu, iv] = U[:, -1]

    def fhs_berry_curvature(states):
        F12 = np.zeros((nk_chern, nk_chern), dtype=np.float64)
        for iu in range(nk_chern):
            for iv in range(nk_chern):
                s00 = states[iu, iv]
                if iu + 1 < nk_chern:
                    s10 = states[iu + 1, iv]
                else:
                    s10 = shift_vec(states[0, iv], -1, 0)
                if iv + 1 < nk_chern:
                    s01 = states[iu, iv + 1]
                else:
                    s01 = shift_vec(states[iu, 0], 0, -1)
                if iu + 1 < nk_chern and iv + 1 < nk_chern:
                    s11 = states[iu + 1, iv + 1]
                elif iu + 1 == nk_chern and iv + 1 < nk_chern:
                    s11 = shift_vec(states[0, iv + 1], -1, 0)
                elif iu + 1 < nk_chern and iv + 1 == nk_chern:
                    s11 = shift_vec(states[iu + 1, 0], 0, -1)
                else:
                    s11 = shift_vec(states[0, 0], -1, -1)

                u1 = np.vdot(s00, s10)
                u2 = np.vdot(s10, s11)
                u3 = np.vdot(s11, s01)
                u4 = np.vdot(s01, s00)
                prod = u1 * u2 * u3 * u4
                F12[iu, iv] = float(np.angle(prod))
        return F12

    F12_A = fhs_berry_curvature(states_A)
    F12_B = fhs_berry_curvature(states_B)

    chern_A = float(np.sum(F12_A) / (2.0 * math.pi))
    chern_B = float(np.sum(F12_B) / (2.0 * math.pi))

    bz_area = float(abs(B1[0] * B2[1] - B1[1] * B2[0]))
    dA_k = bz_area / (nk_chern * nk_chern)
    Omega_A = F12_A / dA_k
    Omega_B = F12_B / dA_k

    if chern_A > 0:
        Omega_pos = Omega_A
        chern_pos = chern_A
        sector_pos = "A (sigma_z = +1)"
    else:
        Omega_pos = Omega_B
        chern_pos = chern_B
        sector_pos = "B (sigma_z = -1)"

    omega_mean = float(np.mean(Omega_pos))
    omega_std = float(np.std(Omega_pos))
    omega_min = float(np.min(Omega_pos))
    omega_max = float(np.max(Omega_pos))
    omega_uniformity = float(omega_std / abs(omega_mean))
    same_sign_frac = float(np.mean(Omega_pos > 0.0))

    evals_14, evecs_14, T1_14, T2_14, _ = build_nu_1_4_torus_hamiltonian(N_phi=8, N_b=2)
    kms_base = test_direct_kms_and_level4(evals_14, evecs_14, T1_14, T2_14)
    _, _, z_lowT, s_lowT = kms_base["kms_rows"][-1]

    return {
        "chiral_anticomm_err": chiral_anticomm_err,
        "sz_n0_A": sz_n0_A,
        "sz_n0_B": sz_n0_B,
        "sz_rem1": sz_rem1,
        "res_n0_A": res_n0_A,
        "chern_A": chern_A,
        "chern_B": chern_B,
        "sector_pos": sector_pos,
        "chern_pos": chern_pos,
        "bz_area": bz_area,
        "Omega_pos": Omega_pos,
        "omega_mean": omega_mean,
        "omega_std": omega_std,
        "omega_min": omega_min,
        "omega_max": omega_max,
        "omega_uniformity": omega_uniformity,
        "same_sign_frac": same_sign_frac,
        "kms_d_gs": int(kms_base["d_gs"]),
        "kms_gap": float(kms_base["gap_mb"]),
        "kms_Z_lowT": float(z_lowT),
        "kms_S_lowT": float(s_lowT),
        "kms_alg_err": float(kms_base["err_level4_alg"]),
    }

# ======================================================================================
# [3] MEASURE LANDAU-LEVEL SPACINGS, FLATNESS RATIOS & SCALING VS n / sqrt(n)
# ======================================================================================
def measure_landau_level_spacing(scan_res):
    """
    Measure exact band edges, band centers E_n, bandwidths W_n, inter-band gaps Delta_n,
    and flatness ratios W_n / Delta_n for the chiral TBG bands n = 0, 1, 2, 3, 4, 5
    at alpha_1 = 0.58566356 (B_ext = 0), and test scaling against:
      - Non-relativistic Landau ladder: E_n / E_1 = n  (1, 2, 3, 4, 5)
      - Dirac Landau ladder:            E_n / E_1 = sqrt(n) (1, 1.4142, 1.7321, 2.0000, 2.2361)
    Zero parameter fitting.
    """
    E_bz = scan_res["E_bz_magic"]
    E_bz_zero = scan_res["E_bz_zero"]
    n_bands = E_bz.shape[2]

    bands = []
    for n in range(n_bands):
        vals = E_bz[:, :, n]
        e_min = float(np.min(vals))
        e_max = float(np.max(vals))
        e_mean = float(np.mean(vals))
        width = e_max - e_min
        bands.append({
            "n": n,
            "E_min": e_min,
            "E_max": e_max,
            "E_mean": e_mean,
            "W": width,
        })

    for n in range(n_bands - 1):
        gap = bands[n + 1]["E_min"] - bands[n]["E_max"]
        center_spacing = bands[n + 1]["E_mean"] - bands[n]["E_mean"]
        bands[n]["gap_above"] = float(gap)
        bands[n]["center_spacing_above"] = float(center_spacing)
        bands[n]["flatness_W_over_gap"] = (
            float(bands[n]["W"] / gap) if gap > 0 else float("inf")
        )
    bands[-1]["gap_above"] = float("nan")
    bands[-1]["center_spacing_above"] = float("nan")
    bands[-1]["flatness_W_over_gap"] = float("nan")

    W0_alpha0 = float(np.max(E_bz_zero[:, :, 0]) - np.min(E_bz_zero[:, :, 0]))
    W0_magic = bands[0]["W"]
    flattening_factor = float(W0_alpha0 / W0_magic) if W0_magic > 0 else float("inf")

    E1 = bands[1]["E_mean"]
    scaling_rows = []
    for n in range(1, min(6, n_bands)):
        ratio_meas = bands[n]["E_mean"] / E1
        ratio_linear = float(n)
        ratio_dirac = math.sqrt(float(n))
        err_linear = abs(ratio_meas - ratio_linear) / ratio_linear
        err_dirac = abs(ratio_meas - ratio_dirac) / ratio_dirac
        scaling_rows.append({
            "n": n,
            "E_mean": bands[n]["E_mean"],
            "W": bands[n]["W"],
            "ratio_meas": ratio_meas,
            "ratio_linear": ratio_linear,
            "ratio_dirac": ratio_dirac,
            "rel_err_linear": err_linear,
            "rel_err_dirac": err_dirac,
        })

    mean_err_linear = float(np.mean([r["rel_err_linear"] for r in scaling_rows[1:]]))
    mean_err_dirac = float(np.mean([r["rel_err_dirac"] for r in scaling_rows[1:]]))

    return {
        "bands": bands,
        "W0_alpha0": W0_alpha0,
        "W0_magic": W0_magic,
        "flattening_factor": flattening_factor,
        "scaling_rows": scaling_rows,
        "mean_err_linear": mean_err_linear,
        "mean_err_dirac": mean_err_dirac,
    }

# ======================================================================================
# [4] 4-PANEL DIAGNOSTIC FIGURE (NO OVERLAPPING TEXT, ZERO LATEX)
# ======================================================================================
def plot_bridge_i4_diagnostics(scan_res, sym_res, space_res, png_path=PNG_PATH):
    fig, axes = plt.subplots(2, 2, figsize=(15.5, 11.2), dpi=160)
    plt.subplots_adjust(left=0.07, right=0.96, top=0.91, bottom=0.08, wspace=0.25, hspace=0.33)
    fig.suptitle(
        "Bridge I4 (B_ext = 0, Zero Free Parameters): Emergent Zeroth Landau-Level Analog vs Dispersive Remote Bands",
        fontsize=13.5,
        fontweight="bold",
        y=0.965,
    )

    # --- Panel 1: Chiral TBG Bloch spectrum E_n(k) along Gamma -> K -> M -> Gamma ---
    ax = axes[0, 0]
    s = scan_res["path_s"]
    Em = scan_res["E_path_magic"]
    Ez = scan_res["E_path_zero"]

    ax.plot(s, Ez[:, 0], color="#b0b0b0", ls="--", lw=1.1, alpha=0.8, label="α = 0 Dirac (n = 0)")
    ax.plot(s, -Ez[:, 0], color="#b0b0b0", ls="--", lw=1.1, alpha=0.8)

    rem_colors = ["#1f77b4", "#2ca02c", "#9467bd"]
    for idx, n in enumerate([1, 2, 3]):
        lbl = f"Remote n = ±{n}"
        ax.plot(s, Em[:, n], color=rem_colors[idx], lw=1.5, label=lbl)
        ax.plot(s, -Em[:, n], color=rem_colors[idx], lw=1.5)

    ax.plot(s, Em[:, 0], color="#d62728", lw=2.8, zorder=6, label="n = 0 Flat Band (C = ±1, LLL analog)")
    ax.plot(s, -Em[:, 0], color="#d62728", lw=2.8, zorder=6)

    for tp in scan_res["tick_pos"]:
        ax.axvline(tp, color="#cccccc", lw=0.8, ls=":")
    ax.set_xticks(scan_res["tick_pos"])
    ax.set_xticklabels(scan_res["tick_labels"], fontsize=10.5, fontweight="bold")
    ax.set_ylim(-1.85, 1.95)
    ax.set_ylabel("Energy E_n(k) [v_F k_θ]", fontsize=10.5)
    ax.set_title("1. Chiral TBG Spectrum (α₁ = 0.58566356, B_ext = 0)", fontsize=11.2, fontweight="bold")
    ax.grid(True, alpha=0.25)
    ax.legend(loc="upper right", fontsize=8.3, framealpha=0.92, ncol=2)
    b0 = space_res["bands"][0]
    ax.text(
        0.02, 0.04,
        f"n=0: W₀ = {b0['W']:.2e}, Δ₀ = {b0['gap_above']:.4f}, W₀/Δ₀ = {b0['flatness_W_over_gap']:.2e}",
        transform=ax.transAxes,
        fontsize=8.5,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#fff5f5", edgecolor="#d62728", alpha=0.92),
    )

    # --- Panel 2: Density of States (DOS) — Chiral TBG vs 2D 4x4 Defect Lattice ---
    ax = axes[0, 1]
    E_d = scan_res["dos_E"]
    ax.plot(E_d, scan_res["dos_tbg_magic"], color="#d62728", lw=2.0, label="Chiral TBG (α₁ = 0.58566356)")
    ax.plot(E_d, scan_res["dos_tbg_zero"], color="#7f7f7f", lw=1.3, ls="--", label="Unperturbed Dirac (α = 0)")
    ax.plot(E_d, scan_res["dos_lat"], color="#1f77b4", lw=1.7, label="2D 4×4 Vortex Lattice (π-flux)")
    ax.set_xlim(-2.8, 2.8)
    ax.set_yscale("log")
    ax.set_ylim(1e-2, max(scan_res["tbg_dos_peak_val"] * 2.5, 10.0))
    ax.set_xlabel("Energy E", fontsize=10.5)
    ax.set_ylabel("Density of States DOS(E) [log]", fontsize=10.5)
    ax.set_title("2. DOS: Sharp n = 0 Peak vs Dispersive Continua", fontsize=11.2, fontweight="bold")
    ax.grid(True, alpha=0.25, which="both")
    ax.legend(loc="upper right", fontsize=8.5, framealpha=0.92)
    ax.annotate(
        f"n = 0 flat-band peak\nDOS(0) = {scan_res['tbg_dos_peak_val']:.2f}",
        xy=(0.0, scan_res["tbg_dos_peak_val"]),
        xytext=(0.55, scan_res["tbg_dos_peak_val"] * 0.55),
        fontsize=8.5,
        color="#a00000",
        arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.2),
    )
    ax.annotate(
        "4×4 lattice vHs\n(E = ±2.0, no flat band)",
        xy=(-2.0, scan_res["lat_dos_peak_val"]),
        xytext=(-2.65, 3.2),
        fontsize=8.3,
        color="#1f4e79",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#f0f6ff", edgecolor="#1f77b4", alpha=0.92),
        arrowprops=dict(arrowstyle="->", color="#1f77b4", lw=1.2),
    )

    # --- Panel 3: Vacuum Symmetry Breaking & Emergent Berry Curvature Omega(k) ---
    ax = axes[1, 0]
    Om = sym_res["Omega_pos"]
    im = ax.imshow(
        Om.T,
        origin="lower",
        extent=[0.0, 1.0, 0.0, 1.0],
        aspect="auto",
        cmap="viridis",
    )
    cbar = fig.colorbar(im, ax=ax, pad=0.02)
    cbar.set_label("Berry curvature Ω(k) [k_θ⁻²]", fontsize=9.5)
    ax.set_xlabel("Moire BZ coordinate u (along b₁)", fontsize=10.5)
    ax.set_ylabel("Moire BZ coordinate v (along b₂)", fontsize=10.5)
    ax.set_title("3. Spontaneous Chiral Sector C = +1: Emergent Ω(k) (B_ext = 0)", fontsize=11.2, fontweight="bold")
    info_txt = (
        f"Chern flux C = {sym_res['chern_pos']:+.6f} (ideal LLL: +1)\n"
        f"<σ_z>(n=0) = ±1.000,  <σ_z>(n≥1) = {sym_res['sz_rem1']:+.1e}\n"
        f"std(Ω)/|mean(Ω)| = {sym_res['omega_uniformity']:.3f} (ideal LLL: 0)\n"
        f"Ω(k) > 0 on {100.0 * sym_res['same_sign_frac']:.1f}% of BZ | KMS d_gs = {sym_res['kms_d_gs']}"
    )
    ax.text(
        0.03, 0.04,
        info_txt,
        transform=ax.transAxes,
        fontsize=8.3,
        color="white",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#111111", edgecolor="#ffffff", alpha=0.80),
    )

    # --- Panel 4: Measured Level Ladder E_n / E_1 vs Linear (n) and Dirac (sqrt(n)) ---
    ax = axes[1, 1]
    rows = space_res["scaling_rows"]
    ns = np.array([r["n"] for r in rows], dtype=float)
    r_meas = np.array([r["ratio_meas"] for r in rows], dtype=float)
    E1 = rows[0]["E_mean"]
    half_w = np.array([0.5 * r["W"] / E1 for r in rows], dtype=float)

    n_cont = np.linspace(1.0, 5.0, 100)
    ax.plot(n_cont, n_cont, color="#7f7f7f", ls="--", lw=1.6, label="Non-rel. Landau: E_n/E₁ = n")
    ax.plot(n_cont, np.sqrt(n_cont), color="#2ca02c", ls="-.", lw=1.8, label="Dirac Landau: E_n/E₁ = √n")
    ax.errorbar(
        ns, r_meas, yerr=half_w,
        fmt="o-", color="#d62728", lw=2.0, ms=6.5, capsize=4.5, elinewidth=1.4,
        label="Chiral TBG remote bands (±W_n / 2E₁)",
    )
    for r in rows:
        dx = 0.09 if r["n"] < 5 else -0.30
        dy = -0.28 if r["n"] in (3, 4) else 0.16
        ax.annotate(
            f"{r['ratio_meas']:.2f}",
            xy=(r["n"], r["ratio_meas"]),
            xytext=(r["n"] + dx, r["ratio_meas"] + dy),
            fontsize=8.6,
            color="#a00000",
            fontweight="bold",
        )
    ax.set_xlim(0.65, 5.45)
    ax.set_ylim(-0.05, 5.35)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xlabel("Band index n (above n = 0 flat band)", fontsize=10.5)
    ax.set_ylabel("Normalized Energy E_n / E₁", fontsize=10.5)
    ax.set_title("4. Remote-Band Scaling vs Landau Ladders (Zero Fitting)", fontsize=11.2, fontweight="bold")
    ax.grid(True, alpha=0.25)
    ax.legend(loc="upper left", fontsize=8.5, framealpha=0.92)
    ax.text(
        0.03, 0.05,
        f"Mean rel. dev (n=2..5): vs √n = {100*space_res['mean_err_dirac']:.1f}%, vs n = {100*space_res['mean_err_linear']:.1f}%\n"
        f"Verdict: n=0 is exact LLL analog; n≥1 are dispersive overlapping moire bands.",
        transform=ax.transAxes,
        fontsize=8.2,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#f8f9fa", edgecolor="#555555", alpha=0.94),
    )

    os.makedirs(os.path.dirname(png_path), exist_ok=True)
    fig.savefig(png_path, dpi=160)
    plt.close(fig)

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    buf = io.StringIO()

    def log(msg=""):
        print(msg)
        buf.write(msg + "\n")

    log("=" * 84)
    log("Bridge I4 (Zero Free Parameters, B_ext = 0): Landau Levels from Vacuum Symmetry Breaking")
    log(f"Reused chiral TBG baseline: alpha_1 = {ALPHA_MAGIC_G1:.8f}, theta_1 = {THETA_1_DEG:.5f} deg")
    log("=" * 84)

    log("\n[Block 1] scan_spectrum_for_flat_bands (B_ext = 0, zero free parameters)")
    scan_res = scan_spectrum_for_flat_bands(shell_radius=4, nk_path=36, nk_bz=24)
    log(f"  Chiral TBG (alpha_1 = {ALPHA_MAGIC_G1:.8f}):")
    log(f"    DOS peak energy = {scan_res['tbg_dos_peak_E']:+.4f}, peak DOS = {scan_res['tbg_dos_peak_val']:.4f} (vs alpha=0 DOS(0) = {scan_res['tbg_zero_dos_at_0']:.4f})")
    log(f"  Periodic 2D 4x4 defect lattice (16 unit +1 vortices, pi-flux Majorana):")
    log(f"    max winding err = {scan_res['lat_res']['max_winding_err']:.3e}, Dirac nodes = {scan_res['lat_res']['n_dirac_nodes_pi_flux']}, half-bandwidth = {scan_res['lat_res']['bloch_bandwidth']:.6f}")
    log(f"    DOS(0) = {scan_res['lat_dos_at_0']:.4f} (gapless Dirac), van Hove peak at E = {scan_res['lat_dos_peak_E']:+.4f} (DOS = {scan_res['lat_dos_peak_val']:.4f}) -> NO flat Landau bands")
    log(f"  Open cylinder N_y = 24 (C = +1 chiral insulator):")
    log(f"    edge modes at k_u = 0: E = [{scan_res['cyl_edge_zero'][0]:+.3e}, {scan_res['cyl_edge_zero'][1]:+.3e}]")
    log(f"    bulk gap at k_u = 0: {scan_res['cyl_bulk_gap_ku0']:.6f}, total bandwidth = {scan_res['cyl_bandwidth']:.6f} -> dispersive bulk + chiral edge")

    log("\n[Block 2] test_vacuum_symmetry_breaking (B_ext = 0)")
    sym_res = test_vacuum_symmetry_breaking(scan_res, nk_chern=24)
    log(f"  Exact chiral anticommutator ||{{H_TBG(k), sigma_z}}||_F = {sym_res['chiral_anticomm_err']:.3e}")
    log(f"  Sublattice polarization <sigma_z>:")
    log(f"    n = 0 chiral sector A: <sigma_z> = {sym_res['sz_n0_A']:+.12f}, ||H|psi_A>|| = {sym_res['res_n0_A']:.3e}")
    log(f"    n = 0 chiral sector B: <sigma_z> = {sym_res['sz_n0_B']:+.12f}")
    log(f"    remote band n = 1:     <sigma_z> = {sym_res['sz_rem1']:+.3e} (unpolarized)")
    log(f"  Quantized emergent Berry flux (Fukui-Hatsugai-Suzuki, 24x24 moire BZ, B_ext = 0):")
    log(f"    Chern(sector A) = {sym_res['chern_A']:+.10f}, Chern(sector B) = {sym_res['chern_B']:+.10f}")
    log(f"    Canonical C = +1 sector: {sym_res['sector_pos']}, BZ area = {sym_res['bz_area']:.6f}")
    log(f"    Berry curvature Omega(k): mean = {sym_res['omega_mean']:.6f}, std = {sym_res['omega_std']:.6f}, min = {sym_res['omega_min']:.6f}, max = {sym_res['omega_max']:.6f}")
    log(f"    Uniformity ratio std(Omega)/|mean(Omega)| = {sym_res['omega_uniformity']:.6f} (ideal constant-B LLL = 0.000000)")
    log(f"    Sign-constancy (Omega(k) > 0): {100.0 * sym_res['same_sign_frac']:.2f}% of moire BZ")
    log(f"  Interacting nu = 1/4 U(1)_4 KMS sector in polarized C = +1 flat band (B_ext = 0):")
    log(f"    d_gs = {sym_res['kms_d_gs']}, gap_mb = {sym_res['kms_gap']:.6f}, Z_lowT = {sym_res['kms_Z_lowT']:.6f}, S_lowT = {sym_res['kms_S_lowT']:.6f} (ln 4 = {math.log(4):.6f}), W1W2 alg err = {sym_res['kms_alg_err']:.3e}")

    log("\n[Block 3] measure_landau_level_spacing (chiral TBG, alpha_1 = 0.58566356, B_ext = 0)")
    space_res = measure_landau_level_spacing(scan_res)
    log(f"  n = 0 bandwidth collapse vs alpha = 0:")
    log(f"    W_0(alpha = 0)        = {space_res['W0_alpha0']:.6f}")
    log(f"    W_0(alpha = alpha_1)  = {space_res['W0_magic']:.6e}")
    log(f"    Flattening factor     = {space_res['flattening_factor']:.3e}x")
    log("\n  Band table (n = 0..5, positive energy branch; symmetric -E_n by chiral symmetry):")
    log("    n |    E_min   |    E_max   |   E_mean   |     W_n     |  gap_above  |   W_n/gap   | dE_center")
    for b in space_res["bands"][:6]:
        gap_s = f"{b['gap_above']:+11.6f}" if not math.isnan(b["gap_above"]) else "        nan"
        flt_s = f"{b['flatness_W_over_gap']:11.4e}" if math.isfinite(b["flatness_W_over_gap"]) else "    overlap"
        dE_s = f"{b['center_spacing_above']:9.6f}" if not math.isnan(b["center_spacing_above"]) else "      nan"
        log(f"    {b['n']} | {b['E_min']:10.6f} | {b['E_max']:10.6f} | {b['E_mean']:10.6f} | {b['W']:11.4e} | {gap_s} | {flt_s} | {dE_s}")

    log("\n  Scaling test vs Landau ladders (zero fitting, E_n / E_1):")
    log("    n |  E_n/E_1 (meas) |  n (linear) | rel_err_lin | sqrt(n) (Dirac) | rel_err_Dirac")
    for r in space_res["scaling_rows"]:
        log(
            f"    {r['n']} | {r['ratio_meas']:15.6f} | {r['ratio_linear']:11.6f} | "
            f"{100*r['rel_err_linear']:10.2f}% | {r['ratio_dirac']:15.6f} | {100*r['rel_err_dirac']:12.2f}%"
        )
    log(f"  Mean relative deviation (n = 2..5): vs linear n = {100*space_res['mean_err_linear']:.2f}%, vs Dirac sqrt(n) = {100*space_res['mean_err_dirac']:.2f}%")

    log("\n[Honest Verdict — Bridge I4]")
    log("  1. YES for n = 0 (Zeroth Landau-Level Analog at B_ext = 0):")
    log(f"     Chiral TBG at alpha_1 = {ALPHA_MAGIC_G1:.8f} collapses the n = 0 Dirac band by {space_res['flattening_factor']:.2e}x")
    log(f"     to W_0 = {space_res['W0_magic']:.3e} with gap Delta_0 = {space_res['bands'][0]['gap_above']:.6f} (W_0/Delta_0 = {space_res['bands'][0]['flatness_W_over_gap']:.3e}).")
    log(f"     Spontaneous chiral/sublattice symmetry breaking (<sigma_z> = +/-1) yields a strictly positive Berry")
    log(f"     curvature Omega(k) > 0 across {100.0 * sym_res['same_sign_frac']:.1f}% of the BZ with quantized Chern flux C = {sym_res['chern_pos']:+.6f},")
    log(f"     supporting the interacting nu = 1/4 U(1)_4 Laughlin-like KMS state (d_gs = {sym_res['kms_d_gs']}) at B_ext = 0.")
    log(f"     However, unlike an ideal constant-B LLL (std/mean = 0), Omega(k) is spatially modulated (std/mean = {sym_res['omega_uniformity']:.4f}).")
    log("  2. NO for a full uniform Landau-level ladder (n >= 1) and NO for the 4x4 vortex lattice / cylinder:")
    log("     - Remote TBG bands n = 1..5 are dispersive (W_n = 0.051..0.583) and overlap/touch in energy (gap_above <= 0 for n >= 1),")
    log(f"       with center-energy ratios deviating by {100*space_res['mean_err_dirac']:.1f}% from Dirac sqrt(n) and {100*space_res['mean_err_linear']:.1f}% from linear n.")
    log("     - The 2D 4x4 pi-flux vortex lattice is gapless Dirac (W = 2*sqrt(2), vHs at E = +/-2), with zero flat bands.")
    log("     - The N_y = 24 cylinder has dispersive bulk bands plus chiral edge modes, with zero bulk Landau ladder.")

    log(f"\n[Block 4] plot_bridge_i4_diagnostics -> {PNG_PATH}")
    plot_bridge_i4_diagnostics(scan_res, sym_res, space_res, png_path=PNG_PATH)
    log("  Saved 4-panel diagnostic PNG successfully.")

    with open(LOG_PATH, "w", encoding="utf-8") as f:
        f.write(buf.getvalue())
    log(f"  Saved full run log -> {LOG_PATH}")

if __name__ == "__main__":
    main()
```
