# D/ — Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones

Notion:
- [\[044\] Bridge D (хаб)](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90) — все три теста завершены
- [\[044\] Bridge D1: Cylinder Edge Test](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge D2: Edge Entropy vs SL(2, Z) KMS](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [\[044\] Bridge D3: Lee-Haldane Entanglement Spectrum](https://app.notion.com/p/43e90e851bce8199b9f2ce2d2869373b)

Результаты (нуль свободных параметров):
- **D1** (`k3_bridge_d_cylinder_edge.py`, Experiment 13): открытый цилиндр Хофштадтера, Φ = 1/4 и 1/8; киральность краёв ±1 = |C₀| (точное соответствие объём–край); ИК SL(2, ℤ) S-двойственность кирального края до ~10⁻¹⁵.
- **D2** (`k3_bridge_d2_edge_entropy_kms.py`, Experiment 14): энтропия запутанности фон Неймана по Пешелю: γ_free ≈ 0 (свободный U(1)₁), тогда как для дробного U(1)₄ ожидалось бы γ = ln 2 — честное разделение.
- **D3** (`k3_bridge_d3_li_haldane_es.py`, Experiment 15): киральный счёт Ли–Халдейна 1, 1, 2, 3, 5, 7, 11 совпадает на 100%; число топологических секторов честно отличается (1 против 4 у U(1)₄).

Полный текст Notion-страницы Bridge D1 не удалось получить целиком: и экспорт от 2026-12-24, и коннектор Notion обрезают её примерно на 20 КБ. Поэтому текст страницы сюда не включён (обрезанная версия не выдаётся за полную); код, лог и диаграммы этого моста лежат в папке. Страницы D1 Analysis, D2, D3 и D3 Analysis включены полностью.

Скрипты скопированы без изменений из исходных файлов на диске (это те же скрипты, что приведены на страницах Notion). Пути вывода внутри скриптов по-прежнему указывают на `/workspace/galois_k3`; лежащие здесь логи и PNG — результаты уже выполненных прогонов. Никакие расчёты при переносе не перезапускались.

## Файлы
- `bridge_d1_analysis_page.md` — текст страницы Notion
- `bridge_d2_edge_entropy_kms.png` — диаграмма
- `bridge_d2_edge_entropy_kms_run.txt` — лог прогона
- `bridge_d2_page.md` — текст страницы Notion
- `bridge_d3_analysis_page.md` — текст страницы Notion
- `bridge_d3_li_haldane_es.png` — диаграмма
- `bridge_d3_li_haldane_es_run.txt` — лог прогона
- `bridge_d3_page.md` — текст страницы Notion
- `bridge_d_cylinder_edge.png` — диаграмма
- `bridge_d_cylinder_edge_run.txt` — лог прогона
- `bridge_d_page.md` — текст страницы Notion
- `k3_bridge_d2_edge_entropy_kms.py` — скрипт
- `k3_bridge_d3_li_haldane_es.py` — скрипт
- `k3_bridge_d_cylinder_edge.py` — скрипт
