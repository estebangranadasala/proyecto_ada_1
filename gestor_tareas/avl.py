"""Arbol AVL indexado por id, implementado a mano.

- Cada nodo guarda su altura; factor de balance = altura(izq) - altura(der).
- Despues de insertar o eliminar se rebalancea con LL, RR, LR o RL.
- Al eliminar se usa la regla de clase: si el nodo no tiene hijo derecho,
  sube su hijo izquierdo; si lo tiene, se reemplaza por el *next*
  (el menor del subarbol derecho).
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

    @property
    def id(self) -> int:
        return self.tarea.id


def _alt(n: Optional[NodoAVL]) -> int:
    return n.altura if n else 0


def _actualizar(n: NodoAVL) -> None:
    n.altura = 1 + max(_alt(n.izq), _alt(n.der))


def factor_balance(n: Optional[NodoAVL]) -> int:
    return _alt(n.izq) - _alt(n.der) if n else 0


class AVL:
    def __init__(self):
        self.raiz: Optional[NodoAVL] = None
        self.tamano = 0
        self.rotaciones: list[str] = []   # historial, p. ej. "LL en 29" (para mostrar en la GUI)

    def __len__(self) -> int:
        return self.tamano

    def __contains__(self, id: int) -> bool:
        return self.buscar(id) is not None

    # ---------- operaciones publicas ----------

    def insertar(self, tarea: Tarea) -> None:
        """Inserta por tarea.id y rebalancea. ValueError si el id ya existe. O(log n)."""
        self.raiz = self._insertar(self.raiz, tarea)
        self.tamano += 1

    def buscar(self, id: int) -> Optional[Tarea]:
        """Baja por el arbol comparando ids. O(log n)."""
        n = self.raiz
        while n:
            if id == n.id:
                return n.tarea
            n = n.izq if id < n.id else n.der
        return None

    def eliminar(self, id: int) -> Optional[Tarea]:
        """Elimina usando el next y rebalancea. Devuelve la tarea o None. O(log n)."""
        self._eliminada: Optional[Tarea] = None
        self.raiz = self._eliminar(self.raiz, id)
        if self._eliminada is not None:
            self.tamano -= 1
        return self._eliminada

    def altura(self) -> int:
        return _alt(self.raiz)

    def inorden(self) -> list[Tarea]:
        """Tareas ordenadas por id. O(n)."""
        res: list[Tarea] = []

        def rec(n):
            if n:
                rec(n.izq)
                res.append(n.tarea)
                rec(n.der)

        rec(self.raiz)
        return res

    def es_valido(self) -> bool:
        """Verifica orden de BST, alturas y factores de balance (para pruebas)."""
        def rec(n, lo, hi):
            if n is None:
                return True, 0
            if (lo is not None and n.id <= lo) or (hi is not None and n.id >= hi):
                return False, 0
            ok_i, h_i = rec(n.izq, lo, n.id)
            ok_d, h_d = rec(n.der, n.id, hi)
            h = 1 + max(h_i, h_d)
            return ok_i and ok_d and abs(h_i - h_d) <= 1 and n.altura == h, h

        return rec(self.raiz, None, None)[0]

    # ---------- rotaciones ----------

    def _rot_der(self, y: NodoAVL) -> NodoAVL:
        x = y.izq
        y.izq = x.der
        x.der = y
        _actualizar(y)
        _actualizar(x)
        return x

    def _rot_izq(self, x: NodoAVL) -> NodoAVL:
        y = x.der
        x.der = y.izq
        y.izq = x
        _actualizar(x)
        _actualizar(y)
        return y

    def _balancear(self, n: NodoAVL) -> NodoAVL:
        _actualizar(n)
        fb = factor_balance(n)
        if fb > 1:                                   # cargado a la izquierda
            if factor_balance(n.izq) < 0:            # caso LR
                self.rotaciones.append(f"LR en {n.id}")
                n.izq = self._rot_izq(n.izq)
            else:                                    # caso LL
                self.rotaciones.append(f"LL en {n.id}")
            return self._rot_der(n)
        if fb < -1:                                  # cargado a la derecha
            if factor_balance(n.der) > 0:            # caso RL
                self.rotaciones.append(f"RL en {n.id}")
                n.der = self._rot_der(n.der)
            else:                                    # caso RR
                self.rotaciones.append(f"RR en {n.id}")
            return self._rot_izq(n)
        return n

    # ---------- recursivos ----------

    def _insertar(self, n: Optional[NodoAVL], tarea: Tarea) -> NodoAVL:
        if n is None:
            return NodoAVL(tarea)
        if tarea.id == n.id:
            raise ValueError(f"Ya existe una tarea con id {tarea.id}")
        if tarea.id < n.id:
            n.izq = self._insertar(n.izq, tarea)
        else:
            n.der = self._insertar(n.der, tarea)
        return self._balancear(n)

    def _eliminar(self, n: Optional[NodoAVL], id: int) -> Optional[NodoAVL]:
        if n is None:
            return None
        if id < n.id:
            n.izq = self._eliminar(n.izq, id)
        elif id > n.id:
            n.der = self._eliminar(n.der, id)
        else:
            if self._eliminada is None:
                self._eliminada = n.tarea
            if n.der is None:                        # sin hijo derecho: sube el izquierdo
                return n.izq
            siguiente = n.der                        # next = menor del subarbol derecho
            while siguiente.izq:
                siguiente = siguiente.izq
            n.tarea = siguiente.tarea
            n.der = self._eliminar(n.der, siguiente.id)
        return self._balancear(n)
