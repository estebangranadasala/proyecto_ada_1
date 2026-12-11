"""GestorFalso: mismos metodos que GestorTareas, pero con una lista normal.

Sirve para que la GUI avance mientras el backend real se termina.
Cuando GestorTareas este listo, en gui/app.py se cambia el import.
"""
from __future__ import annotations

from typing import Optional

from .tarea import Tarea


class GestorFalso:
    def __init__(self):
        self._tareas: list[Tarea] = []

    def agregar(self, tarea: Tarea) -> None:
        if self.buscar(tarea.id):
            raise ValueError(f"Ya existe una tarea con id {tarea.id}")
        self._tareas.append(tarea)

    def buscar(self, id: int) -> Optional[Tarea]:
        return next((t for t in self._tareas if t.id == id), None)

    def ver_siguiente(self) -> Optional[Tarea]:
        orden = self.pendientes_en_orden()
        return orden[0] if orden else None

    def atender_siguiente(self) -> Optional[Tarea]:
        t = self.ver_siguiente()
        if t:
            self._tareas.remove(t)
        return t

    def completar(self, id: int) -> Optional[Tarea]:
        t = self.buscar(id)
        if t:
            self._tareas.remove(t)
        return t

    def actualizar_prioridad(self, id: int, nueva: str) -> None:
        t = self.buscar(id)
        if t:
            t.prioridad = nueva

    def pendientes_en_orden(self) -> list[Tarea]:
        return sorted(self._tareas, key=lambda t: t.clave(), reverse=True)

    def heap_como_lista(self) -> list[Tarea]:
        return self.pendientes_en_orden()

    def avl_raiz(self):
        return None
