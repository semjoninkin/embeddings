# A/ — Bridge A: Borcherds Products and Kudla-Millson Theta on K3

Bridge page: [Bridge A: Borcherds Products and Kudla-Millson Theta on K3](bridge_a_page.md)

The Bridge A page combines three directions (Direction 1–3), all with the status Verified, zero free parameters:

- **Direction 1 — Bridge A** (`k3_borcherds_kudla_millson.py`, Experiment 7): exact discriminant group A_M ≅ ℤ/4ℤ (det G_M = 4); the Weyl representation ρ_(T_M) coincides with the modular matrices of U(1)₄ (error ≤ 1.6 × 10⁻¹⁶); exact Borcherds / Kudla–Millson relations c_d(0) + a_d = 0 for d = 1, 2, 3.
- **Direction 2** (`k3_frobenius_vodd_high.py`, Experiment 8): Frobenius traces over 45 primes p ≡ 1 (mod 8), p ≤ 1201; V₄/p = +1 at all 45 primes; p = 41 is the only supersingular prime (Tr(V_odd) = 0).
- **Direction 3** (`k3_categorical_commutativity.py`, Experiment 9): machine-verified commutativity of the categorical diagram (intertwining ≈ 10⁻¹⁶) and a check of the U(2) Haar moments; diagram `k3_categorical_diagram.png`.


The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the corresponding bridge pages). Output paths inside the scripts are resolved relative to the folder of the script itself, so logs and figures are written next to the script; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files
- `borcherds_kudla_millson_run.txt` — run log
- `categorical_commutativity_run.txt` — run log
- `frobenius_vodd_high_run.txt` — run log
- `k3_borcherds_kudla_millson.py` — script
- `k3_categorical_commutativity.py` — script
- `k3_categorical_diagram.png` — diagram
- `k3_frobenius_vodd_high.py` — script
- `bridge_a_page.md` — page text (hypothesis and results).
