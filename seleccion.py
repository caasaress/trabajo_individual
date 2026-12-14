from __future__ import annotations
from dataclasses import dataclass
import heapq
from datos import Tema


@dataclass
class ResultadoSeleccion:
    algoritmo: str
    elegidos: list[Tema]
    hype_total: int
    duracion_total: int
    estados_explorados: int = 0


def seleccion_voraz(temas: list[Tema], capacidad_s: int) -> ResultadoSeleccion:
    ordenados = sorted(temas, key=lambda t: t.hype / max(1, t.duracion_s), reverse=True)
    elegidos: list[Tema] = []
    dur = 0
    hype = 0
    for t in ordenados:
        if dur + t.duracion_s <= capacidad_s:
            elegidos.append(t)
            dur += t.duracion_s
            hype += t.hype
    return ResultadoSeleccion("voraz_ratio", elegidos, hype, dur, estados_explorados=len(temas))


def seleccion_dp(temas: list[Tema], capacidad_s: int) -> ResultadoSeleccion:
    n = len(temas)
    dp = [[0] * (capacidad_s + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        t = temas[i - 1]
        for w in range(capacidad_s + 1):
            mejor = dp[i - 1][w]
            if t.duracion_s <= w:
                cand = dp[i - 1][w - t.duracion_s] + t.hype
                if cand > mejor:
                    mejor = cand
            dp[i][w] = mejor


    elegidos: list[Tema] = []
    w = capacidad_s
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            t = temas[i - 1]
            elegidos.append(t)
            w -= t.duracion_s
    elegidos.reverse()

    dur_total = sum(t.duracion_s for t in elegidos)
    return ResultadoSeleccion(
        "dp_mochila_01",
        elegidos,
        dp[n][capacidad_s],
        dur_total,
        estados_explorados=n * (capacidad_s + 1),
    )


def _cota_fraccionaria(idx: int, peso: int, valor: int, ordenados: list[Tema], cap: int) -> float:
    if peso > cap:
        return 0.0
    cota = float(valor)
    peso_act = peso
    i = idx
    n = len(ordenados)
    while i < n and peso_act + ordenados[i].duracion_s <= cap:
        peso_act += ordenados[i].duracion_s
        cota += ordenados[i].hype
        i += 1
    if i < n:
        restante = cap - peso_act
        cota += restante * (ordenados[i].hype / max(1, ordenados[i].duracion_s))
    return cota


def seleccion_branch_and_bound(temas: list[Tema], capacidad_s: int) -> ResultadoSeleccion:
    ordenados = sorted(temas, key=lambda t: t.hype / max(1, t.duracion_s), reverse=True)
    n = len(ordenados)

    mejor_valor = 0
    mejor_mask: list[int] = []
    explorados = 0

    cota_raiz = _cota_fraccionaria(0, 0, 0, ordenados, capacidad_s)
    cola: list[tuple[float, int, int, int, tuple[int, ...]]] = [
        (-cota_raiz, 0, 0, 0, ())
    ]

    while cola:
        neg_cota, nivel, peso, valor, mask = heapq.heappop(cola)
        cota = -neg_cota
        explorados += 1

        if cota <= mejor_valor or nivel == n:
            continue

        tema = ordenados[nivel]


        nuevo_peso = peso + tema.duracion_s
        if nuevo_peso <= capacidad_s:
            nuevo_valor = valor + tema.hype
            nueva_mask = mask + (1,)
            if nuevo_valor > mejor_valor:
                mejor_valor = nuevo_valor
                mejor_mask = list(nueva_mask) + [0] * (n - (nivel + 1))
            cota_inc = _cota_fraccionaria(nivel + 1, nuevo_peso, nuevo_valor, ordenados, capacidad_s)
            if cota_inc > mejor_valor:
                heapq.heappush(cola, (-cota_inc, nivel + 1, nuevo_peso, nuevo_valor, nueva_mask))

        mask_exc = mask + (0,)
        cota_exc = _cota_fraccionaria(nivel + 1, peso, valor, ordenados, capacidad_s)
        if cota_exc > mejor_valor:
            heapq.heappush(cola, (-cota_exc, nivel + 1, peso, valor, mask_exc))

    elegidos = [ordenados[i] for i, bit in enumerate(mejor_mask) if bit == 1]
    dur_total = sum(t.duracion_s for t in elegidos)
    return ResultadoSeleccion("branch_and_bound", elegidos, mejor_valor, dur_total, explorados)