# E/ — Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry

Notion:
- [\[044\] Bridge E (хаб)](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [\[044\] Bridge E2: Right-Edge Majorana Mode](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [\[044\] Bridge E3 (E1 + E2): Majorana Braiding](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)

Результаты (нуль свободных параметров):
- **E1** (Experiment 16): класс D, Δ = 1, Φ = 1/4, μ = −1.85 — спектральный ℤ₂-пфаффиан ν_1D(0) = ν_1D(π) = −1 (топологический), нулевые моды E₀ ≈ 10⁻¹⁵; контроль Δ = 0 тривиален (+1).
- **E2** (Experiment 17): правая майорановская мода γ_R = γ_R⁺ выделена независимо: ‖Ξψ_R − ψ_R‖ ~ 10⁻¹⁵, {g_R, g_R⁺} = 2.000000, утечка на левый край → 0 при росте L_x.
- **E3** (Experiment 18): адиабатический обмен майорановских мод: U_braid → [[0, −1], [1, 0]], U_braid² → −I (‖U² + I‖ = 1.1 × 10⁻⁸ при L_arm = 36); контроль расплетения даёт +I.

Полный текст Notion-страницы Bridge E3 не удалось получить целиком: и экспорт от 2026-12-24, и коннектор Notion обрезают её примерно на 20 КБ. Поэтому текст страницы сюда не включён (обрезанная версия не выдаётся за полную); код, лог и диаграммы этого моста лежат в папке. Страницы E, E1, E1 Analysis, E2, E2 Analysis и E3 Analysis включены полностью.

Скрипты скопированы без изменений из исходных файлов на диске (это те же скрипты, что приведены на страницах Notion). Пути вывода внутри скриптов по-прежнему указывают на `/workspace/galois_k3`; лежащие здесь логи и PNG — результаты уже выполненных прогонов. Никакие расчёты при переносе не перезапускались.

## Файлы
- `bridge_e1_analysis_page.md` — текст страницы Notion
- `bridge_e1_page.md` — текст страницы Notion
- `bridge_e1_phs_majorana.png` — диаграмма
- `bridge_e1_phs_majorana_run.txt` — лог прогона
- `bridge_e2_analysis_page.md` — текст страницы Notion
- `bridge_e2_page.md` — текст страницы Notion
- `bridge_e2_right_majorana.png` — диаграмма
- `bridge_e2_right_majorana_run.txt` — лог прогона
- `bridge_e3_analysis_page.md` — текст страницы Notion
- `bridge_e3_majorana_braiding.png` — диаграмма
- `bridge_e3_majorana_braiding_run.txt` — лог прогона
- `bridge_e_page.md` — текст страницы Notion
- `k3_bridge_e1_phs_majorana.py` — скрипт
- `k3_bridge_e2_right_majorana.py` — скрипт
- `k3_bridge_e3_majorana_braiding.py` — скрипт
