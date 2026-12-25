# Chiral Bobber: Zhao–Yan–Dong (2026)

*Translated from `[003] bobber` (`3fd90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

## Summary and Relevance to the Authors’ Framework

The paper is real and posted on arXiv: **“Phase-Factor-Controlled Interaction and Bonding between a Chiral Bobber and a Skyrmion String in the Conical Phase”**, Haijun Zhao, Tingting Yan, and Shuai Dong (Southeast University, Nanjing, July 2026).

Key points for the authors’ picture:

- A **chiral bobber** is a truncated segment of a skyrmion string anchored at one surface of the film and terminating at a **Bloch point** inside the bulk. The shortest stable bobber has a length of roughly half a helical period ($L_D / 2$). The authors of the paper themselves describe it as a natural intermediate state during the nucleation and annihilation of skyrmion strings. In the authors’ terminology, the bobber corresponds literally to the **elbow**: the place where the string terminates and turns back.
- Its interaction with a skyrmion string is controlled by the phase factor $\phi_0$ — the in-plane direction of the conical magnetization at the reference surface. $\phi_0$ changes both the strength and the character of the interaction: repulsion, attraction, and bonding through a bridge of distortions. This cannot be reduced to a pairwise central potential — the phase is not a decorative detail, but a control parameter.
- **Honest scope caveat:** the word *monodromy* does not appear in the paper, and there are zero Majorana modes and zero non-Abelian statistics. It is purely classical micromagnetics. Connecting the chiral bobber to the authors’ construction is therefore a bridge that has to be built, not a pre-existing result in the paper.

## Bibliographic Details

- **Title:** *Phase-Factor-Controlled Interaction and Bonding between a Chiral Bobber and a Skyrmion String in the Conical Phase*
- **Authors:** Haijun Zhao, Tingting Yan, Shuai Dong (Southeast University, Nanjing)
- **Preprint:** [arXiv:2607.04266](https://arxiv.org/abs/2607.04266) (`cond-mat.mes-hall`), submitted 5 July 2026, 15:26 Tallinn time (UTC+3)
- **DOI:** [10.48550/arXiv.2607.04266](https://doi.org/10.48550/arXiv.2607.04266) (automatic arXiv DOI; preprint, not a journal publication)

## Detailed Breakdown

1. **Chiral bobber:** A truncated piece of a skyrmion string anchored at one surface of the film and terminating at a Bloch point in the interior. The shortest stable bobber has length $\approx L_D / 2$ (half a helical period). The paper’s authors call it a natural intermediate state in the creation and annihilation of skyrmion strings.
2. **Interaction and bonding with a skyrmion string:** 3D micromagnetic simulations with bulk DMI (without dipole–dipole interactions). The bobber and the string are held at a fixed separation $R$ while the rest of the configuration relaxes, producing an energy map $\Delta E(R, \phi_0)$. Three regimes emerge:
   - *monotonic* (repulsion, sometimes nearly force-free),
   - *non-monotonic* (repulsion → attraction → repulsion), and
   - *bonding / reconstructive* (an abrupt jump onto a lower-energy branch).
   Bonding occurs when the non-axisymmetric outer distortion sheaths around both objects merge into a bridge, rather than through direct attraction of the cores themselves. Scanning inward and outward exhibits hysteresis: the bound and unbound states coexist.
3. **Phase factor ($\phi_0$):** $\phi_0$ is the in-plane direction of the conical magnetization at the reference surface, measured relative to the line connecting the bobber and the string. Because $\phi_0$ controls both the strength and the type of interaction, the interaction cannot be reduced to a pairwise potential depending only on distance. A stronger applied magnetic field weakens the angular dependence without eliminating it (checked at $H = 0.45, 0.55, 0.60\,H_D$). A bobber on the opposite surface obeys the mapping $\phi_0 \to 180^\circ - \phi_0$; reversing the sign of $D$ simply shifts $\phi_0$ by $180^\circ$.
4. **Monodromy / phase / topology:** The word “monodromy” does not appear in the paper. “Phase” throughout refers to the phase of the conical background ($\phi_0$), not a geometric or topological phase of the bobber. “Topological” is used only in a general sense. Termination at a Bloch point is noted, but no topological invariant of the bobber is analyzed.
5. **Majorana modes / non-Abelian statistics:** Completely absent. A full-text search for “Majorana”, “non-Abelian”, “monodromy”, and “braid” returned zero matches. The paper is purely classical micromagnetics.

## Cross-References

- [`./07_chiral_bobber_bloch_point_sheath.md`](./07_chiral_bobber_bloch_point_sheath.md) — chiral bobber as geometric prototype of the elbow, Bloch point, and distortion sheath.
- [`../skyrmions_and_fractional_angles.md`](../skyrmions_and_fractional_angles.md) — $\phi_0$ phase control and the $180^\circ$ shift prediction.
- [`../README.md`](../README.md) — `skyrmionic_string_theory/` overview.
- [`../../../../bridges/G/GG/README.md`](../../../../bridges/G/GG/README.md) — 3D chiral bobber bridge experiments (`GG` / `GGX`).
