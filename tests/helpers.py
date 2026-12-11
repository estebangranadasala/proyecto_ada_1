"""Utilidades para crear tareas de prueba."""
import random
from datetime import date, timedelta

from gestor_tareas.tarea import Tarea

PRIOS = ["alta", "media", "baja"]


def tarea(id, prioridad="media", dias=0, desc=None):
    return Tarea(id, desc or f"Tarea {id}", prioridad, date(2026, 12, 1) + timedelta(days=dias))


def tarea_aleatoria(id, rnd: random.Random):
    return tarea(id, rnd.choice(PRIOS), rnd.randint(0, 60))
