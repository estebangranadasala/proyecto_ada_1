"""Arbol AVL indexado por id, implementado a mano.

Responsable: Persona A (backend).

Al eliminar un nodo con dos hijos se reemplaza por el *next* (sucesor),
como en clase. Despues de insertar o eliminar se rebalancea con las
rotaciones LL, RR, LR y RL.
"""
from __future__ import annotations

from typing import Optional

from .tarea import Tarea


class NodoAVL:
    def __init__(self, tarea: Tarea):
        self.tarea = tarea
        self.izq: Optional[NodoAVL] = None
        self.der: Optional[NodoAVL] = None
        self.altura = 1


class AVL:
    def __init__(self):
        self.raiz: Optional[NodoAVL] = None
        self.tamano = 0

    def __len__(self) -> int:
        return self.tamano

    def insertar(self, tarea: Tarea) -> None:
        """Inserta por tarea.id y rebalancea. Error si el id ya existe. O(log n)."""
        raise NotImplementedError

    def buscar(self, id: int) -> Optional[Tarea]:
        """O(log n)."""
        raise NotImplementedError

    def eliminar(self, id: int) -> Optional[Tarea]:
        """Elimina usando el next y rebalancea. O(log n)."""
        raise NotImplementedError

    def altura(self) -> int:
        return self.raiz.altura if self.raiz else 0

    def inorden(self) -> list[Tarea]:
        """Tareas ordenadas por id. O(n)."""
        raise NotImplementedError
