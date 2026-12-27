"""Lightweight smoke tests verifying all pinned scientific packages in environment-default."""

from __future__ import annotations

from pathlib import Path

import pytest


def test_numpy_openblas_linalg() -> None:
    import numpy as np

    mat = np.array([[2.0, 1.0 - 1.0j], [1.0 + 1.0j, 3.0]], dtype=np.complex128)
    evals, evecs = np.linalg.eigh(mat)
    reconstructed = evecs @ np.diag(evals) @ evecs.conj().T
    assert np.allclose(reconstructed, mat, atol=1e-12)
    assert np.allclose(evals, [1.0, 4.0], atol=1e-12)


def test_scipy_sparse_and_special() -> None:
    import numpy as np
    from scipy import sparse, special
    from scipy.sparse.linalg import eigsh

    n = 12
    diag = np.full(n, 2.0)
    off = np.full(n - 1, -1.0)
    laplacian = sparse.diags([off, diag, off], offsets=[-1, 0, 1], format="csc")
    evals, _ = eigsh(laplacian, k=1, which="SM")
    expected_min = 2.0 * (1.0 - np.cos(np.pi / (n + 1)))
    assert abs(float(evals[0]) - expected_min) < 1e-10
    assert abs(float(special.gamma(0.5)) - np.sqrt(np.pi)) < 1e-12


def test_mpmath_gmpy2_high_precision() -> None:
    import gmpy2
    import mpmath

    assert mpmath.libmp.BACKEND == "gmpy"
    assert gmpy2.mp_version()
    assert gmpy2.mpfr_version()
    assert gmpy2.mpc_version()

    with mpmath.workdps(60):
        lhs = mpmath.exp(mpmath.j * mpmath.pi) + 1
        assert abs(lhs) < mpmath.mpf("1e-55")


def test_sympy_symbolic_calculus() -> None:
    import sympy as sp

    x = sp.Symbol("x")
    factored = sp.factor(x**4 - 1)
    assert factored == (x - 1) * (x + 1) * (x**2 + 1)
    assert sp.diff(sp.sin(x) ** 2, x) == 2 * sp.sin(x) * sp.cos(x)
    assert sp.integrate(x**3, (x, 0, 2)) == 4


def test_matplotlib_and_pillow_png_render(tmp_path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image

    out_png = tmp_path / "smoke_plot.png"
    fig, ax = plt.subplots(figsize=(2, 2), dpi=50)
    ax.plot([0, 1, 2], [0, 1, 0])
    fig.savefig(out_png)
    plt.close(fig)

    assert out_png.exists() and out_png.stat().st_size > 0
    with Image.open(out_png) as img:
        assert img.format == "PNG"
        assert img.size == (100, 100)


def test_pandas_dataframe_ops(tmp_path: Path) -> None:
    import pandas as pd

    df = pd.DataFrame({"sector": ["A", "A", "B"], "value": [1.5, 2.5, 4.0]})
    grouped = df.groupby("sector")["value"].sum()
    assert float(grouped["A"]) == 4.0
    assert float(grouped["B"]) == 4.0

    csv_path = tmp_path / "smoke.csv"
    df.to_csv(csv_path, index=False)
    reloaded = pd.read_csv(csv_path)
    assert list(reloaded.columns) == ["sector", "value"]
    assert len(reloaded) == 3


def test_networkx_graph_topology() -> None:
    import networkx as nx

    graph = nx.cycle_graph(6)
    assert nx.is_connected(graph)
    assert nx.shortest_path_length(graph, source=0, target=3) == 3
    # Euler characteristic V - E = 0 for a single cycle
    assert graph.number_of_nodes() - graph.number_of_edges() == 0


def test_numba_jit_compilation() -> None:
    import numba
    import numpy as np

    @numba.njit
    def sum_squares(arr: np.ndarray) -> float:
        total = 0.0
        for val in arr:
            total += val * val
        return total

    data = np.array([1.0, 2.0, 3.0, 4.0], dtype=np.float64)
    assert sum_squares(data) == 30.0


def test_cython_compiler_transpiles_pyx(tmp_path: Path) -> None:
    from Cython.Compiler import Main as cython_main

    pyx_path = tmp_path / "smoke_cy.pyx"
    c_path = tmp_path / "smoke_cy.c"
    pyx_path.write_text("cpdef int add_one(int x):\n    return x + 1\n", encoding="utf-8")

    options = cython_main.CompilationOptions(output_file=str(c_path), language_level=3)
    result = cython_main.compile_single(str(pyx_path), options, full_module_name="smoke_cy")
    assert result.num_errors == 0
    assert c_path.exists() and c_path.stat().st_size > 0


def test_sage_core_algebra_and_sl2z() -> None:
    from sage.all import Matrix, ZZ, factor

    assert list(factor(2026)) == [(2, 1), (1013, 1)]

    identity = Matrix(ZZ, [[1, 0], [0, 1]])
    s_mat = Matrix(ZZ, [[0, -1], [1, 0]])
    t_mat = Matrix(ZZ, [[1, 1], [0, 1]])
    assert s_mat**2 == -identity
    assert (s_mat * t_mat) ** 3 == -identity


def test_sage_modular_eta_smoke() -> None:
    from sage.all import Gamma0, ModularForms, PowerSeriesRing, ZZ
    from sage.modular.etaproducts import qexp_eta

    ring = PowerSeriesRing(ZZ, "q")
    eta_series = qexp_eta(ring, 10)
    # Euler pentagonal numbers: 1 - q - q^2 + q^5 + q^7 + O(q^10)
    expected = {0: 1, 1: -1, 2: -1, 3: 0, 4: 0, 5: 1, 6: 0, 7: 1, 8: 0, 9: 0}
    for deg, coeff in expected.items():
        assert int(eta_series[deg]) == coeff
    assert int(ModularForms(Gamma0(2), 2).dimension()) == 1
