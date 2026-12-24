# J/ — Bridge J1: Magic Angle (последовательность α_n в киральном TBG)

Первый этап цепочки **J/ → JX/ → JXY/**. Ноль подгоночных параметров, B_ext = 0.

Файлы этапа J1 (теперь в подпапке `J1/`):
- `k3_bridge_j_magic_angle.py` — скрипт этапа J1. Импортирует помощник решётки/монодромии из локальной папке. Отличия от исходника: только repo-relative `sys.path` и вывод в эту папку.
- `bridge_j_magic_angle_run.txt` — лог прогона.
- `bridge_j_magic_angle.png` — основная 4-панельная диагностика.
- `bridge_j1_rainbow.png` — 4-панельная 2D-радужная диагностика.

Результаты: α₁ = 0.5856635584 (θ₁ = 1.06326°), α₂ = 2.2211821738 (θ₂ = 0.28035°), α₃ = 3.7514055591 (θ₃ = 0.16599°); на всех трёх углах C(A) = +1 и вихревая намотка AB winding(ψ₂) = +1.

Запуск из корня репозитория:

```bash
python3 J/J1/k3_bridge_j_magic_angle.py
python3 J/J1/k3_bridge_j_magic_angle.py --rainbow-only
```

Следующий этап: [`JX/JX1/`](JX/JX1/) (Bridge JX1) использует α₁ этого этапа как эталон кирального предела.

## Дополнение: страницы Notion ветки J

- [\[044\] Bridge J: Magic Angle — Hypothesis on Emergent α_n Sequence](https://app.notion.com/p/43f90e851bce819984dbf8a9a07c9277) — тезисная страница гипотезы: `bridge_j_page.md`
- [\[044\] Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](https://app.notion.com/p/43f90e851bce818fa82fc86e96be6b72) — страница эксперимента: `bridge_j1_page.md`

Ранее проверенные файлы этой папки не изменялись; добавлены только эти два текста страниц.

## Подпапки

- [`J1/`](J1/) — Bridge J1: Magic Angle — Emergent α_n Sequence.
- [`JX/`](JX/) — Bridge JX (с подпапкой [`JX1/`](JX/JX1/)): Realistic Twisted Bilayer Graphene (Jarillo-Herrero 2018).
- [`JXY/`](JXY/) — Bridge JXY (с подпапками [`JXY1/`](JXY/JXY1/) и [`JXY2/`](JXY/JXY2/)): Topological Chern Insulator & Integer QAHE.
- [`JXZ/`](JXZ/) — Bridge JXZ [Failed] (с подпапкой [`JXZ1/`](JXZ/JXZ1/)): Spectral Zeta & Riemann-Zero Tests.

Структура: каждый нумерованный подмост лежит в собственной подпапке; каждая подпапка автономна (нужные вспомогательные модули скопированы локально).
