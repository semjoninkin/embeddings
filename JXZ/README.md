# JXZ/ — Bridge JXZ [Failed]: Coupling Realistic Magic-Angle Graphene (JX1) with the Riemann Zeta Function

Notion:
- [\[044\] Bridge JXZ \[Failed\] (гипотеза)](https://app.notion.com/p/43f90e851bce81fba360e08f539d1e39)
- [\[044\] Bridge JXZ1 \[Failed\]: Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests](https://app.notion.com/p/43f90e851bce81c8aa41d57c71283534)

**Статус: [Failed]** — связь реалистичного графена при магическом угле (JX1) с нулями дзета-функции Римана не подтверждена.

Результаты JXZ1 (`k3_bridge_jxz1_zeta_graphene.py`, B_ext = 0, нуль свободных параметров, 66.58 с):
- спектральная дзета-функция ζ_BM(s, θ) — вычислена с высокой точностью (ДА);
- связка с KMS-мерой Конна–Марколли Z_CM(β) = ζ(β)·ζ(β − 1) — ДА;
- статистика интервалов уровней ⟨r⟩ против GUE/Римана 0.5996 — НЕТ (честный нулевой результат);
- критическая прямая s = 1/2 + i·t: корреляция D_BM с |ζ| = −0.1239 (все зоны) и −0.1902 (плоские зоны) — НЕТ (честный нулевой результат).

Зависимости: JXZ1 импортирует `k3_bridge_i1_defect_configuration` и `k3_bridge_jx1_real_graphene`; обе лежат локально в этой папке (копия JX1 — та же проверенная версия, что в `../JX/`). Изменена только строка `sys.path` в скрипте JXZ1.

Скрипты скопированы без изменений из исходных файлов на диске (это те же скрипты, что приведены на страницах Notion). Пути вывода внутри скриптов по-прежнему указывают на `/workspace/galois_k3`; лежащие здесь логи и PNG — результаты уже выполненных прогонов. Никакие расчёты при переносе не перезапускались.

## Файлы
- `bridge_jxz1_analysis_page.md` — текст страницы Notion
- `bridge_jxz1_page.md` — текст страницы Notion
- `bridge_jxz1_rainbow.png` — диаграмма
- `bridge_jxz1_run.txt` — лог прогона
- `bridge_jxz1_zeta_graphene.png` — диаграмма
- `bridge_jxz_page.md` — текст страницы Notion
- `k3_bridge_i1_defect_configuration.py` — скрипт
- `k3_bridge_jx1_real_graphene.py` — скрипт
- `k3_bridge_jxz1_zeta_graphene.py` — скрипт
