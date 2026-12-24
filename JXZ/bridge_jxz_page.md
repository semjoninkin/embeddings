# [044] Bridge JXZ [Failed]: Coupling Realistic Magic-Angle Graphene (JX1) with the Riemann Zeta Function — Hypothesis

Статус: рабочая гипотеза (до экспериментальной проверки в <code>Bridge JXZ1</code>).<br>Формат: чистый Юникод, без LaTeX.<br>Связанные страницы: [[044] Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](https://app.notion.com/p/43f90e851bce81998eedcc5bab98617b) · [[044] Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](https://app.notion.com/p/43f90e851bce818fa82fc86e96be6b72) · [[044] Bridge JXY: [Pre-Zeta] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis](https://app.notion.com/p/43f90e851bce81e99443c6a085d67ae2) · [[044] Bridge JXY1: [Pre-Zeta] Topological Insulator and Integer QAHE in Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d) · [[044] Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0](https://app.notion.com/p/43f90e851bce810b8654ddf6cec96fdf) · [[044] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad)

---

## 1. Формулировка гипотезы <code>Bridge JXZ</code>

В предыдущих этапах были независимо проверены два полюса нашей модели:

1. Арифметический фундамент (<code>Bridge C</code> / <code>k3_bridge_c_sl2z_kms.py</code> и <code>k3_hasse_weil_kms.py</code>): статсумма Конна–Марколли <code>Z_CM(β) = ζ(β) · ζ(β − 1)</code> и дзета-функция Хассе–Вейля K3-поверхности с критическими полюсами дзета-функции Римана <code>ζ(s)</code> при <code>β_c = 1, 2, 3</code>.
2. Физическая графеновая модель (<code>Bridge JX1</code>): полный гамильтониан Бистритцера–Макдональда реалистичного скрученного двухслойного графена (<code>a₀ = 2.46 Å</code>, <code>ℏv_F = 5.944 eV·Å</code>, <code>w₁ = 110 meV</code>, релаксированное отношение <code>κ = w₀ / w₁ = 0.75</code>, <code>θ₁ = 1.07647°</code>, <code>B_ext = 0</code>, нуль подгонки), который напрямую попал в экспериментальное окно Пабло Харильо-Эрреро (<code>1.05°–1.16°</code>) и в <code>Bridge JXY1</code> дал точный черновский изолятор (<code>C = ∓1</code>, <code>σ_xy = −e²/h</code>).

Рабочая гипотеза <code>Bridge JXZ</code>:<br>Если соединить реалистичную графеновую модель из <code>Bridge JX1</code> напрямую с дзета-функцией Римана <code>ζ(s)</code> и KMS-мерой Конна–Марколли <code>Z_CM(β) = ζ(β) · ζ(β − 1)</code> (без единого подгоночного параметра), то в эксперименте <code>Bridge JXZ1</code> проявится воспроизводимая, проверяемая математическая связь:

- спектральная дзета-функция <code>ζ_BM(s, θ, κ) = (1 / N_k) ∑_{k, n} |E_n(k) / w₁|⁻ˢ</code> реалистичного гамильтониана Бистритцера–Макдональда покажет чёткую критическую особенность на магическом угле <code>θ₁ = 1.07647°</code>, согласованную с полюсами <code>Z_CM(β) = ζ(β) · ζ(β − 1)</code>;
- статистика интервалов уровней спектра <code>H_BM(k)</code> (параметр <code>⟨r⟩</code>) и/или спектральная корреляция с нетривиальными нулями дзета-функции Римана <code>γ_n</code> (<code>ζ(1/2 + i·γ_n) = 0</code>) пройдёт честный тест без подгонки (с чётким ответом «да» или «нет» по каждому критерию).

---

## 2. Критерии честной проверки (передаются в <code>Bridge JXZ1</code>)

- Нуль свободных параметров: используются только проверенные константы <code>Bridge JX1</code> и точная <code>ζ(s)</code>.
- Фальсифицируемость: любой отрицательный или частичный результат (например, если статистика окажется пуассоновской <code>⟨r⟩ ≈ 0.386</code>, а не GUE <code>0.600</code>, или если прямого совпадения с нулями <code>γ_n</code> нет) фиксируется честно, без подгонки.
- Экспериментальная проверка: вынесена на отдельную страницу <code>Bridge JXZ1</code> (включая обе 4-панельные фигуры — количественную диагностику и 2D-радугу).

---

## Итоги экспериментальной проверки (<code>Bridge JXZ1</code>)

- Страница эксперимента: [Bridge JXZ1: Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests on Realistic TBG (B\_ext = 0)](https://app.notion.com/p/43f90e851bce81c8aa41d57c71283534) (выполнено и проверено, нуль подгонки, <code>B_ext = 0</code>).
- Подтверждено (ДА): спектральная дзета-функция реалистичного графена <code>ζ_BM(s, θ)</code> даёт резкий резонанс на магическом угле <code>θ₁ = 1.07647°</code> (<code>θ_peak = 1.06667°</code>, внутри окна Харильо-Эрреро <code>1.05°–1.16°</code>): усиление <code>8,422.45×</code> при <code>s = 2.0</code>, <code>77,115.62×</code> при <code>s = 2.5</code> и <code>641,521.60×</code> при <code>s = 3.0</code> (сходимость <code>N_shell = 5 → 6</code>: <code>1.72 × 10⁻⁸</code>). Связка с KMS-статсуммой Конна–Марколли <code>Z_CM(β) = ζ(β)·ζ(β − 1)</code> сохраняет вертикальную долину магического угла (<code>12,922×</code> при <code>β = 2.05</code> до <code>1.19 × 10⁸×</code> при <code>β = 4.00</code>), горизонтальный K3-полюс <code>β_c = 2.0</code>, число Черна <code>C_+ = +1.000000</code> и AB-вихри (<code>winding = +1.0000</code>).
- Не подтверждено (честное НЕТ): чистый периодический <code>H_BM(k)</code> имеет близкую к пуассоновской статистику интервалов (<code>⟨r⟩ = 0.4148 ± 0.0024</code> при <code>Δ_hBN = 0</code> и <code>0.4149 ± 0.0024</code> при <code>Δ_hBN = 15 meV</code>, тогда как контроль на 100 нулях Римана даёт GUE <code>⟨r⟩ = 0.6098 ± 0.0193</code>), а прямая сумма <code>D_BM(t)</code> на критической прямой <code>s = 1/2 + i·t</code> не отслеживает нули Римана <code>γ₁…γ₁₃</code> (<code>r_corr = −0.1239</code>, <code>z = −0.42</code>).

- [[044] Bridge JXZ1 [Failed]: Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests on Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce81c8aa41d57c71283534)
