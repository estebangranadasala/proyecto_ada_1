import tkinter as tk
from tkinter import ttk

from gui.estilo import ALTA, BAJA, FONDO, MEDIA


class ListaPendientes(tk.Frame):
    def __init__(self, padre):
        super().__init__(padre, bg=FONDO)
        columnas = ("n", "id", "descripcion", "prioridad", "vence")
        self.arbol = ttk.Treeview(self, columns=columnas, show="headings", height=5,
                                  selectmode="browse", style="Gestor.Treeview")
        for col, titulo, ancho in (("n", "N°", 50), ("id", "ID", 70), ("descripcion", "DESCRIPCIÓN", 380),
                                   ("prioridad", "PRIORIDAD", 100), ("vence", "VENCE", 110)):
            self.arbol.heading(col, text=titulo, anchor="w")
            self.arbol.column(col, width=ancho, anchor="w")
        barra = ttk.Scrollbar(self, orient="vertical", command=self.arbol.yview,
                              style="Gestor.Vertical.TScrollbar")
        self.arbol.configure(yscrollcommand=barra.set)
        self.arbol.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        self.arbol.tag_configure("alta", foreground=ALTA)
        self.arbol.tag_configure("media", foreground=MEDIA)
        self.arbol.tag_configure("baja", foreground=BAJA)

    def mostrar(self, tareas):
        previo = self.id_seleccionado()
        self.arbol.delete(*self.arbol.get_children())
        for n, t in enumerate(tareas, 1):
            self.arbol.insert("", "end", iid=str(t.id), tags=(t.prioridad,),
                              values=(f"{n:02d}", t.id, t.descripcion, t.prioridad.upper(),
                                      t.vencimiento.isoformat()))
        if previo is not None and self.arbol.exists(str(previo)):
            self.arbol.selection_set(str(previo))

    def id_seleccionado(self):
        seleccion = self.arbol.selection()
        return int(seleccion[0]) if seleccion else None

    def seleccionar(self, id_):
        self.arbol.selection_set(str(id_))
        self.arbol.see(str(id_))