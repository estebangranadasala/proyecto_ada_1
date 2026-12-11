import tkinter as tk

from gui.estilo import FONDO, FUENTES, TENUE, TEXTO, Boton, Campo, Selector


class PanelAcciones(tk.Frame):
    def __init__(self, padre, gestor, lista, al_cambiar):
        super().__init__(padre, bg=FONDO)
        self.gestor = gestor
        self.lista = lista
        self.al_cambiar = al_cambiar

        Boton(self, "COMPLETAR SELECCIONADA", self.completar).grid(row=0, column=0, sticky="w")
        self.nueva_prio = Selector(self, "alta")
        self.nueva_prio.grid(row=0, column=1, padx=(24, 8))
        Boton(self, "CAMBIAR PRIORIDAD", self.cambiar_prioridad).grid(row=0, column=2)

        self.campo_buscar = Campo(self, "BUSCAR POR ID", ancho=8)
        self.campo_buscar.grid(row=0, column=3, padx=(36, 8))
        self.campo_buscar.al_presionar_enter(self.buscar)
        Boton(self, "IR", self.buscar).grid(row=0, column=4, sticky="s")

        self.resultado = tk.Label(self, text="", font=FUENTES["chico"], fg=TENUE, bg=FONDO, anchor="w")
        self.resultado.grid(row=1, column=0, columnspan=5, sticky="w", pady=(8, 0))

    def completar(self):
        id_ = self.lista.id_seleccionado()
        if id_ is None:
            self.al_cambiar("Seleccione una tarea de la lista.", error=True)
            return
        t = self.gestor.completar(id_)
        if t is None:
            self.al_cambiar(f"La tarea {id_} ya no existe.", error=True)
            return
        self.al_cambiar(f"Completada: {t}")

    def cambiar_prioridad(self):
        id_ = self.lista.id_seleccionado()
        if id_ is None:
            self.al_cambiar("Seleccione una tarea de la lista.", error=True)
            return
        try:
            t = self.gestor.actualizar_prioridad(id_, self.nueva_prio.get())
        except (KeyError, ValueError) as e:
            self.al_cambiar(str(e), error=True)
            return
        self.al_cambiar(f"Tarea {t.id} ahora tiene prioridad {t.prioridad}")

    def buscar(self):
        texto = self.campo_buscar.get()
        if not texto.isdecimal():
            self.resultado.config(text="Escriba un ID numérico.", fg=TEXTO)
            return
        t = self.gestor.buscar(int(texto))
        if t is None:
            self.resultado.config(text=f"No existe una tarea con ID {texto}.", fg=TEXTO)
        else:
            self.resultado.config(text=f"Encontrada: {t}", fg=TEXTO)
            self.lista.seleccionar(t.id)