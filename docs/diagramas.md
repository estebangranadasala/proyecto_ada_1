# Diagramas del sistema

> Los diagramas están en Mermaid; GitHub los dibuja automáticamente.

## 1. Arquitectura

```mermaid
flowchart TD
    U[Usuario] --> GUI[GUI · Tkinter<br/>gui/app.py]
    GUI --> G[GestorTareas<br/>gestor.py]
    G --> H[MaxHeap<br/>heap.py]
    G --> A[AVL<br/>avl.py]
    H --> T[(Tarea)]
    A --> T
```

## 2. Diagrama de clases

_Pendiente_

## 3. Secuencia: agregar tarea

_Pendiente_

## 4. Secuencia: completar tarea

_Pendiente_

## 5. Ejemplo del enunciado (101, 102, 103)

_Pendiente_
