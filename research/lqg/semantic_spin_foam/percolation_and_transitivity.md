# Percolation and transitivity of monodromy

*Extracted verbatim from [`bubble_counter.md`](../../perfectoid_spaces/casson_handles/bubble_counter.md), the sections “Erdős–Rényi and transitivity of monodromy” and “Percolation and transitivity” of the Notion `[002] research` page “Bubble counter” (`40090e85`). The source note keeps cross-links here.*

## Erdős–Rényi and transitivity of monodromy

A covering of P¹ of degree d with simple branching, b branch points, a transposition above each. Graph: d vertices (sheets), b edges (transpositions). Transitivity of monodromy ⇔ connectedness of the graph ⇔ the covering is connected; then the monodromy group is all of S(d).
This is the Erdős–Rényi multigraph process: a giant component at b ≈ d/2; full connectivity at b ≈ (d/2)(log d + c).
By Riemann–Hurwitz, a connected covering needs at least b = 2d − 2 (genus 0), whereas random transpositions connect the covering only at genus \~ (d/4)·log d — randomness is spent on the genus.
Schramm: a giant cycle in a product of random transpositions appears after approximately d/2 steps (`arXiv:math/0404356`).

## Percolation and transitivity

Loss of transitivity of the monodromy of a covering with simple branching is literally a question of connectedness of the transposition graph (d vertices = sheets, b edges = transpositions): the covering falls apart into components exactly when the graph loses connectedness. This is the same picture as bond percolation: bonds are destroyed at random, and a giant component appears at a critical density. For random transpositions the thresholds are known from Erdős–Rényi: a giant component at b ≈ d/2, full connectivity at b ≈ (d/2)(log d + c).
The closest known result to “larger, but more fragile” is the incipient infinite cluster at the critical density p\_c: it is fractal, held together by Casson handles, and the removal of a single such handle breaks it (Kesten 1986; Hara–Slade, `arXiv:math-ph/9805023`). No work directly calls the monodromy-transitivity transition “percolation”; no connection of percolation with the Hitchin fibration or spectral coverings has been found. Google Scholar was not checked; an omission is possible.
