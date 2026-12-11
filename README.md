# Gestor de Tareas con Montículos y Árboles AVL

Proyecto final · **Análisis y Diseño de Algoritmos I** · Universidad del Valle

Sistema de gestión de tareas que usa un **montículo binario (MaxHeap)** para atender siempre la tarea más urgente y un **árbol AVL** para buscar cualquier tarea por su identificador en O(log n). Ambas estructuras están implementadas desde cero en Python.

## Integrantes

| Nombre | Rol |
|---|---|
| Esteban Granada Salamanca | _por definir_ |
| Ricardo David Hallado | _por definir_ |

## Requisitos

- Python 3.9 o superior
- Tkinter (viene incluido con Python en Windows y macOS; en Linux: `sudo apt install python3-tk`)
- No se necesitan librerías externas

## Cómo ejecutar

```bash
git clone https://github.com/estebangranadasala/proyecto_ada_1.git
cd proyecto_ada_1
python main.py
```

## Cómo correr las pruebas

```bash
python -m unittest -v
```

## Uso

_(capturas de la GUI y explicación de cada botón)_

## Estructuras de datos

- **MaxHeap** (`gestor_tareas/heap.py`): ...
- **Árbol AVL** (`gestor_tareas/avl.py`): ...

### Regla de prioridad

1. Alta > media > baja.
2. Si empatan, gana la fecha de vencimiento más cercana.
3. Si siguen empatadas, gana la que llegó primero.

## Complejidad

| Operación | Heap | AVL | Sistema |
|---|---|---|---|
| Agregar tarea | O(log n) | O(log n) | O(log n) |
| Ver la más prioritaria | O(1) | — | O(1) |
| Atender la más prioritaria | O(log n) | O(log n) | O(log n) |
| Completar tarea por ID | O(log n) | O(log n) | O(log n) |
| Buscar por ID | — | O(log n) | O(log n) |

## Estructura del proyecto

```
proyecto_ada_1/
├── main.py                 # punto de entrada
├── gestor_tareas/          # núcleo (backend)
│   ├── tarea.py            # modelo Tarea + clave de prioridad
│   ├── heap.py             # MaxHeap con mapa id -> posición
│   ├── avl.py              # árbol AVL por id
│   ├── gestor.py           # GestorTareas: une heap + AVL (contrato con la GUI)
│   └── gestor_falso.py     # versión simple para desarrollar la GUI en paralelo
├── gui/
│   └── app.py              # interfaz Tkinter
├── tests/                  # pruebas de inserción, eliminación, indexación y equilibrio
└── docs/                   # plan de trabajo y diagramas
```

## Documentación

- [Plan de trabajo](docs/plan_de_trabajo.md)
- [Diagramas](docs/diagramas.md)
