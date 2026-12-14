from __future__ import annotations
import argparse
from datos import CATALOGO_BASE, generar_catalogo
from orden import orden_branch_and_bound, orden_voraz_bpm
from seleccion import seleccion_branch_and_bound, seleccion_dp, seleccion_voraz


def main() -> None:
    parser = argparse.ArgumentParser(description="SetlistOpt — Optimizador de setlist (EDA II)")
    parser.add_argument("--capacidad", type=int, default=720, help="Duración máxima en segundos")
    parser.add_argument("--n-orden", type=int, default=6, help="Número de temas a ordenar con BnB")
    parser.add_argument("--sintetico", type=int, default=0, help="Usa catálogo sintético de tamaño N")
    args = parser.parse_args()

    temas = generar_catalogo(args.sintetico) if args.sintetico > 0 else CATALOGO_BASE

    rv = seleccion_voraz(temas, args.capacidad)
    rd = seleccion_dp(temas, args.capacidad)
    rb = seleccion_branch_and_bound(temas, args.capacidad)

    print(f"Capacidad: {args.capacidad}s | Catálogo: {len(temas)} temas")
    print(f"- Voraz:  hype={rv.hype_total}, dur={rv.duracion_total}s")
    print(f"- DP 0/1: hype={rd.hype_total}, dur={rd.duracion_total}s")
    print(f"- BnB 0/1: hype={rb.hype_total}, dur={rb.duracion_total}s, estados={rb.estados_explorados}")

    base_orden = rb.elegidos if len(rb.elegidos) >= 2 else temas
    sub = base_orden[: max(0, args.n_orden)]
    if len(sub) >= 2:
        ov = orden_voraz_bpm(sub)
        ob = orden_branch_and_bound(sub)
        print(f"\nOrdenación ({len(sub)} temas):")
        print(f"- Voraz BPM: coste={ov.coste_transicion} -> {[t.id for t in ov.orden]}")
        print(f"- BnB BPM:   coste={ob.coste_transicion} (nodos={ob.nodos_abiertos}) -> {[t.id for t in ob.orden]}")


if __name__ == "__main__":
    main()