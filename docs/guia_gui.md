# Guía para la GUI (Ricardo)

El backend ya está terminado y probado (16 pruebas pasan). Tu parte es la **interfaz gráfica en Tkinter** (`gui/app.py`) y mantener el README al día. La GUI **solo usa `GestorTareas`**; nunca toca el heap ni el AVL directamente.

---

## 1. Arrancar

```bash
git clone https://github.com/estebangranadasala/proyecto_ada_1.git
cd proyecto_ada_1
git checkout -b gui
python main.py          # abre la ventana base
python -m unittest      # comprueba que el backend funciona
```

Trabaja en `gui/app.py` (puedes crear más archivos dentro de `gui/`). Haz commits **desde tu cuenta** y súbelos a la rama `gui`:

```bash
git add gui
git commit -m "GUI: formulario para agregar tareas"
git push -u origin gui
```

Al terminar, abre un Pull Request de `gui` hacia `main`.

---

## 2. Lo que la GUI tiene que permitir (lo que pide el enunciado)

| Acción en la GUI | Método del backend |
|---|---|
| **Agregar tarea** (id, descripción, prioridad, fecha de vencimiento) | `gestor.agregar(Tarea(...))` |
| **Buscar tarea** por id | `gestor.buscar(id)` |
| **Obtener la tarea más prioritaria** | `gestor.ver_siguiente()` / `gestor.atender_siguiente()` |
| **Completar / eliminar tarea** | `gestor.completar(id)` |
| **Actualizar prioridad** (el caso de uso habla de "actualizar") | `gestor.actualizar_prioridad(id, nueva)` |
| Mostrar las tareas pendientes | `gestor.pendientes_en_orden()` |

---

## 3. Cómo usar el backend

```python
from datetime import date
from gestor_tareas.gestor import GestorTareas
from gestor_tareas.tarea import Tarea

gestor = GestorTareas()
```

### Crear y agregar una tarea

```python
t = Tarea(101, "Estudiar para el examen", "alta", date(2026, 12, 11))
gestor.agregar(t)
```

- `id`: entero. `prioridad`: exactamente `"alta"`, `"media"` o `"baja"`. `vencimiento`: un `date`.
- Para convertir lo que escribe el usuario: `int(entrada_id.get())` y `date.fromisoformat("2026-12-11")`.
- **Errores que debes atrapar y mostrar con `messagebox.showerror`:**
  - `ValueError` al crear la `Tarea` (id no numérico, descripción vacía, prioridad inválida) o al convertir la fecha.
  - `ValueError` en `agregar` si el id ya existe.

```python
from tkinter import messagebox
try:
    gestor.agregar(Tarea(int(id_txt), desc, prio, date.fromisoformat(fecha_txt)))
except ValueError as e:
    messagebox.showerror("Error", str(e))
```

### Resto de métodos

| Método | Devuelve | Notas |
|---|---|---|
| `buscar(id)` | `Tarea` o `None` | `None` = no existe → muestra "No encontrada" |
| `ver_siguiente()` | `Tarea` o `None` | No la saca; `None` si no hay tareas |
| `atender_siguiente()` | `Tarea` o `None` | La saca del heap y del AVL |
| `completar(id)` | `Tarea` o `None` | `None` si el id no existe |
| `actualizar_prioridad(id, nueva)` | `Tarea` | `KeyError` si no existe el id, `ValueError` si la prioridad es inválida |
| `pendientes_en_orden()` | `list[Tarea]` | De más a menos prioritaria → para la tabla principal |
| `todas_por_id()` | `list[Tarea]` | Ordenadas por id (recorrido del AVL) |
| `len(gestor)` | `int` | Cuántas tareas pendientes hay |

Cada `Tarea` tiene: `t.id`, `t.descripcion`, `t.prioridad`, `t.vencimiento` (y `str(t)` da un texto listo para mostrar).

**Después de cada operación que cambia datos, refresca la tabla y los dibujos.**

---

## 4. Dibujar el heap y el AVL (opcional, pero suma en la sustentación)

### Heap

`gestor.heap_como_lista()` devuelve el arreglo del heap en orden de posiciones. El elemento en la posición `i` tiene sus hijos en `2*i + 1` y `2*i + 2`. Con eso puedes dibujarlo como árbol en un `Canvas` (nivel = `floor(log2(i + 1))`).

### AVL

`gestor.avl_raiz()` devuelve el nodo raíz (o `None`). Cada nodo tiene:

- `nodo.tarea` (la `Tarea`), `nodo.id`
- `nodo.izq`, `nodo.der` (hijos o `None`)
- `nodo.altura`

Dibujo recursivo sencillo:

```python
def dibujar(canvas, nodo, x, y, dx):
    if nodo is None:
        return
    for hijo, hx in ((nodo.izq, x - dx), (nodo.der, x + dx)):
        if hijo:
            canvas.create_line(x, y, hx, y + 70)
            dibujar(canvas, hijo, hx, y + 70, dx / 2)
    canvas.create_oval(x - 22, y - 22, x + 22, y + 22, fill="white")
    canvas.create_text(x, y, text=str(nodo.id))
```

`gestor.ultimas_rotaciones()` devuelve las últimas rotaciones del AVL (por ejemplo `["RR en 101"]`), útil para mostrar en una etiqueta qué rebalanceo ocurrió.

---

## 5. Sugerencia de pantalla

```
┌──────────────────────────────────────────────────────────────┐
│ ID [   ] Descripción [            ] Prioridad [alta ▼]       │
│ Vence (AAAA-MM-DD) [          ]          [ Agregar tarea ]   │
├──────────────────────────────────────────────────────────────┤
│ Tabla de pendientes (en orden de prioridad)                  │
│  ID │ Descripción │ Prioridad │ Vence                        │
├──────────────────────────────────────────────────────────────┤
│ [Atender siguiente] [Completar seleccionada] [Cambiar prio.] │
│ Buscar ID [    ] [Buscar]   → resultado                      │
├──────────────────────────────────────────────────────────────┤
│ Pestañas:  Heap  |  AVL   (dibujos en Canvas)                │
└──────────────────────────────────────────────────────────────┘
```

Para la tabla, `ttk.Treeview` funciona bien; para la prioridad, `ttk.Combobox` con `values=["alta", "media", "baja"]` y `state="readonly"`.

---

## 6. Documentación (tu parte)

- El **README** solo debe explicar cómo poner a funcionar el programa (es lo que pide el enunciado). Si la GUI cambia la forma de ejecutarla, actualiza esa sección.
- Los diagramas ya están en `docs/diagramas.md`. Si la GUI termina con partes distintas a las del diagrama de arquitectura, ajústalo.

## 7. Lista de verificación

- [ ] Agregar tarea con validación y mensajes de error.
- [ ] Tabla de pendientes que se refresca sola.
- [ ] Atender siguiente / completar / buscar / cambiar prioridad.
- [ ] (Opcional) Dibujos del heap y del AVL.
- [ ] `python main.py` abre todo sin errores.
- [ ] Pull Request de `gui` a `main`.
