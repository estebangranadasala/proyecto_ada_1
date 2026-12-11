"""Pruebas de integracion: el heap y el AVL siempre tienen las mismas tareas."""
import random
import unittest

from gestor_tareas.gestor import GestorTareas
from tests.helpers import tarea, tarea_aleatoria


class TestGestor(unittest.TestCase):
    def ejemplo(self):
        g = GestorTareas()
        g.agregar(tarea(101, "alta", desc="Estudiar para el examen"))
        g.agregar(tarea(102, "media", desc="Comprar utiles escolares"))
        g.agregar(tarea(103, "baja", desc="Revisar correos electronicos"))
        return g

    def test_ejemplo_del_enunciado(self):
        g = self.ejemplo()
        self.assertEqual(g.ver_siguiente().id, 101)
        self.assertEqual(g.buscar(102).descripcion, "Comprar utiles escolares")
        g.completar(101)
        self.assertIsNone(g.buscar(101))
        self.assertEqual(g.ver_siguiente().id, 102)
        self.assertTrue(g.avl.es_valido() and g.heap.es_valido())

    def test_atender_siguiente_borra_de_ambas(self):
        g = self.ejemplo()
        self.assertEqual(g.atender_siguiente().id, 101)
        self.assertNotIn(101, g.heap)
        self.assertIsNone(g.buscar(101))
        self.assertEqual(len(g), 2)

    def test_id_repetido_no_rompe_nada(self):
        g = self.ejemplo()
        with self.assertRaises(ValueError):
            g.agregar(tarea(102, "alta"))
        self.assertEqual(len(g), 3)
        self.assertEqual(len(g.heap), 3)

    def test_actualizar_prioridad(self):
        g = self.ejemplo()
        g.actualizar_prioridad(103, "alta")
        self.assertEqual([t.id for t in g.pendientes_en_orden()][:2], [101, 103])
        with self.assertRaises(KeyError):
            g.actualizar_prioridad(999, "alta")
        with self.assertRaises(ValueError):
            g.actualizar_prioridad(101, "urgente")

    def test_sincronizacion_aleatoria(self):
        rnd = random.Random(6)
        g = GestorTareas()
        for i in range(300):
            g.agregar(tarea_aleatoria(i, rnd))
        for _ in range(200):
            if rnd.random() < 0.5:
                g.atender_siguiente()
            else:
                vivos = [t.id for t in g.todas_por_id()]
                g.completar(rnd.choice(vivos))
            ids_heap = sorted(t.id for t in g.heap_como_lista())
            ids_avl = [t.id for t in g.todas_por_id()]
            self.assertEqual(ids_heap, ids_avl)
        self.assertEqual(len(g), 100)


if __name__ == "__main__":
    unittest.main()
