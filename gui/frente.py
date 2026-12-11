import tkinter as tk

from gui.estilo import COLOR_PRIO, FUENTES, PANEL, TENUE, TEXTO, Boton, etiqueta


class Frente(tk.Frame):
    def __init__(self, padre, gestor, al_cambiar):
        super().__init__(padre, bg=PANEL)
        self.gestor = gestor
        self.al_cambiar = al_cambiar

        etiqueta(self, "SIGUIENTE TAREA").pack(anchor="w")
        self.numero = tk.Label(self, text="—", font=FUENTES["gigante"], fg=TEXTO, bg=PANEL, anchor="w")
        self.numero.pack(anchor="w", pady=(2, 0))
        self.desc = tk.Label(self, text="", font=FUENTES["texto"], fg=TEXTO, bg=PANEL,
                             anchor="w", justify="left", wraplength=250)
        self.desc.pack(anchor="w", fill="x")
        self.meta = tk.Label(self, text="", font=FUENTES["chico"], fg=TENUE, bg=PANEL, anchor="w")
        self.meta.pack(anchor="w", pady=(2, 8))
        Boton(self, "ATENDER", self.atender, relleno=True).pack(anchor="w")

    def actualizar(self):
        t = self.gestor.ver_siguiente()
        if t is None:
            self.numero.config(text="—", fg=TENUE)
            self.desc.config(text="Nada pendiente.")
            self.meta.config(text="")
            return
        self.numero.config(text=str(t.id), fg=COLOR_PRIO[t.prioridad])
        self.desc.config(text=t.descripcion)
        self.meta.config(text=f"{t.prioridad.upper()} · vence {t.vencimiento.isoformat()}")

    def atender(self):
        t = self.gestor.atender_siguiente()
        if t is None:
            self.al_cambiar("No hay tareas pendientes", error=True)
            return
        self.al_cambiar(f"Atendida: {t}")