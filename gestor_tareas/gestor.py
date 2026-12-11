"""GestorTareas: une el MaxHeap y el AVL.

Este es el CONTRATO entre backend y GUI. La GUI solo usa estos metodos;
nunca toca el heap ni el AVL directamente.

Las dos estructuras guardan el MISMO objeto Tarea (no copias), asi que
siempre estan sincronizadas.
"""
from __future__ import annotations

from typing import Optional

from .avl import AVL
from .heap import MaxHeap
from .tarea import PRIORIDADES, Tarea


class GestorTareas:
    def __init__(self):
        self.heap = MaxHeap()
        self.avl = AVL()

    def __len__(self) -> int:
        return len(self.avl)

    def agregar(self, tarea: Tarea) -> None:
        """Inserta en el AVL y en el heap. ValueError si el id ya existe. O(log n)."""
        if self.avl.buscar(tarea.id) is not None:
            raise ValueError(f"Ya existe una tarea con id {tarea.id}")
        self.avl.insertar(tarea)
        self.heap.insertar(tarea)

    def buscar(self, id: int) -> Optional[Tarea]:
        """Busca por id en el AVL. O(log n)."""
        return self.avl.buscar(id)

    def ver_siguiente(self) -> Optional[Tarea]:
        """Tarea mas prioritaria sin sacarla. O(1)."""
        return self.heap.ver_maximo()

    def atender_siguiente(self) -> Optional[Tarea]:
        """Extrae la mas prioritaria del heap y la borra del AVL. O(log n)."""
        tarea = self.heap.extraer_maximo()
        if tarea is not None:
            self.avl.eliminar(tarea.id)
        return tarea

    def completar(self, id: int) -> Optional[Tarea]:
        """Marca como completada: borra la tarea del heap y del AVL. O(log n)."""
        tarea = self.avl.eliminar(id)
        if tarea is not None:
            self.heap.eliminar(id)
        return tarea

    def actualizar_prioridad(self, id: int, nueva: str) -> Tarea:
        """Cambia la prioridad y recoloca la tarea en el heap. O(log n).

        KeyError si el id no existe; ValueError si la prioridad no es valida.
        """
        if nueva not in PRIORIDADES:
            raise ValueError(f"Prioridad invalida: {nueva} (use alta, media o baja)")
        tarea = self.avl.buscar(id)
        if tarea is None:
            raise KeyError(f"No existe una tarea con id {id}")
        tarea.prioridad = nueva
        self.heap.actualizar(id)
        return tarea

    def pendientes_en_orden(self) -> list[Tarea]:
        """Pendientes de mas a menos prioritaria (para la tabla). O(n log n)."""
        return sorted(self.heap.datos, key=lambda t: t.clave(), reverse=True)

    def todas_por_id(self) -> list[Tarea]:
        """Pendientes ordenadas por id (recorrido inorden del AVL). O(n)."""
        return self.avl.inorden()

    def heap_como_lista(self) -> list[Tarea]:
        """Arreglo interno del heap, en orden de posiciones (para dibujarlo)."""
        return list(self.heap.datos)

    def avl_raiz(self):
        """Raiz del AVL (NodoAVL con .tarea, .izq, .der, .altura) para dibujarlo."""
        return self.avl.raiz

    def ultimas_rotaciones(self, cuantas: int = 5) -> list[str]:
        """Ultimas rotaciones hechas por el AVL, p. ej. ["RR en 101"]."""
        return self.avl.rotaciones[-cuantas:]
