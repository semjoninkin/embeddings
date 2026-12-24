# I/ — Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics

Notion:
- [\[044\] Bridge I (хаб)](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419)
- [\[044\] Bridge I1: Berry Braiding and Direct Level-4 KMS Test](https://app.notion.com/p/43f90e851bce81bbab21f3accbdfdefa)
- [\[044\] Bridge I2: 2D Lattice of Defects](https://app.notion.com/p/43f90e851bce81d49f6ee194a3b162dc)
- [\[044\] Bridge I3: KMS Dynamics](https://app.notion.com/p/43f90e851bce81118da1c97c3db37983)
- [\[044\] Bridge I4: Landau Levels from Vacuum Symmetry Breaking](https://app.notion.com/p/43f90e851bce812ea890f83b8ecaf252)

Результаты (нуль свободных параметров):
- **I1**: 4 единичных дефекта в 2D дают неабелевы матрицы Берри Вильчека–Зи ранга 2 (‖[U₁, U₂]‖_F = 1.414214); при ν = 1/4 — точное 4-кратное вырождение U(1)₄ (d_gs = 4), W₁W₂ = (−i)W₂W₁.
- **I2**: периодическая 2D-решётка вихрей 4 × 4: намотка +1 на всех 16 ядрах, 2D-дифракция; неабелево плетение и уровень 4 сохраняются на квадратной и деформированной решётках.
- **I3**: KMS-динамика: граничное условие KMS в равновесии до 3.576 × 10⁻¹⁸; Z_conf = 4, S = ln 4 сохраняются при медленном воздействии; 2D-радуга: 16/16 вихрей с намоткой +1.
- **I4**: киральный TBG при α₁ = 0.58566356: W₀ = 5.777 × 10⁻⁸, Δ₀ = 0.547143, C = +1.000000 при B_ext = 0 — нулевой уровень Ландау есть; полной лестницы уровней Ландау (n ≥ 1) нет (честный отрицательный результат).
- **II**: гипотеза, не запущено, скриптов и диаграмм нет.

Зависимости внутри папки: I2 импортирует I1; I3 импортирует I1 и I2; I4 импортирует I1, I2 и I3 — все лежат локально здесь. Изменена только строка `sys.path` (на каталог этого файла).

Скрипты скопированы без изменений из исходных файлов на диске (это те же скрипты, что приведены на страницах Notion). Пути вывода внутри скриптов по-прежнему указывают на `/workspace/galois_k3`; лежащие здесь логи и PNG — результаты уже выполненных прогонов. Никакие расчёты при переносе не перезапускались.

## Файлы (в этой папке)
- `bridge_i_page.md` — текст страницы Notion

## Подпапки

- [`I1/`](I1/) — Bridge I1: Berry Braiding and Direct Level-4 KMS Test.
- [`I2/`](I2/) — Bridge I2: 2D Lattice of Defects.
- [`I3/`](I3/) — Bridge I3: KMS Dynamics.
- [`I4/`](I4/) — Bridge I4: Landau Levels from Vacuum Symmetry Breaking (+I4 Analysis).
- [`II/`](II/) — Bridge II: Emergent Landau Levels from Vacuum Symmetry Breaking (hypothesis page).

Структура: каждый нумерованный подмост лежит в собственной подпапке; каждая подпапка автономна (нужные вспомогательные модули скопированы локально).
