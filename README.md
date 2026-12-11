# Gestor de Tareas con Montículos y Árboles AVL

Proyecto final · Análisis y Diseño de Algoritmos I · Universidad del Valle

Gestor de tareas que usa un montículo binario (MaxHeap) para atender primero la tarea más prioritaria y un árbol AVL para buscar tareas por su identificador.

## Integrantes

| Nombre | Rol |
|---|---|
| Esteban Granada Salamanca | Backend: montículo, árbol AVL, gestor y pruebas |
| Ricardo David Hallado | Interfaz gráfica (GUI) y documentación |

## Cómo poner a funcionar el programa

### Requisitos

- Python 3.9 o superior.
- Tkinter, que viene incluido con Python en Windows y macOS. En Linux se instala con `sudo apt install python3-tk`.
- No se necesitan librerías externas.

### Ejecutar

```bash
git clone https://github.com/estebangranadasala/proyecto_ada_1.git
cd proyecto_ada_1
python main.py
```

En macOS o Linux puede ser `python3 main.py`.

### Correr las pruebas

```bash
python -m unittest -v
```

## Diseño

Los diagramas de arquitectura, clases y secuencia están en [docs/diagramas.md](docs/diagramas.md).
