# G/ — Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure

Notion:
- [\[044\] Bridge G (хаб)](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [\[044\] Bridge G1: Twisted Bilayer Hexagonal Lattice](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [\[044\] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer](https://app.notion.com/p/43f90e851bce817f96dde18cc968a69c)
- [\[044\] Bridge G3: Direct Hamiltonian Monodromy](https://app.notion.com/p/43f90e851bce8189a328d806801abbad)
- [\[044\] Bridge GG: 3D Bulk Defect Geometry](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)

Результаты (нуль свободных параметров, кроме физического угла скрутки θ):
- **G1** (`k3_bridge_g_twisted_bilayer.py`, Experiment 20): первый магический угол α₁ = 0.58566356 (θ₁ = 1.06326°), плоская зона max E₀(k) = 2.968 × 10⁻⁸; намотка ψ₂ вокруг AB = +1; энтропия KMS плоской зоны = ln 2.
- **G2** (`k3_bridge_g2_edge_theta3.py`, Experiment 23): краевая KMS-статсумма совпадает с чётным вакуумным характером (макс. ошибка 3.238 × 10⁻¹⁶); корреляция на границе +0.993745.
- **G3** (`k3_bridge_g3_monodromy_hamiltonian.py`, Experiment 24): подтверждены C = +1, единичный дефект AB +1; честный отрицательный результат: одиночный H_TBG даёт абелеву голономию ранга 1 — без дополнительной структуры нет неабелевой B₂₄ и 4-кратного расщепления U(1)₄.
- **GG**: тезисный мост, непроверенные рабочие гипотезы (3D-объём, киральный боббер, соты {7, 3, 3}); скриптов и диаграмм нет.

Скрипты скопированы без изменений из исходных файлов на диске (это те же скрипты, что приведены на страницах Notion). Пути вывода внутри скриптов по-прежнему указывают на `/workspace/galois_k3`; лежащие здесь логи и PNG — результаты уже выполненных прогонов. Никакие расчёты при переносе не перезапускались.

## Файлы
- `bridge_g1_analysis_page.md` — текст страницы Notion
- `bridge_g1_page.md` — текст страницы Notion
- `bridge_g2_edge_theta3.png` — диаграмма
- `bridge_g2_edge_theta3_run.txt` — лог прогона
- `bridge_g2_page.md` — текст страницы Notion
- `bridge_g3_monodromy_hamiltonian.png` — диаграмма
- `bridge_g3_monodromy_run.txt` — лог прогона
- `bridge_g3_page.md` — текст страницы Notion
- `bridge_g_page.md` — текст страницы Notion
- `bridge_g_twisted_bilayer.png` — диаграмма
- `bridge_g_twisted_bilayer_run.txt` — лог прогона
- `bridge_gg_page.md` — текст страницы Notion
- `k3_bridge_g2_edge_theta3.py` — скрипт
- `k3_bridge_g3_monodromy_hamiltonian.py` — скрипт
- `k3_bridge_g_twisted_bilayer.py` — скрипт
