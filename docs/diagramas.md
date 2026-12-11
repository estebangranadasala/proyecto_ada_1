# Diagramas

Antes de programar hicimos estos diagramas para definir cómo se organiza la aplicación y cómo se comunican sus partes.

## Arquitectura

Muestra las capas del sistema. La interfaz solo se comunica con `GestorTareas`, y el gestor es el que maneja el montículo y el árbol AVL. Las dos estructuras guardan las mismas tareas.

```mermaid
flowchart TD
    U([Usuario]) --> GUI["Interfaz (Tkinter)<br/>gui/app.py"]
    GUI --> G["GestorTareas<br/>gestor.py"]
    G -->|por prioridad| H["MaxHeap<br/>heap.py"]
    G -->|por id| A["AVL<br/>avl.py"]
    H --> T[("Tarea<br/>tarea.py")]
    A --> T
```

## Clases

Atributos y métodos principales de cada clase y la relación entre ellas.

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
        +list datos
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
        interfaz Tkinter
    }
    App --> GestorTareas
    GestorTareas *-- MaxHeap
    GestorTareas *-- AVL
    AVL *-- NodoAVL
    MaxHeap o-- Tarea
    NodoAVL o-- Tarea
```

## Agregar una tarea

Pasos que se siguen cuando el usuario agrega una tarea. Primero se revisa en el AVL que el id no exista y después se inserta en las dos estructuras.

```mermaid
sequenceDiagram
    actor U as Usuario
    participant GUI
    participant G as GestorTareas
    participant A as AVL
    participant H as MaxHeap
    U->>GUI: Agregar tarea
    GUI->>G: agregar(tarea)
    G->>A: buscar(id)
    alt el id ya existe
        A-->>G: tarea
        G-->>GUI: error
        GUI-->>U: mensaje de id repetido
    else id nuevo
        A-->>G: None
        G->>A: insertar(tarea) y rebalancear
        G->>H: insertar(tarea) y subir
        G-->>GUI: ok
        GUI-->>U: actualiza la tabla
    end
```

## Completar y atender tareas

Al completar una tarea se elimina por su id de las dos estructuras. Al atender la siguiente se saca la raíz del montículo y luego se borra del AVL.

```mermaid
sequenceDiagram
    actor U as Usuario
    participant GUI
    participant G as GestorTareas
    participant A as AVL
    participant H as MaxHeap
    U->>GUI: Completar (id)
    GUI->>G: completar(id)
    G->>A: eliminar(id)
    A-->>G: tarea
    G->>H: eliminar(id)
    G-->>GUI: tarea
    U->>GUI: Atender siguiente
    GUI->>G: atender_siguiente()
    G->>H: extraer_maximo()
    H-->>G: tarea con mayor prioridad
    G->>A: eliminar(tarea.id)
    G-->>GUI: tarea
```

## Ejemplo del enunciado

Las tres tareas del enunciado: 101 "Estudiar para el examen" (alta), 102 "Comprar útiles escolares" (media) y 103 "Revisar correos electrónicos" (baja).

En el montículo la raíz es la 101 porque tiene la prioridad más alta.

```mermaid
flowchart TD
    h0["101 alta<br/>posición 0"] --> h1["102 media<br/>posición 1"]
    h0 --> h2["103 baja<br/>posición 2"]
```

En el AVL, al insertar 101, 102 y 103 en ese orden el árbol se carga a la derecha y se hace una rotación RR en 101, así que la raíz queda en 102.

```mermaid
flowchart TD
    a0["102"] --> a1["101"]
    a0 --> a2["103"]
```

## Complejidad

| Operación | MaxHeap | AVL | Total |
|---|---|---|---|
| Agregar tarea | O(log n) | O(log n) | O(log n) |
| Ver la más prioritaria | O(1) | - | O(1) |
| Atender la más prioritaria | O(log n) | O(log n) | O(log n) |
| Completar tarea por id | O(log n) | O(log n) | O(log n) |
| Actualizar prioridad | O(log n) | O(log n) | O(log n) |
| Buscar por id | - | O(log n) | O(log n) |
