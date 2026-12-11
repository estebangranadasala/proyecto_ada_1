import tkinter as tk

from gestor_tareas.gestor import GestorTareas
from gui import estilo
from gui.acciones import PanelAcciones
from gui.dibujos import dibujar_avl, dibujar_heap, habilitar_arrastre
from gui.estilo import ALTA, FONDO, FUENTES, LINEA, PANEL, TENUE, TEXTO, etiqueta, regla
from gui.formulario import FormularioTarea
from gui.frente import Frente
from gui.lista import ListaPendientes


class App:
    def __init__(self, ventana):
        self.ventana = ventana
        ventana.title("Gestor de Tareas · Heap + AVL")
        ancho = min(1180, ventana.winfo_screenwidth() - 40)
        alto = min(740, ventana.winfo_screenheight() - 100)
        ventana.geometry(f"{ancho}x{alto}")
        ventana.minsize(960, 600)
        ventana.configure(bg=FONDO)
        self.gestor = GestorTareas()

        cabecera = tk.Frame(ventana, bg=FONDO)
        cabecera.pack(fill="x", padx=24, pady=(12, 8))
        tk.Label(cabecera, text="Gestor de tareas", font=FUENTES["titulo"], fg=TEXTO, bg=FONDO).pack(side="left")
        self.contadores = tk.Label(cabecera, text="", font=FUENTES["chico"], fg=TENUE, bg=FONDO)
        self.contadores.pack(side="right", pady=(10, 0))
        regla(ventana).pack(fill="x")

        regla(ventana).pack(side="bottom", fill="x")
        self.mensaje = tk.Label(ventana, text="", font=FUENTES["texto"], fg=TEXTO, bg=FONDO,
                                anchor="w", padx=24, pady=8)
        self.mensaje.pack(side="bottom", fill="x")

        cuerpo = tk.Frame(ventana, bg=FONDO)
        cuerpo.pack(fill="both", expand=True)

        riel = tk.Frame(cuerpo, bg=PANEL, width=310)
        riel.pack(side="left", fill="y")
        riel.pack_propagate(False)
        self.frente = Frente(riel, self.gestor, self.refrescar)
        self.frente.pack(fill="x", padx=22, pady=(14, 10))
        regla(riel).pack(fill="x", padx=22)
        FormularioTarea(riel, self.gestor, self.refrescar).pack(fill="x", padx=22, pady=(12, 0))
        tk.Frame(cuerpo, width=1, bg=LINEA).pack(side="left", fill="y")

        derecha = tk.Frame(cuerpo, bg=FONDO)
        derecha.pack(side="left", fill="both", expand=True, padx=24, pady=(12, 8))
        etiqueta(derecha, "PENDIENTES · EN ORDEN DE ATENCIÓN").pack(anchor="w", pady=(0, 4))
        self.lista = ListaPendientes(derecha)
        self.lista.pack(fill="x")
        PanelAcciones(derecha, self.gestor, self.lista, self.refrescar).pack(fill="x", pady=(10, 10))

        pestanas = tk.Frame(derecha, bg=FONDO)
        pestanas.pack(fill="x")
        self.vistas = {}
        zona = tk.Frame(derecha, bg=FONDO)
        regla(derecha).pack(fill="x")
        zona.pack(fill="both", expand=True)
        for nombre, texto in (("heap", "MONTÍCULO"), ("avl", "ÁRBOL AVL")):
            tab = tk.Label(pestanas, text=texto, font=FUENTES["negrita"], bg=FONDO, cursor="hand2",
                           padx=0, pady=6)
            tab.pack(side="left", padx=(0, 22))
            tab.bind("<Button-1>", lambda e, n=nombre: self.mostrar_vista(n))
            canvas = tk.Canvas(zona, bg=FONDO, highlightthickness=0)
            habilitar_arrastre(canvas)
            canvas.bind("<Configure>", lambda e: self.redibujar())
            self.vistas[nombre] = (tab, canvas)
        self.vista = "heap"
        self.mostrar_vista("heap")

        self.refrescar("Listo")

    def mostrar_vista(self, nombre):
        self.vista = nombre
        for n, (tab, canvas) in self.vistas.items():
            if n == nombre:
                tab.config(fg=TEXTO)
                canvas.pack(fill="both", expand=True)
            else:
                tab.config(fg=TENUE)
                canvas.pack_forget()
        self.redibujar()

    def refrescar(self, mensaje="", error=False):
        self.lista.mostrar(self.gestor.pendientes_en_orden())
        self.frente.actualizar()
        self.redibujar()
        raiz = self.gestor.avl_raiz()
        rot = self.gestor.ultimas_rotaciones(1)
        self.contadores.config(text=f"PENDIENTES {len(self.gestor):02d}    ALTURA AVL {raiz.altura if raiz else 0}"
                                    f"    ÚLTIMA ROTACIÓN {rot[-1] if rot else '—'}")
        self.mensaje.config(text=f"›  {mensaje}" if mensaje else "", fg=ALTA if error else TEXTO)

    def redibujar(self):
        canvas = self.vistas[self.vista][1]
        if self.vista == "heap":
            dibujar_heap(canvas, self.gestor.heap_como_lista())
        else:
            dibujar_avl(canvas, self.gestor.avl_raiz())


def iniciar():
    ventana = tk.Tk()
    estilo.iniciar_fuentes()
    estilo.configurar_ttk()
    App(ventana)
    ventana.mainloop()