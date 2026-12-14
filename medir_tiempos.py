from __future__ import annotations
import time
from datos import generar_catalogo
from seleccion import seleccion_branch_and_bound, seleccion_dp, seleccion_voraz
from orden import orden_backtracking_exacto, orden_branch_and_bound, orden_voraz_bpm


def benchmark_seleccion() -> None:
    print("=== BENCHMARK SELECCIÓN (DP vs Branch & Bound vs Voraz) ===")
    for n in (10, 16, 22):
        temas = generar_catalogo(n, semilla=42)
        cap = int(sum(t.duracion_s for t in temas) * 0.45)

        t0 = time.perf_counter()
        rv = seleccion_voraz(temas, cap)
        tv = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        rb = seleccion_branch_and_bound(temas, cap)
        tb = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        rd = seleccion_dp(temas, cap)
        td = (time.perf_counter() - t0) * 1000

        print(
            f"n={n:2d} cap={cap:4d} | "
            f"Voraz hype={rv.hype_total:4d} ({tv:6.2f} ms) | "
            f"BnB hype={rb.hype_total:4d} nodos={rb.estados_explorados:6d} ({tb:6.2f} ms) | "
            f"DP hype={rd.hype_total:4d} ({td:6.2f} ms)"
        )


def benchmark_orden() -> None:
    print("\n=== BENCHMARK ORDENACIÓN (Voraz vs Backtracking vs Branch & Bound) ===")
    for n in (6, 7, 8):
        temas = generar_catalogo(n, semilla=99)

        t0 = time.perf_counter()
        rv = orden_voraz_bpm(temas)
        tv = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        rbt = orden_backtracking_exacto(temas)
        tbt = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        rb = orden_branch_and_bound(temas)
        tb = (time.perf_counter() - t0) * 1000

        print(
            f"n={n} | "
            f"Voraz coste={rv.coste_transicion:3d} ({tv:6.2f} ms) | "
            f"BT coste={rbt.coste_transicion:3d} nodos={rbt.nodos_abiertos:7d} ({tbt:6.2f} ms) | "
            f"BnB coste={rb.coste_transicion:3d} nodos={rb.nodos_abiertos:7d} ({tb:6.2f} ms)"
        )


if __name__ == "__main__":
    benchmark_seleccion()
    benchmark_orden()