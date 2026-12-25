# zero_to_A — Pre-Bridge 0, Transition to Bridge A

Chain: **root_to_zero → zero_to_A → bridges (A–J)**. This folder is the second step of the foundation pipeline. It follows [`../root_to_zero/`](../root_to_zero/README.md) (Root for Bridges, `[043]`, and Pre-Root, `[042]`) and leads on to [`../A/`](../A/README.md) (Bridge A) and the bridge folders `A`–`J`. It holds the Pre-Bridge 0 page on the fractional quantum Hall modular representation and K3 monodromy, together with its script. The page was migrated from the Notion page `[041]`. It is in English, with clean Unicode math (no LaTeX).

## Files

| File | Source (private `Notion` archive) | Description |
| --- | --- | --- |
| [`fqh_modular_monodromy.md`](./fqh_modular_monodromy.md) | `[041]` Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy (`43e90e85`) | Experiment 6B: the 4-dimensional modular `SL(2, ℤ)` representation of `U(1)₄` (bosonic Laughlin `ν = 1/4`) versus the K3 24-fiber monodromy `(U T⁻¹)¹²`, the `c = 1` framing anomaly, the Hurwitz braid move, and the match to the Experiment 5 theta series. |
| [`k3_fqh_modular_monodromy.py`](./k3_fqh_modular_monodromy.py) | full script of Experiment 6B | Full script linked from the page. |

## Related

- [`../root_to_zero/root_for_bridges.md`](../root_to_zero/root_for_bridges.md) — `[043]` Root for Bridges: Flat Bands and Fractional Hall States via KMS.
- [`../root_to_zero/pre_root_hofstadter_kms.md`](../root_to_zero/pre_root_hofstadter_kms.md) — `[042]` Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison.
- [`../A/`](../A/README.md) — Bridge A: Borcherds Products and Kudla-Millson Theta on K3 ([`bridge_a_page.md`](../A/bridge_a_page.md)).
- [bridges/TABLE_OF_CONTENTS.md](../TABLE_OF_CONTENTS.md)
