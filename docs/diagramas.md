# Diagramas del sistema

Diseño previo al desarrollo. Los diagramas están en Mermaid y GitHub los dibuja automáticamente.

## 1. Arquitectura

La GUI solo conoce a `GestorTareas`. El gestor coordina las dos estructuras, que comparten los mismos objetos `Tarea`.

```mermaid
flowchart TD
    U([Usuario]) --> GUI["GUI · Tkinter<br/>gui/app.py"]
    GUI -->|agregar, buscar, atender,<br/>completar, actualizar| G["GestorTareas<br/>gestor.py"]
    G -->|prioridad| H["MaxHeap<br/>heap.py"]
    G -->|id| A["AVL<br/>avl.py"]
    H -.misma referencia.-> T[("Tarea<br/>tarea.py")]
    A -.misma referencia.-> T
```

## 2. Diagrama de clases

```mermaid
classDiagram
    class Tarea {
        +int id
        +str descripcion
        +str prioridad
        +date vencimiento
        +int llegada
        +clave() tuple
    }
    class MaxHeap {
        +list~Tarea~ datos
        +dict posicion
        +insertar(tarea)
        +ver_maximo() Tarea
        +extraer_maximo() Tarea
        +eliminar(id) Tarea
        +actualizar(id)
        -_subir(i)
        -_bajar(i)
    }
    class NodoAVL {
        +Tarea tarea
        +NodoAVL izq
        +NodoAVL der
        +int altura
    }
    class AVL {
        +NodoAVL raiz
        +int tamano
        +list rotaciones
        +insertar(tarea)
        +buscar(id) Tarea
        +eliminar(id) Tarea
        +inorden() list
        -_balancear(nodo)
        -_rot_izq(nodo)
        -_rot_der(nodo)
    }
    class GestorTareas {
        +agregar(tarea)
        +buscar(id) Tarea
        +ver_siguiente() Tarea
        +atender_siguiente() Tarea
        +completar(id) Tarea
        +actualizar_prioridad(id, nueva)
        +pendientes_en_orden() list
        +todas_por_id() list
        +heap_como_lista() list
        +avl_raiz() NodoAVL
    }
    class App {
        <<GUI Tkinter>>
    }
    App --> GestorTareas : usa
    GestorTareas *-- MaxHeap
    GestorTareas *-- AVL
    AVL *-- NodoAVL
    MaxHeap o-- Tarea
    NodoAVL o-- Tarea
```

## 3. Secuencia: agregar tarea

```mermaid
sequenceDiagram
    actor U as Usuario
    participant GUI
    participant G as GestorTareas
    participant A as AVL
    participant H as MaxHeap
    U->>GUI: llena el formulario y pulsa "Agregar"
    GUI->>G: agregar(Tarea)
    G->>A: buscar(id)
    alt el id ya existe
        A-->>G: Tarea
        G-->>GUI: ValueError
        GUI-->>U: mensaje "id repetido"
    else id nuevo
        A-->>G: None
        G->>A: insertar(tarea) — rota si se desbalancea
        G->>H: insertar(tarea) — sift-up
        G-->>GUI: ok
        GUI-->>U: refresca tabla y dibujos
    end
```

## 4. Secuencia: completar tarea / atender siguiente

```mermaid
sequenceDiagram
    actor U as Usuario
    participant GUI
    participant G as GestorTareas
    participant A as AVL
    participant H as MaxHeap
    U->>GUI: "Completar" (id)
    GUI->>G: completar(id)
    G->>A: eliminar(id) — reemplaza por el next y rebalancea
    A-->>G: Tarea
    G->>H: eliminar(id) — usa posicion[id], O(log n)
    G-->>GUI: Tarea
    U->>GUI: "Atender siguiente"
    GUI->>G: atender_siguiente()
    G->>H: extraer_maximo() — sift-down
    H-->>G: Tarea más prioritaria
    G->>A: eliminar(tarea.id)
    G-->>GUI: Tarea
```

## 5. Ejemplo del enunciado

Tareas: 101 "Estudiar para el examen" (alta), 102 "Comprar útiles escolares" (media), 103 "Revisar correos electrónicos" (baja).

**MaxHeap** (por prioridad): la raíz es 101, la primera en atenderse.

```mermaid
flowchart TD
    h0["101 · alta<br/>posición 0"] --> h1["102 · media<br/>posición 1"]
    h0 --> h2["103 · baja<br/>posición 2"]
```

**AVL** (por id): al insertar 101, 102 y 103 en orden queda cargado a la derecha y se hace una rotación **RR en 101**. La raíz queda en 102, y buscar cualquier id toma a lo sumo 2 comparaciones.

```mermaid
flowchart TD
    a0["102"] --> a1["101"]
    a0 --> a2["103"]
```

## 6. Complejidad de las operaciones

| Operación | MaxHeap | AVL | GestorTareas |
|---|---|---|---|
| Agregar tarea | O(log n) | O(log n) | O(log n) |
| Ver la más prioritaria | O(1) | — | O(1) |
| Atender la más prioritaria | O(log n) | O(log n) | O(log n) |
| Completar tarea por id | O(log n) | O(log n) | O(log n) |
| Actualizar prioridad | O(log n) | O(log n) | O(log n) |
| Buscar por id | — | O(log n) | O(log n) |
