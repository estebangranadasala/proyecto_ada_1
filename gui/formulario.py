import tkinter as tk
from datetime import date, timedelta

from gestor_tareas.tarea import Tarea
from gui.estilo import PANEL, Boton, Campo, Selector, etiqueta


class FormularioTarea(tk.Frame):
    def __init__(self, padre, gestor, al_cambiar):
        super().__init__(padre, bg=PANEL)
        self.gestor = gestor
        self.al_cambiar = al_cambiar

        etiqueta(self, "NUEVA TAREA").pack(anchor="w", pady=(0, 10))
        self.campo_id = Campo(self, "ID", ancho=10)
        self.campo_id.pack(fill="x", pady=(0, 8))
        self.campo_desc = Campo(self, "DESCRIPCIÓN", ancho=30)
        self.campo_desc.pack(fill="x", pady=(0, 8))
        self.campo_fecha = Campo(self, "VENCE · AAAA-MM-DD", ancho=12, valor=date.today().isoformat())
        self.campo_fecha.pack(fill="x", pady=(0, 8))
        etiqueta(self, "PRIORIDAD").pack(anchor="w")
        self.prioridad = Selector(self, "alta")
        self.prioridad.pack(anchor="w", pady=(4, 12))

        botones = tk.Frame(self, bg=PANEL)
        botones.pack(anchor="w")
        Boton(botones, "AGREGAR", self.agregar, relleno=True).pack(side="left")
        Boton(botones, "EJEMPLO", self.cargar_ejemplo).pack(side="left", padx=(8, 0))
        self.campo_desc.al_presionar_enter(self.agregar)

    def agregar(self):
        id_txt = self.campo_id.get()
        if not id_txt.isdecimal():
            self.al_cambiar("El ID debe ser un número entero.", error=True)
            return
        try:
            vencimiento = date.fromisoformat(self.campo_fecha.get())
        except ValueError:
            self.al_cambiar("Fecha inválida. Use el formato AAAA-MM-DD.", error=True)
            return
        try:
            tarea = Tarea(int(id_txt), self.campo_desc.get(), self.prioridad.get(), vencimiento)
            self.gestor.agregar(tarea)
        except ValueError as e:
            self.al_cambiar(str(e), error=True)
            return
        self.campo_id.set("")
        self.campo_desc.set("")
        self.al_cambiar(f"Tarea {tarea.id} agregada")

    def cargar_ejemplo(self):
        hoy = date.today()
        ejemplo = [(101, "Estudiar para el examen", "alta"),
                   (102, "Comprar útiles escolares", "media"),
                   (103, "Revisar correos electrónicos", "baja")]
        for i, (id_, desc, prio) in enumerate(ejemplo):
            if self.gestor.buscar(id_) is None:
                self.gestor.agregar(Tarea(id_, desc, prio, hoy + timedelta(days=i + 1)))
        self.al_cambiar("Ejemplo del enunciado cargado")