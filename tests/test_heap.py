"""Pruebas del MaxHeap: insercion (orden de extraccion) y eliminacion (estructura)."""
import random
import unittest

from gestor_tareas.heap import MaxHeap
from tests.helpers import tarea, tarea_aleatoria


class TestHeap(unittest.TestCase):
    def test_insercion_orden_de_extraccion(self):
        """Prueba de insercion: muchas tareas con distintas prioridades salen en orden."""
        rnd = random.Random(1)
        h = MaxHeap()
        for i in range(500):
            h.insertar(tarea_aleatoria(i, rnd))
        claves = [h.extraer_maximo().clave() for _ in range(500)]
        self.assertEqual(claves, sorted(claves, reverse=True))
        self.assertIsNone(h.extraer_maximo())

    def test_regla_de_desempate(self):
        h = MaxHeap()
        h.insertar(tarea(1, "media", dias=10))
        h.insertar(tarea(2, "alta", dias=30))
        h.insertar(tarea(3, "alta", dias=5))     # alta y vence antes -> primera
        h.insertar(tarea(4, "baja", dias=0))
        self.assertEqual([h.extraer_maximo().id for _ in range(4)], [3, 2, 1, 4])

    def test_eliminacion_mantiene_estructura(self):
        """Prueba de eliminacion: tras cada extraccion o borrado el heap sigue valido."""
        rnd = random.Random(2)
        h = MaxHeap()
        vivos = list(range(300))
        for i in vivos:
            h.insertar(tarea_aleatoria(i, rnd))
        while vivos:
            if rnd.random() < 0.5:
                t = h.extraer_maximo()
            else:
                t = h.eliminar(rnd.choice(vivos))
            vivos.remove(t.id)
            self.assertTrue(h.es_valido())
            self.assertEqual(len(h), len(vivos))

    def test_actualizar_prioridad(self):
        h = MaxHeap()
        ts = [tarea(i, "baja", dias=i) for i in range(10)]
        for t in ts:
            h.insertar(t)
        ts[7].prioridad = "alta"
        h.actualizar(7)
        self.assertEqual(h.ver_maximo().id, 7)
        self.assertTrue(h.es_valido())

    def test_id_repetido(self):
        h = MaxHeap()
        h.insertar(tarea(1))
        with self.assertRaises(ValueError):
            h.insertar(tarea(1))


if __name__ == "__main__":
    unittest.main()
