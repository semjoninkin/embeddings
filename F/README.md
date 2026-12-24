# F/ — Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series

Notion:
- [\[044\] Bridge F (hub)](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge F1: Theta Series from Jacobi Identities](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [\[044\] Bridge F2: Odd Sector Theta 2 and Theta 1](https://app.notion.com/p/43e90e851bce815abd8fc84bfee50506)
- [\[044\] Bridge F3: KMS Lift on Shimura Varieties and K3](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)

Results (zero free parameters):
- **F1** (`k3_bridge_f1_jacobi_theta.py`, Experiment 19): Jacobi identities and the even→odd sector transition, max. rel. error 1.443 × 10⁻¹⁵; S-duality ~10⁻¹⁶; the winding of θ₁ around z = 0 is +1.
- **F2** (`k3_bridge_f2_odd_sector.py`, Experiment 21): behavior of θ₂/θ₁ at the boundary and near a unit defect; winding +1; correlation with the G1 flat-band wave function at the boundary +0.993749. The connection with B₂₄ is not proven (noted on the page).
- **F3** (`k3_bridge_f3_shimura_b24.py`, Experiment 22): the algebraic part is complete — 24 parabolic matrices, the action of B₂₄ (Artin relations ~10⁻¹⁵); the physical transition to 24 layers of a 2D material is left as an untested hypothesis.


The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the Notion pages). Output paths inside the scripts still point to `/workspace/galois_k3`; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files (in this folder)
- `bridge_f_page.md` — Notion page text

## Subfolders

- [`F1/`](F1/) — Bridge F1: Theta Series from Jacobi Identities.
- [`F2/`](F2/) — Bridge F2: Odd Sector Theta 2 and Theta 1.
- [`F3/`](F3/) — Bridge F3: KMS Lift on Shimura Varieties and K3.

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
