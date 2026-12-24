# F/ — Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series

Notion:
- [\[044\] Bridge F (хаб)](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge F1: Theta Series from Jacobi Identities](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1](https://app.notion.com/p/43e90e851bce815abd8fc84bfee50506)
- [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)

Результаты (нуль свободных параметров):
- **F1** (`k3_bridge_f1_jacobi_theta.py`, Experiment 19): тождества Якоби и переход чётный→нечётный сектор, макс. отн. ошибка 1.443 × 10⁻¹⁵; S-двойственность ~10⁻¹⁶; намотка θ₁ вокруг z = 0 равна +1.
- **F2** (`k3_bridge_f2_odd_sector.py`, Experiment 21): поведение θ₂/θ₁ на границе и у единичного дефекта; намотка +1; корреляция с волновой функцией плоской зоны G1 на границе +0.993749. Связь с B₂₄ не доказана (отмечено на странице).
- **F3** (`k3_bridge_f3_shimura_b24.py`, Experiment 22): алгебраическая часть выполнена — 24 параболические матрицы, действие B₂₄ (соотношения Артина ~10⁻¹⁵); физический переход к 24 слоям 2D-материала оставлен как непроверенная гипотеза.


Скрипты скопированы без изменений из исходных файлов на диске (это те же скрипты, что приведены на страницах Notion). Пути вывода внутри скриптов по-прежнему указывают на `/workspace/galois_k3`; лежащие здесь логи и PNG — результаты уже выполненных прогонов. Никакие расчёты при переносе не перезапускались.

## Файлы (в этой папке)
- `bridge_f_page.md` — текст страницы Notion

## Подпапки

- [`F1/`](F1/) — Bridge F1: Theta Series from Jacobi Identities.
- [`F2/`](F2/) — Bridge F2: Odd Sector Theta 2 and Theta 1.
- [`F3/`](F3/) — Bridge F3: KMS Lift on Shimura Varieties and K3.

Структура: каждый нумерованный подмост лежит в собственной подпапке; каждая подпапка автономна (нужные вспомогательные модули скопированы локально).
