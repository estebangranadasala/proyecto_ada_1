"""Monticulo binario de maximos (MaxHeap) implementado a mano.

Responsable: Persona A (backend).

Idea: arreglo `self.datos` donde los hijos de la posicion i son 2i+1 y 2i+2
(indices desde 0). Ademas `self.posicion` guarda id -> indice, para poder
eliminar cualquier tarea en O(log n) sin recorrer el arreglo.
"""
from __future__ import annotations

from typing import Optional

from .tarea import Tarea


class MaxHeap:
    def __init__(self):
        self.datos: list[Tarea] = []
        self.posicion: dict[int, int] = {}

    def __len__(self) -> int:
        return len(self.datos)

    def insertar(self, tarea: Tarea) -> None:
        """Agrega al final y sube (sift-up). O(log n)."""
        raise NotImplementedError

    def ver_maximo(self) -> Optional[Tarea]:
        """Devuelve la raiz sin sacarla. O(1)."""
        raise NotImplementedError

    def extraer_maximo(self) -> Optional[Tarea]:
        """Saca la raiz, pone la ultima arriba y baja (sift-down). O(log n)."""
        raise NotImplementedError

    def eliminar(self, id: int) -> Optional[Tarea]:
        """Saca la tarea con ese id usando `self.posicion`. O(log n)."""
        raise NotImplementedError

    def actualizar(self, id: int) -> None:
        """Recoloca una tarea cuya prioridad cambio (sube o baja). O(log n)."""
        raise NotImplementedError
