"""GestorTareas: une el MaxHeap y el AVL.

Este es el CONTRATO entre backend y GUI. La GUI solo usa estos metodos;
nunca toca el heap ni el AVL directamente. No cambiar los nombres sin
avisar al companero.
"""
from __future__ import annotations

from typing import Optional

from .avl import AVL
from .heap import MaxHeap
from .tarea import Tarea


class GestorTareas:
    def __init__(self):
        self.heap = MaxHeap()
        self.avl = AVL()

    def agregar(self, tarea: Tarea) -> None:
        """Inserta en el heap y en el AVL. ValueError si el id ya existe."""
        raise NotImplementedError

    def buscar(self, id: int) -> Optional[Tarea]:
        """Busca en el AVL. O(log n)."""
        raise NotImplementedError

    def ver_siguiente(self) -> Optional[Tarea]:
        """Tarea mas prioritaria sin sacarla. O(1)."""
        raise NotImplementedError

    def atender_siguiente(self) -> Optional[Tarea]:
        """Extrae la mas prioritaria del heap y la borra del AVL. O(log n)."""
        raise NotImplementedError

    def completar(self, id: int) -> Optional[Tarea]:
        """Borra la tarea del heap y del AVL. O(log n)."""
        raise NotImplementedError

    def actualizar_prioridad(self, id: int, nueva: str) -> None:
        """Cambia la prioridad y recoloca la tarea en el heap. O(log n)."""
        raise NotImplementedError

    def pendientes_en_orden(self) -> list[Tarea]:
        """Lista de pendientes de mas a menos prioritaria (para la tabla)."""
        raise NotImplementedError

    def heap_como_lista(self) -> list[Tarea]:
        """Arreglo interno del heap (para dibujarlo)."""
        return list(self.heap.datos)

    def avl_raiz(self):
        """Raiz del AVL (para dibujarlo)."""
        return self.avl.raiz
