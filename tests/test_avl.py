"""Pruebas del AVL: indexacion (busquedas eficientes) y equilibrio."""
import math
import random
import time
import unittest

from gestor_tareas.avl import AVL
from tests.helpers import tarea


def altura_maxima_avl(n):
    """Cota teorica de la altura de un AVL: ~1.44 log2(n + 2)."""
    return 1.4405 * math.log2(n + 2)


class TestAVL(unittest.TestCase):
    def test_indexacion_busquedas_aleatorias(self):
        """Prueba de indexacion: buscar ids aleatorios es O(log n) y rapido."""
        n = 20000
        ids = random.Random(3).sample(range(1, 10 * n), n)
        a = AVL()
        for i in ids:
            a.insertar(tarea(i))
        consultas = random.Random(4).sample(ids, 1000)
        inicio = time.perf_counter()
        for i in consultas:
            self.assertEqual(a.buscar(i).id, i)
        promedio = (time.perf_counter() - inicio) / len(consultas)
        self.assertIsNone(a.buscar(-1))
        self.assertLessEqual(a.altura(), altura_maxima_avl(n))
        self.assertLess(promedio, 0.001)  # menos de 1 ms por busqueda
        print(f"\n  {n} tareas, altura {a.altura()}, busqueda promedio {promedio * 1e6:.1f} us")

    def test_equilibrio_secuencia_ordenada(self):
        """Prueba de equilibrio: ids 1..n en orden (peor caso de un ABB) quedan balanceados."""
        n = 1023
        a = AVL()
        for i in range(1, n + 1):
            a.insertar(tarea(i))
        self.assertTrue(a.es_valido())
        self.assertEqual(a.altura(), 10)          # un ABB normal tendria altura 1023
        self.assertEqual([t.id for t in a.inorden()], list(range(1, n + 1)))

    def test_rotacion_simple(self):
        a = AVL()
        for i in (1, 2, 3):
            a.insertar(tarea(i))
        self.assertEqual(a.raiz.id, 2)
        self.assertEqual(a.rotaciones, ["RR en 1"])

    def test_ejercicio_del_parcial(self):
        """Secuencia del segundo parcial: raiz 39, altura 5."""
        a = AVL()
        for i in (100, 29, 71, 82, 48, 39, 101, 22, 46, 17, 3, 20, 25, 10):
            a.insertar(tarea(i))
        self.assertTrue(a.es_valido())
        self.assertEqual(a.raiz.id, 39)
        self.assertEqual(a.altura(), 5)

    def test_eliminacion_con_rebalanceo(self):
        rnd = random.Random(5)
        a = AVL()
        ids = list(range(500))
        rnd.shuffle(ids)
        for i in ids:
            a.insertar(tarea(i))
        for i in ids[:400]:
            self.assertEqual(a.eliminar(i).id, i)
            self.assertTrue(a.es_valido())
        self.assertEqual(len(a), 100)
        self.assertIsNone(a.eliminar(ids[0]))

    def test_id_repetido(self):
        a = AVL()
        a.insertar(tarea(5))
        with self.assertRaises(ValueError):
            a.insertar(tarea(5))


if __name__ == "__main__":
    unittest.main()
