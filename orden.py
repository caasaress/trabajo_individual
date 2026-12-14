from __future__ import annotations
from dataclasses import dataclass
from datos import Tema


@dataclass
class ResultadoOrden:
    algoritmo: str
    orden: list[Tema]
    coste_transicion: int
    nodos_abiertos: int


def coste_total_orden(orden: list[Tema]) -> int:
    if len(orden) <= 1:
        return 0
    return sum(abs(orden[i].bpm - orden[i + 1].bpm) for i in range(len(orden) - 1))


def orden_voraz_bpm(temas: list[Tema]) -> ResultadoOrden:
    if len(temas) <= 1:
        return ResultadoOrden("voraz_bpm", list(temas), 0, len(temas))

    restantes = temas[1:]
    orden = [temas[0]]
    nodos = 1

    while restantes:
        actual = orden[-1]
        siguiente = min(restantes, key=lambda t: abs(t.bpm - actual.bpm))
        orden.append(siguiente)
        restantes.remove(siguiente)
        nodos += 1

    return ResultadoOrden("voraz_bpm", orden, coste_total_orden(orden), nodos)


def orden_backtracking_exacto(temas: list[Tema]) -> ResultadoOrden:
    n = len(temas)
    if n <= 1:
        return ResultadoOrden("backtracking", list(temas), 0, 1)

    mejor_coste = float("inf")
    mejor_orden: list[int] = []
    usados = [False] * n
    actual: list[int] = [0]
    usados[0] = True
    nodos = 0

    def dfs(coste_act: int) -> None:
        nonlocal mejor_coste, mejor_orden, nodos
        nodos += 1
        if len(actual) == n:
            if coste_act < mejor_coste:
                mejor_coste = coste_act
                mejor_orden = actual.copy()
            return

        ultimo = actual[-1]
        for i in range(1, n):
            if not usados[i]:
                paso = abs(temas[ultimo].bpm - temas[i].bpm)
                usados[i] = True
                actual.append(i)
                dfs(coste_act + paso)
                actual.pop()
                usados[i] = False

    dfs(0)
    orden = [temas[i] for i in mejor_orden]
    return ResultadoOrden("backtracking", orden, int(mejor_coste), nodos)


def orden_branch_and_bound(temas: list[Tema]) -> ResultadoOrden:
    n = len(temas)
    if n <= 1:
        return ResultadoOrden("bnb_orden", list(temas), 0, 1)

    min_salida = []
    for i in range(n):
        distancias = [abs(temas[i].bpm - temas[j].bpm) for j in range(n) if i != j]
        min_salida.append(min(distancias) if distancias else 0)

    mejor_coste = float("inf")
    mejor_orden: list[int] = []
    usados = [False] * n
    actual: list[int] = [0]
    usados[0] = True
    nodos = 0

    def cota_inferior(ultimo: int, coste_act: int) -> int:
        pendientes = [i for i in range(1, n) if not usados[i]]
        if not pendientes:
            return coste_act
        salida_actual = min(abs(temas[ultimo].bpm - temas[j].bpm) for j in pendientes)
        extra = sum(sorted(min_salida[i] for i in pendientes)[:-1])
        return coste_act + salida_actual + extra

    def dfs(coste_act: int) -> None:
        nonlocal mejor_coste, mejor_orden, nodos
        nodos += 1
        if len(actual) == n:
            if coste_act < mejor_coste:
                mejor_coste = coste_act
                mejor_orden = actual.copy()
            return

        ultimo = actual[-1]
        candidatos = sorted(
            (i for i in range(1, n) if not usados[i]),
            key=lambda i: abs(temas[ultimo].bpm - temas[i].bpm),
        )
        for i in candidatos:
            nuevo_coste = coste_act + abs(temas[ultimo].bpm - temas[i].bpm)
            if cota_inferior(i, nuevo_coste) >= mejor_coste:
                continue
            usados[i] = True
            actual.append(i)
            dfs(nuevo_coste)
            actual.pop()
            usados[i] = False

    dfs(0)
    orden = [temas[i] for i in mejor_orden]
    return ResultadoOrden("bnb_orden", orden, int(mejor_coste), nodos)