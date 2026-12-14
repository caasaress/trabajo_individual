from __future__ import annotations
from dataclasses import dataclass
import random


@dataclass(frozen=True)
class Tema:
    id: str
    titulo: str
    duracion_s: int   
    hype: int        
    bpm: int         


CATALOGO_BASE: list[Tema] = [
    Tema("T01", "Intro / Luces", 150, 72, 94),
    Tema("T02", "Perreo Clásico", 195, 88, 96),
    Tema("T03", "Costa Nocturna", 180, 84, 100),
    Tema("T04", "Subgrave", 210, 95, 102),
    Tema("T05", "Ritmo Isleño", 165, 79, 98),
    Tema("T06", "Cierre Arriba", 225, 97, 105),
    Tema("T07", "Interludio", 120, 58, 92),
    Tema("T08", "Encore", 185, 91, 104),
]


def generar_catalogo(n: int, semilla: int = 42) -> list[Tema]:
    """Genera un catálogo sintético reproducible para pruebas y benchmarks."""
    rng = random.Random(semilla)
    temas: list[Tema] = []
    for i in range(n):
        temas.append(
            Tema(
                id=f"T{i+1:03d}",
                titulo=f"Track_{i+1:03d}",
                duracion_s=rng.randint(120, 260),
                hype=rng.randint(40, 100),
                bpm=rng.randint(88, 128),
            )
        )
    return temas