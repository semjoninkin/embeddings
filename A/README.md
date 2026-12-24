# A/ — Bridge A: Borcherds Products and Kudla-Millson Theta on K3

Notion: [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)

Страница Bridge A объединяет три направления (Direction 1–3), все со статусом Verified, нуль свободных параметров:

- **Direction 1 — Bridge A** (`k3_borcherds_kudla_millson.py`, Experiment 7): точная группа дискриминанта A_M ≅ ℤ/4ℤ (det G_M = 4); представление Вейля ρ_(T_M) совпадает с модулярными матрицами U(1)₄ (ошибка ≤ 1.6 × 10⁻¹⁶); точные соотношения Борчердса / Кудлы–Милсона c_d(0) + a_d = 0 для d = 1, 2, 3.
- **Direction 2** (`k3_frobenius_vodd_high.py`, Experiment 8): следы Фробениуса по 45 простым p ≡ 1 (mod 8), p ≤ 1201; V₄/p = +1 на всех 45 простых; p = 41 — единственное суперсингулярное простое (Tr(V_odd) = 0).
- **Direction 3** (`k3_categorical_commutativity.py`, Experiment 9): машинно проверенная коммутативность категориальной диаграммы (интертвайнинг ≈ 10⁻¹⁶) и проверка моментов Хаара U(2); диаграмма `k3_categorical_diagram.png`.

Полный текст Notion-страницы Bridge A не удалось получить целиком: и экспорт от 2026-12-24, и коннектор Notion обрезают её примерно на 20 КБ. Поэтому текст страницы сюда не включён (обрезанная версия не выдаётся за полную); код, лог и диаграммы этого моста лежат в папке.

Скрипты скопированы без изменений из исходных файлов на диске (это те же скрипты, что приведены на страницах Notion). Пути вывода внутри скриптов по-прежнему указывают на `/workspace/galois_k3`; лежащие здесь логи и PNG — результаты уже выполненных прогонов. Никакие расчёты при переносе не перезапускались.

## Файлы
- `borcherds_kudla_millson_run.txt` — лог прогона
- `categorical_commutativity_run.txt` — лог прогона
- `frobenius_vodd_high_run.txt` — лог прогона
- `k3_borcherds_kudla_millson.py` — скрипт
- `k3_categorical_commutativity.py` — скрипт
- `k3_categorical_diagram.png` — диаграмма
- `k3_frobenius_vodd_high.py` — скрипт
