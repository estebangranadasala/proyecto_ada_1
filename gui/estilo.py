import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

FONDO = "#0f1114"
PANEL = "#16191d"
LINEA = "#2b3036"
TEXTO = "#e8ebee"
TENUE = "#7f8a94"
ALTA = "#ff6b5e"
MEDIA = "#f5b942"
BAJA = "#4fd1a5"
COLOR_PRIO = {"alta": ALTA, "media": MEDIA, "baja": BAJA}


_TITULO = ("IBM Plex Sans Condensed", "Bahnschrift SemiBold", "Bahnschrift", "Avenir Next Condensed",
           "Ubuntu Condensed", "DejaVu Sans Condensed", "Helvetica")
_TEXTO = ("IBM Plex Sans", "Segoe UI", "Helvetica Neue", "Ubuntu", "Noto Sans", "Cantarell",
          "DejaVu Sans", "Helvetica")
_MONO = ("IBM Plex Mono", "JetBrains Mono", "Cascadia Mono", "Consolas", "Menlo", "Ubuntu Mono",
         "DejaVu Sans Mono", "Courier New", "Courier")

FUENTES = {}


def _elegir(instaladas, preferidas):
    for nombre in preferidas:
        if nombre in instaladas:
            return nombre
    return preferidas[-1]


def iniciar_fuentes():
    instaladas = set(tkfont.families())
    titulo = _elegir(instaladas, _TITULO)
    texto = _elegir(instaladas, _TEXTO)
    mono = _elegir(instaladas, _MONO)
    FUENTES.update({
        "gigante": (titulo, 44, "bold"),
        "titulo": (titulo, 24, "bold"),
        "texto": (texto, 11),
        "negrita": (texto, 10, "bold"),
        "etiqueta": (mono, 8, "bold"),
        "chico": (mono, 9),
    })


def configurar_ttk():
    s = ttk.Style()
    s.theme_use("clam")
    s.configure("Gestor.Treeview", background=FONDO, fieldbackground=FONDO, foreground=TEXTO,
                rowheight=26, borderwidth=0, relief="flat", font=FUENTES["texto"])
    s.layout("Gestor.Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
    s.map("Gestor.Treeview", background=[("selected", LINEA)], foreground=[("selected", TEXTO)])
    s.configure("Gestor.Treeview.Heading", background=FONDO, foreground=TENUE, relief="flat",
                borderwidth=0, font=FUENTES["etiqueta"])
    s.map("Gestor.Treeview.Heading", background=[("active", FONDO)])
    s.configure("Gestor.Vertical.TScrollbar", background=LINEA, troughcolor=FONDO,
                bordercolor=FONDO, lightcolor=LINEA, darkcolor=LINEA, arrowcolor=TENUE,
                relief="flat")


def etiqueta(padre, texto):
    return tk.Label(padre, text=texto, font=FUENTES["etiqueta"], fg=TENUE,
                    bg=padre.cget("bg"), anchor="w")


def regla(padre):
    return tk.Frame(padre, height=1, bg=LINEA)


class Boton(tk.Label):

    def __init__(self, padre, texto, comando, color=TEXTO, relleno=False):
        self.fondo = padre.cget("bg")
        super().__init__(padre, text=texto, font=FUENTES["negrita"], padx=12, pady=6, bd=0,
                         cursor="hand2", highlightthickness=1, highlightbackground=color,
                         highlightcolor=color)
        self.color = color
        self.relleno = relleno
        self._pintar(False)
        self.bind("<Enter>", lambda e: self._pintar(True))
        self.bind("<Leave>", lambda e: self._pintar(False))
        self.bind("<Button-1>", lambda e: comando())

    def _pintar(self, encima):
        lleno = encima != self.relleno
        if lleno:
            self.config(bg=self.color, fg=FONDO)
        else:
            self.config(bg=self.fondo, fg=self.color)


class Selector(tk.Frame):

    def __init__(self, padre, valor="alta"):
        super().__init__(padre, bg=padre.cget("bg"))
        self.valor = valor
        self.opciones = {}
        for nombre in ("alta", "media", "baja"):
            op = tk.Label(self, text=nombre.upper(), font=FUENTES["etiqueta"], padx=8, pady=5,
                          bd=0, cursor="hand2", highlightthickness=1)
            op.pack(side="left", padx=(0, 4))
            op.bind("<Button-1>", lambda e, n=nombre: self.set(n))
            self.opciones[nombre] = op
        self.set(valor)

    def get(self):
        return self.valor

    def set(self, valor):
        self.valor = valor
        for nombre, op in self.opciones.items():
            color = COLOR_PRIO[nombre]
            if nombre == valor:
                op.config(bg=color, fg=FONDO, highlightbackground=color)
            else:
                op.config(bg=self.cget("bg"), fg=color, highlightbackground=LINEA)


class Campo(tk.Frame):

    def __init__(self, padre, titulo, ancho=20, valor=""):
        fondo = padre.cget("bg")
        super().__init__(padre, bg=fondo)
        etiqueta(self, titulo).pack(anchor="w")
        self.var = tk.StringVar(value=valor)
        self.entrada = tk.Entry(self, textvariable=self.var, width=ancho, font=FUENTES["texto"],
                                bg=fondo, fg=TEXTO, insertbackground=TEXTO, relief="flat",
                                bd=0, highlightthickness=0)
        self.entrada.pack(fill="x", pady=(3, 3))
        self.linea = tk.Frame(self, height=1, bg=LINEA)
        self.linea.pack(fill="x")
        self.entrada.bind("<FocusIn>", lambda e: self.linea.config(bg=TEXTO))
        self.entrada.bind("<FocusOut>", lambda e: self.linea.config(bg=LINEA))

    def get(self):
        return self.var.get().strip()

    def set(self, texto):
        self.var.set(texto)

    def al_presionar_enter(self, funcion):
        self.entrada.bind("<Return>", lambda e: funcion())