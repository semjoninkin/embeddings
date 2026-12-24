# B/ — Bridge B: V_odd Galois Motive and Automorphic Form

Notion: [\[044\] Bridge B: V_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)

Статус: проверено (Verified), нуль свободных параметров.
- `k3_bridge_b_vodd_euler.py` (Experiment 10): точное поле a_p(V₁) в ℤ[ζ₈] и локальные эйлеровы множители; тест над 𝔽_(p²) опроверг dim(V₁) = 2 и доказал dim(V₁) = 3 (dim(V_odd) = 12) и точное 22-мерное разложение H²(K3).
- `k3_bridge_b_kuga_satake_check.py` (Experiment 11): независимая проверка при p = 17 и p = 73 над 𝔽_(p²) и 6-й момент Хаара по 45 простым p ≤ 1201. Импортирует `k3_bridge_b_vodd_euler` из этой же папки.

Диаграмм PNG для Bridge B в Notion и на диске нет.

Скрипты скопированы без изменений из исходных файлов на диске (это те же скрипты, что приведены на страницах Notion). Пути вывода внутри скриптов по-прежнему указывают на `/workspace/galois_k3`; лежащие здесь логи и PNG — результаты уже выполненных прогонов. Никакие расчёты при переносе не перезапускались.

## Файлы
- `bridge_b_kuga_satake_check_run.txt` — лог прогона
- `bridge_b_page.md` — текст страницы Notion
- `bridge_b_vodd_euler_run.txt` — лог прогона
- `k3_bridge_b_kuga_satake_check.py` — скрипт
- `k3_bridge_b_vodd_euler.py` — скрипт
