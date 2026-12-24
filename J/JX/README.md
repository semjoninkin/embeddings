# JX/ — Bridge JX1: реалистичный TBG и сравнение с Jarillo-Herrero (2018)

Второй этап цепочки **J/ → JX/ → JXY/**. Полная модель Бистрицера–Макдональда, B_ext = 0, без подгонки.

Файлы этапа JX1 (теперь в подпапке `JX1/`):
- `k3_bridge_jx1_real_graphene.py` — скрипт этапа JX1. Импортирует локальной папке. Отличия от исходника: только repo-relative `sys.path` и вывод в эту папку.
- `bridge_jx1_real_graphene_run.txt` — лог прогона (повторный прогон 2026-12-24).
- `bridge_jx1_real_graphene.png` — основная 4-панельная диагностика.
- `bridge_jx1_rainbow.png` — 4-панельная 2D-радужная диагностика.

Зависимость от J1: при κ = 0 JX1 воспроизводит эталон Bridge J1 α₁ = 0.5856635584 → θ₁ = 1.06326° с max |ΔE| = 1.023 × 10⁻¹¹ мэВ.

Результаты: κ = 0.75 → θ₁ = 1.07647°, W₀ = 0.5856 мэВ, Δ₀ = 34.9179 мэВ, n_s = 2.6940 × 10¹² см⁻², C = +1.0000.

Запуск из корня репозитория:

```bash
python3 J/JX/JX1/k3_bridge_jx1_real_graphene.py
python3 J/JX/JX1/k3_bridge_jx1_real_graphene.py --rainbow-only
```

Следующий этап: [`../JXY/JXY1/`](../JXY/JXY1/) (Bridge JXY1) использует локальную копию этого модуля.

## Дополнение: страницы Notion ветки JX

- [\[044\] Bridge JX: Magic Angles in Real 2D Graphene — Hypothesis (Pablo Jarillo-Herrero)](https://app.notion.com/p/43f90e851bce810ca3aaedfbb42b5de2) — тезисная страница гипотезы: `bridge_jx_page.md`
- [\[044\] Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](https://app.notion.com/p/43f90e851bce81998eedcc5bab98617b) — страница эксперимента: `bridge_jx1_page.md`

Ранее проверенные файлы этой папки не изменялись; добавлены только эти два текста страниц.

## Подпапки

- [`JX1/`](JX1/) — Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Jarillo-Herrero (2018).

Структура: каждый нумерованный подмост лежит в собственной подпапке; каждая подпапка автономна (нужные вспомогательные модули скопированы локально).
