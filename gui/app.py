"""Ventana principal de la aplicacion (Tkinter)."""
import tkinter as tk

from gestor_tareas.gestor import GestorTareas


def iniciar():
    gestor = GestorTareas()
    ventana = tk.Tk()
    ventana.title("Gestor de Tareas · Heap + AVL")
    ventana.geometry("900x600")
    ventana.mainloop()
