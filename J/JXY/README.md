# JXY/ — Bridge JXY1: топологический / черновский изолятор и целочисленный QAHE

Третий этап цепочки **J/ → JX/ → JXY/**. B_ext = 0, без подгонки.

Файлы этапа JXY1 (теперь в подпапке `JXY1/`):
- `k3_bridge_jxy1_topological_insulator.py` — скрипт этапа JXY1. Импортирует реалистичную модель JX1 и помощник I1 из локальных копий в `JXY1/` (папка автономна). Отличия от исходника: только `sys.path` и вывод в эту папку.
- `bridge_jxy1_run.txt` — лог прогона (повторный прогон 2026-12-24).
- `bridge_jxy1_topological_insulator.png` — Фигура 1, основная 4-панельная диагностика.
- `bridge_jxy1_rainbow.png` — Фигура 2, 4-панельная 2D-радужная диагностика.

Зависимость от JX1: фиксированные κ = 0.75, θ₁ = 1.07647°.

Результаты (односторонняя hBN Δ_hBN = 15.0 мэВ): E_gap = 4.2976 мэВ (симметричная hBN 10.2771 мэВ), Δ₀ = 28.4416 мэВ, C₋ = −1.000000, C₊ = +1.000000, плато Кубо σ_xy = −1.000000 · e²/h (откл. 1.83 × 10⁻¹³), W_WCC = ±1.000000, фазовая карта 120 / 132.

Оговорка: результат строго в одной долине K; при равном заселении K и K′ вклады сокращаются.

Запуск из корня репозитория:

```bash
python3 J/JXY/JXY1/k3_bridge_jxy1_topological_insulator.py
```

## Дополнение: страницы Notion ветки JXY

- [\[044\] Bridge JXY: \[Pre-Zeta\] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis](https://app.notion.com/p/43f90e851bce81e99443c6a085d67ae2) — тезисная страница гипотезы: `bridge_jxy_page.md`

Ранее проверенные файлы этой папки не изменялись; добавлены только тексты страниц. Устаревшие упоминания прежнего имени этой ветки (на «X» вместо «Y») в скопированных текстах заменены на JXY.
- `bridge_jxy1_page.md` — exported Notion page text (hypothesis and results).

## Подпапки

- [`JXY1/`](JXY1/) — Bridge JXY1: Topological Chern Insulator & Integer QAHE.
- [`JXY2/`](JXY2/) — Bridge JXY2: Spin–Valley Polarization and Net Observable QAHE (experimental hypothesis / stub).

Структура: каждый нумерованный подмост лежит в собственной подпапке; каждая подпапка автономна (нужные вспомогательные модули скопированы локально).
