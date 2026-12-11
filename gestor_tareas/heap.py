"""Monticulo binario de maximos (MaxHeap) implementado a mano.

El monticulo se guarda en un arreglo `datos`. Como Python indexa desde 0,
los hijos de la posicion i estan en 2i+1 y 2i+2, y su padre en (i-1)//2
(en clase, indexando desde 1, son 2i, 2i+1 y i//2: es la misma idea).

Ademas se guarda `posicion`: un diccionario id -> indice en el arreglo.
Asi se puede encontrar y eliminar CUALQUIER tarea en O(log n) sin
recorrer el arreglo (necesario para "completar" una tarea).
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

    def __contains__(self, id: int) -> bool:
        return id in self.posicion

    # ---------- operaciones publicas ----------

    def insertar(self, tarea: Tarea) -> None:
        """Agrega la tarea al final y la sube hasta su lugar (sift-up). O(log n)."""
        if tarea.id in self.posicion:
            raise ValueError(f"Ya existe una tarea con id {tarea.id}")
        self.datos.append(tarea)
        self.posicion[tarea.id] = len(self.datos) - 1
        self._subir(len(self.datos) - 1)

    def ver_maximo(self) -> Optional[Tarea]:
        """Devuelve la tarea mas prioritaria sin sacarla. O(1)."""
        return self.datos[0] if self.datos else None

    def extraer_maximo(self) -> Optional[Tarea]:
        """Saca la raiz, pone la ultima arriba y la baja (sift-down). O(log n)."""
        if not self.datos:
            return None
        return self.eliminar(self.datos[0].id)

    def eliminar(self, id: int) -> Optional[Tarea]:
        """Saca la tarea con ese id, este donde este. O(log n)."""
        i = self.posicion.get(id)
        if i is None:
            return None
        ultima = len(self.datos) - 1
        self._intercambiar(i, ultima)
        tarea = self.datos.pop()
        del self.posicion[tarea.id]
        if i < len(self.datos):
            movida = self.datos[i]
            self._subir(i)
            self._bajar(self.posicion[movida.id])
        return tarea

    def actualizar(self, id: int) -> None:
        """Recoloca una tarea cuya prioridad cambio (puede subir o bajar). O(log n)."""
        i = self.posicion.get(id)
        if i is None:
            raise KeyError(f"No existe una tarea con id {id}")
        self._subir(i)
        self._bajar(self.posicion[id])

    def es_valido(self) -> bool:
        """Verifica la propiedad del monticulo y el mapa de posiciones (para pruebas)."""
        n = len(self.datos)
        for i in range(n):
            for h in (2 * i + 1, 2 * i + 2):
                if h < n and self._mayor(h, i):
                    return False
            if self.posicion.get(self.datos[i].id) != i:
                return False
        return len(self.posicion) == n

    # ---------- auxiliares ----------

    def _mayor(self, i: int, j: int) -> bool:
        return self.datos[i].clave() > self.datos[j].clave()

    def _intercambiar(self, i: int, j: int) -> None:
        self.datos[i], self.datos[j] = self.datos[j], self.datos[i]
        self.posicion[self.datos[i].id] = i
        self.posicion[self.datos[j].id] = j

    def _subir(self, i: int) -> None:
        while i > 0:
            padre = (i - 1) // 2
            if self._mayor(i, padre):
                self._intercambiar(i, padre)
                i = padre
            else:
                break

    def _bajar(self, i: int) -> None:
        n = len(self.datos)
        while True:
            izq, der, mayor = 2 * i + 1, 2 * i + 2, i
            if izq < n and self._mayor(izq, mayor):
                mayor = izq
            if der < n and self._mayor(der, mayor):
                mayor = der
            if mayor == i:
                break
            self._intercambiar(i, mayor)
            i = mayor
