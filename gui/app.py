"""Ventana principal de la aplicacion (Tkinter).

Responsable: Persona B (GUI).

Pendiente:
- Formulario para agregar tarea (id, descripcion, prioridad, vencimiento).
- Tabla de pendientes en orden de prioridad.
- Botones: Atender siguiente, Completar, Buscar por ID, Actualizar prioridad.
- Pestanas para dibujar el heap y el AVL.
"""
import tkinter as tk

# Backend listo: la GUI solo usa los metodos de GestorTareas.
from gestor_tareas.gestor import GestorTareas as Gestor


def iniciar():
    gestor = Gestor()
    ventana = tk.Tk()
    ventana.title("Gestor de Tareas · Heap + AVL")
    ventana.geometry("900x600")
    tk.Label(ventana, text="Gestor de Tareas (en construccion)", font=("Helvetica", 18)).pack(pady=40)
    ventana.mainloop()
