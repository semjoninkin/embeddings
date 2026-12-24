# JXY/ — Bridge JXY1: топологический / черновский изолятор и целочисленный QAHE

Третий этап цепочки **J/ → JX/ → JXY/**. B_ext = 0, без подгонки.

Файлы:
- `k3_bridge_jxy1_topological_insulator.py` — скрипт этапа JXY1. Импортирует реалистичную модель из `../JX/k3_bridge_jx1_real_graphene.py` и помощник из локальной папке через repo-relative `sys.path`. Отличия от исходника: только `sys.path` и вывод в эту папку.
- `bridge_jxy1_run.txt` — лог прогона (повторный прогон 2026-12-24).
- `bridge_jxy1_topological_insulator.png` — Фигура 1, основная 4-панельная диагностика.
- `bridge_jxy1_rainbow.png` — Фигура 2, 4-панельная 2D-радужная диагностика.

Зависимость от JX1: фиксированные κ = 0.75, θ₁ = 1.07647°.

Результаты (односторонняя hBN Δ_hBN = 15.0 мэВ): E_gap = 4.2976 мэВ (симметричная hBN 10.2771 мэВ), Δ₀ = 28.4416 мэВ, C₋ = −1.000000, C₊ = +1.000000, плато Кубо σ_xy = −1.000000 · e²/h (откл. 1.83 × 10⁻¹³), W_WCC = ±1.000000, фазовая карта 120 / 132.

Оговорка: результат строго в одной долине K; при равном заселении K и K′ вклады сокращаются.

Запуск из корня репозитория:

```bash
python3 JXY/k3_bridge_jxy1_topological_insulator.py
```

## Дополнение: страницы Notion ветки JXY

- [\[044\] Bridge JXY: \[Pre-Zeta\] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis](https://app.notion.com/p/43f90e851bce81e99443c6a085d67ae2) — тезисная страница гипотезы: `bridge_jxy_page.md`
- [\[044\] Bridge JXY1: \[Pre-Zeta\] Topological Insulator and Integer QAHE in Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d) — страница эксперимента (её полный текст не включён: экспорт и коннектор Notion обрезают её примерно на 20 КБ).
- [\[044\] Bridge JXY2: \[Pre-Zeta\] Spin–Valley Polarization and Net Observable QAHE — Stub](https://app.notion.com/p/43f90e851bce8178acf0f33a39c8f532) — заглушка, не запущено, скриптов нет: `bridge_jxy2_page.md`

Ранее проверенные файлы этой папки не изменялись; добавлены только тексты страниц. Устаревшие упоминания прежнего имени этой ветки (на «X» вместо «Y») в скопированных текстах заменены на JXY.
