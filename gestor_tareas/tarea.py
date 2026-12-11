"""Modelo de una tarea y su clave de prioridad."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from itertools import count

PRIORIDADES = {"alta": 3, "media": 2, "baja": 1}
_orden_llegada = count()


@dataclass
class Tarea:
    id: int
    descripcion: str
    prioridad: str          # "alta" | "media" | "baja"
    vencimiento: date
    llegada: int = field(default_factory=lambda: next(_orden_llegada), compare=False)

    def __post_init__(self):
        if self.prioridad not in PRIORIDADES:
            raise ValueError(f"Prioridad invalida: {self.prioridad}")

    def clave(self) -> tuple:
        """Mayor clave = mas urgente.

        1) prioridad alta > media > baja
        2) si empatan, gana la fecha de vencimiento mas cercana
        3) si siguen empatadas, gana la que llego primero
        """
        return (PRIORIDADES[self.prioridad], -self.vencimiento.toordinal(), -self.llegada)
