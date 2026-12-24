# [044] Bridge JXY: [Pre-Zeta] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis

Статус: гипотеза подтверждена в эксперименте [Bridge JXY1: Topological Insulator and Integer Quantum Anomalous Hall Effect in Realistic TBG (B\_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d) (<code>B_ext = 0</code>, нуль подгонки).<br>Формат: чистый Юникод, без LaTeX.<br>Связанные страницы: [[044] Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](https://app.notion.com/p/43f90e851bce81998eedcc5bab98617b) · [[044] Bridge JX: Magic Angles in Real 2D Graphene — Hypothesis (Pablo Jarillo-Herrero)](https://app.notion.com/p/43f90e851bce810ca3aaedfbb42b5de2) · [[044] Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](https://app.notion.com/p/43f90e851bce818fa82fc86e96be6b72) · [[044] Bridge J: Magic Angle — Hypothesis on Emergent α_n Sequence](https://app.notion.com/p/43f90e851bce819984dbf8a9a07c9277) · [[044] Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0](https://app.notion.com/p/43f90e851bce810b8654ddf6cec96fdf) · [Bridge G3](https://app.notion.com/p/43e90e851bce8189a328d806801abbad)

---

## 1. Гипотеза <code>Bridge JXY</code> (от магических углов графена к топологическим изоляторам и эффекту Холла)

Вся предыдущая цепочка (<code>Bridge G3 → I1–I4 → J/J1 → JX/JX1</code>) построила и проверила без подгонки реалистичную модель скрученного двухслойного графена (<code>κ = w₀ / w₁ = 0.75</code>, <code>θ₁ = 1.076°</code>, <code>Δ₀ = 34.9 meV</code>, <code>n_s = 2.694 × 10¹² cm⁻²</code>), в которой при нулевом внешнем магнитном поле (<code>B_ext = 0</code>) выживает квантованное число Черна <code>C = +1</code> в подрешёточно-поляризованном базисе.

Гипотеза <code>Bridge JXY</code>: используя всю уже построенную модель без новых свободных параметров, мы можем перейти от магических углов реального графена напрямую к:

1. Топологическому (черновскому) изолятору (Chern / Topological Insulator): слабое нарушение подрешёточной симметрии <code>C_2z</code> (физически реализуемое, например, выравниванием с подложкой гексагонального нитрида бора <code>hBN</code>, добавляющей массу <code>Δ_hBN · σ_z</code>) должно открыть топологическую щель <code>E_gap > 0</code> внутри плоской зоны и изолировать зону с точным ненулевым числом Черна <code>C = ±1</code> при <code>B_ext = 0</code>.
2. Целочисленному квантовому аномальному эффекту Холла (Integer Quantum Anomalous Hall Effect, QAHE): в открывшейся топологической щели проводимость Холла по формуле Кубо должна квантоваться на точном плато <code>σ_xy = C · (e² / h) = ±1 · (e² / h)</code> без внешнего магнитного поля (<code>B_ext = 0</code>), сопровождаясь киральной краевой модой на границе образца (соответствие «объём–граница» из <code>Bridge G2 / G3</code>).
3. (Дальнейший горизонт, не в <code>JXY1</code>): после подтверждения целочисленного эффекта Холла (<code>C = ±1</code>, <code>σ_xy = ±e²/h</code>) открывается путь к дробному квантовому аномальному эффекту Холла (FQAH) при взаимодействии в той же изолированной <code>C = +1</code> зоне.

---

## 2. Статус и сводка проверки (<code>Bridge JXY1</code>)

- Статус: гипотеза численно подтверждена (выполнено и проверено, <code>B_ext = 0</code>, нуль свободных параметров).
- Выполненный эксперимент: [Bridge JXY1: Topological Insulator and Integer Quantum Anomalous Hall Effect in Realistic TBG (B\_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d) (скрипт <code>/workspace/k3_bridge_jxy1_topological_insulator.py</code>).
- Ключевые проверенные числа (<code>κ = 0.75</code>, <code>θ₁ = 1.07647°</code>, <code>Δ_hBN = 15 meV</code>, <code>B_ext = 0</code>, <code>N_shell = 6</code>, <code>24×24 BZ</code>):
  - Односторонняя подложка hBN (<code>Δ_hBN · σ_z ⊗ P_top</code>): топологическая щель <code>E_gap = 4.2976 meV</code> (<code>Δ₀ = 28.4416 meV</code>, сходимость <code>|E_gap(N=6) − E_gap(N=5)| = 0.00000 meV</code>); симметричная hBN: <code>E_gap = 10.2771 meV</code>.
  - Точные числа Черна (FHS): <code>C_− = −1.000000</code>, <code>C_+ = +1.000000</code> (<code>C_− + C_+ = −2.22 × 10⁻¹⁶</code>).
  - Квантованное плато Кубо внутри щели при <code>B_ext = 0</code>: <code>σ_xy = −1.000000 · (e² / h)</code> (макс. отклонение от целого <code>1.83 × 10⁻¹³</code>).
  - Петля Вильсона / поток центров Ваннье (<code>36×36</code>): <code>W_WCC(E_−) = +1.000000</code>, <code>W_WCC(E_+) = −1.000000</code>, сумма <code>0.000000</code> ⇒ строго <code>|C| = 1</code> киральная краевая мода.
  - Физическая оговорка: квантованный суммарный QAHE (<code>σ_xy = ±e²/h</code>) реализуется при спонтанной долин-спиновой поляризации (нечётные заполнения <code>ν = +3, +1</code>, как в Sharpe et al. Science 2019 и Serlin et al. Science 2020); при равном заселении обеих долин <code>K</code> и <code>K'</code> система является долинным холловским изолятором (<code>C(K) + C(K') = 0</code>).

- [[044] Bridge JXY1: [Pre-Zeta] Topological Insulator and Integer QAHE in Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d)
