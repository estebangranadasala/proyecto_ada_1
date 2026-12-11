from gui.estilo import COLOR_PRIO, FONDO, FUENTES, LINEA, TENUE, TEXTO

MEDIO_W = 20
MEDIO_H = 13
SALTO_Y = 52
MARGEN = 24
PASO_MIN = 48


def _nodo(canvas, x, y, texto, prioridad):
    canvas.create_rectangle(x - MEDIO_W, y - MEDIO_H, x + MEDIO_W, y + MEDIO_H,
                            fill=FONDO, outline=COLOR_PRIO.get(prioridad, TEXTO), width=2)
    canvas.create_text(x, y, text=str(texto), font=FUENTES["negrita"], fill=TEXTO)


def _medidas(canvas):
    return max(canvas.winfo_width(), 700), max(canvas.winfo_height(), 200)


def _vacio(canvas, ancho, texto):
    canvas.create_text(ancho / 2, 50, text=texto, font=FUENTES["texto"], fill=TENUE)


def habilitar_arrastre(canvas):
    canvas.bind("<ButtonPress-1>", lambda e: canvas.scan_mark(e.x, e.y))
    canvas.bind("<B1-Motion>", lambda e: canvas.scan_dragto(e.x, e.y, gain=1))


def dibujar_heap(canvas, tareas):
    canvas.delete("all")
    ancho, alto = _medidas(canvas)
    canvas.configure(scrollregion=(0, 0, ancho, alto))
    if not tareas:
        _vacio(canvas, ancho, "(montículo vacío)")
        return
    pos = []
    for i in range(len(tareas)):
        nivel = (i + 1).bit_length() - 1
        k = i - (2 ** nivel - 1)
        pos.append((ancho * (k + 0.5) / 2 ** nivel, 30 + nivel * SALTO_Y))
    for i in range(1, len(tareas)):
        canvas.create_line(*pos[(i - 1) // 2], *pos[i], width=1, fill=TENUE)
    for i, t in enumerate(tareas):
        x, y = pos[i]
        _nodo(canvas, x, y, t.id, t.prioridad)
        canvas.create_text(x, y + MEDIO_H + 9, text=f"[{i}]", font=FUENTES["chico"], fill=TENUE)
    _franja(canvas, tareas, ancho, alto)


def _franja(canvas, tareas, ancho, alto):
    n = len(tareas)
    celda = min(56, (ancho - 2 * MARGEN) / n)
    y = alto - 38
    fondo_arbol = 30 + (n.bit_length() - 1) * SALTO_Y + MEDIO_H + 20
    if celda < 26 or fondo_arbol > y - 30:
        return
    canvas.create_text(MARGEN, y + 25, text="ARREGLO INTERNO", font=FUENTES["etiqueta"],
                       fill=TENUE, anchor="w")
    for i, t in enumerate(tareas):
        x0 = MARGEN + i * celda
        canvas.create_rectangle(x0, y - 14, x0 + celda, y + 14, outline=LINEA, fill=FONDO)
        canvas.create_text(x0 + celda / 2, y, text=str(t.id), font=FUENTES["chico"],
                           fill=COLOR_PRIO[t.prioridad])
        canvas.create_text(x0 + celda / 2, y - 23, text=str(i), font=FUENTES["chico"], fill=TENUE)


def dibujar_avl(canvas, raiz):
    canvas.delete("all")
    ancho, alto = _medidas(canvas)
    if raiz is None:
        canvas.configure(scrollregion=(0, 0, ancho, alto))
        _vacio(canvas, ancho, "(árbol vacío)")
        return

    puestos = []

    def ordenar(nodo, nivel):
        if nodo is None:
            return
        ordenar(nodo.izq, nivel + 1)
        puestos.append((nodo, len(puestos), nivel))
        ordenar(nodo.der, nivel + 1)

    ordenar(raiz, 0)
    paso = max(PASO_MIN, (ancho - 2 * MARGEN) / len(puestos))
    total = max(ancho, 2 * MARGEN + paso * len(puestos))
    canvas.configure(scrollregion=(0, 0, total, alto))
    pos = {id(n): (MARGEN + paso * (c + 0.5), 30 + nivel * SALTO_Y) for n, c, nivel in puestos}

    for n, _, _ in puestos:
        for hijo in (n.izq, n.der):
            if hijo:
                canvas.create_line(*pos[id(n)], *pos[id(hijo)], width=1, fill=TENUE)
    for n, _, _ in puestos:
        x, y = pos[id(n)]
        _nodo(canvas, x, y, n.id, n.tarea.prioridad)
        fb = (n.izq.altura if n.izq else 0) - (n.der.altura if n.der else 0)
        canvas.create_text(x, y + MEDIO_H + 9, text=f"h{n.altura} fb{fb:+d}",
                           font=FUENTES["chico"], fill=TENUE)