# Plan de trabajo · Proyecto ADA1 (2 personas)

Gestor de tareas con **Montículo binario (heap)** + **Árbol AVL** · Python 3 + Tkinter
Entrega: **viernes 11 de diciembre de 2026, 23:59** (link del repositorio en el campus)

---

## 1. División de roles

| | **Persona A · Núcleo (backend)** | **Persona B · Interfaz (GUI) + documentación** |
|---|---|---|
| Archivos | `gestor_tareas/` (`tarea.py`, `heap.py`, `avl.py`, `gestor.py`), `tests/` | `gui/app.py`, `main.py`, `README.md`, `docs/` |
| Qué hace | Implementa las estructuras desde cero y la clase que las une | Construye la ventana, conecta botones con el gestor, dibuja el AVL y el heap, escribe la documentación |
| Pruebas | Las 4 pruebas del enunciado (inserción, eliminación, indexación, equilibrio) | Prueba manual de la GUI + capturas para el README |
| Entrega final | Tabla de complejidades (Big-O) para el README | Diagramas, README, capturas, revisión final |

**Regla de oro:** ninguno espera al otro. Para eso se acuerda primero el *contrato* (sección 2).

---

## 2. Contrato entre backend y GUI (se acuerda ANTES de programar)

La GUI solo habla con `GestorTareas`. Nunca toca el heap ni el AVL directamente.

```python
class Tarea:
    id: int
    descripcion: str
    prioridad: str        # "alta" | "media" | "baja"
    vencimiento: date

class GestorTareas:
    def agregar(self, tarea: Tarea) -> None          # error si el id ya existe
    def buscar(self, id: int) -> Tarea | None        # AVL, O(log n)
    def ver_siguiente(self) -> Tarea | None          # tope del heap, O(1)
    def atender_siguiente(self) -> Tarea | None      # extrae del heap y borra del AVL
    def completar(self, id: int) -> Tarea | None     # borra del heap y del AVL
    def actualizar_prioridad(self, id: int, nueva: str) -> None
    def pendientes_en_orden(self) -> list[Tarea]     # para la tabla de la GUI
    def heap_como_lista(self) -> list[Tarea]         # para dibujar el heap
    def avl_raiz(self)                               # para dibujar el AVL
```

Mientras A termina, B trabaja con un `GestorFalso` (mismos métodos, con una lista normal por dentro). Cuando A sube el real, B solo cambia una línea del import.

**Orden de prioridad acordado:** alta > media > baja. Si empatan, gana la fecha de vencimiento más cercana. Si siguen empatadas, gana la que llegó primero.

---

## 3. Flujo de trabajo en GitHub

1. Uno crea el repositorio y agrega al otro como colaborador.
2. Rama `main` protegida por costumbre: cada uno trabaja en su rama (`backend`, `gui`).
3. Commits pequeños y frecuentes, **cada uno desde su propia cuenta** (así los dos aparecen como contribuidores).
4. Se une a `main` con Pull Request; el otro le da un vistazo antes de aceptar.
5. Antes de empezar cada sesión: `git pull`.

---

## 4. Cronograma (hasta la entrega)

| Bloque | Persona A | Persona B |
|---|---|---|
| 1 · Arranque (juntos, ~30 min) | Acordar contrato y prioridades; crear repo | Diagramas base (arquitectura y clases) |
| 2 · Construcción | `tarea.py` + `heap.py` (con mapa id → posición) | Ventana principal: formulario, tabla, botones con `GestorFalso` |
| 3 · Construcción | `avl.py` (insertar, buscar, eliminar con *next*, rotaciones) | Buscador por ID, mensajes de error, dibujo del AVL y del heap |
| 4 · Integración (juntos) | `gestor.py` + 4 pruebas en `tests/` | Cambiar `GestorFalso` por el real; probar todo en la GUI |
| 5 · Cierre (juntos) | Tabla de complejidades; revisar código | README, capturas, diagramas finales; subir link al campus |

---

## 5. Definición de "terminado"

- [ ] Agregar, buscar, atender siguiente, completar y actualizar funcionan desde la GUI.
- [ ] Heap y AVL implementados a mano (sin `heapq` ni librerías de árboles).
- [ ] Las 4 pruebas pasan con `python -m unittest`.
- [ ] README con instrucciones que funcionan en un computador limpio.
- [ ] Diagramas en `docs/`.
- [ ] Link del repositorio entregado en el campus antes del viernes 23:59.
