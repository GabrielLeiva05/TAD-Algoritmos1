class PriorityQueue:
    head = None

class PriorityNode:
    value = None
    nextNode = None
    priority = None

def enqueue_priority(Q,element,priority):
    nodo_nuevo = PriorityNode()
    nodo_nuevo.value = element
    nodo_nuevo.priority = priority
    nodo_actual = Q.head
    
    if nodo_actual == None:             # Verifico si la cola está vacía y agrego el nuevo nodo
        Q.head = nodo_nuevo
        return 0
    
    if nodo_nuevo.priority > nodo_actual.priority:      # Si la prioridad del nuevo nodo es mayor a la del head se agrega antes.
        nodo_nuevo.nextNode = Q.head
        Q.head = nodo_nuevo
        return 0
    
    nodo_previo = None
    contador = 0
    
    while nodo_actual != None:
        if nodo_actual.priority < nodo_nuevo.priority:     # Cuando la prioridad del nodo nuevo sea mayor o igual al nodo actual, se agrega el nodo nuevo
            nodo_previo.nextNode = nodo_nuevo
            nodo_nuevo.nextNode = nodo_actual
            return contador
        nodo_previo = nodo_actual
        nodo_actual = nodo_actual.nextNode
        contador = contador + 1
    nodo_previo.nextNode = nodo_nuevo   # Si se llega al final se inserta al final.
    return contador

def dequeue_priority(Q):
    nodo_actual = Q.head
    if nodo_actual == None:
        return None
    
    nodo_previo = None
    nodo_mayor_prioridad = Q.head
    nodo_previo_mayor_prioridad = None
    while nodo_actual != None:
        if nodo_actual.priority > nodo_mayor_prioridad.priority:     # Cuando encuentre un nodo con mayor prioridad al actual lo actualizo
            nodo_mayor_prioridad = nodo_actual
            nodo_previo_mayor_prioridad = nodo_previo
        nodo_previo = nodo_actual
        nodo_actual = nodo_actual.nextNode
    if nodo_previo_mayor_prioridad == None:     # Hago que el nodo actual apunte al siguiente, si la mayor prioridad es el primero
        Q.head = nodo_mayor_prioridad.nextNode      # Si es otro que no sea el head, el previo al de mayor prioridad apuntará al sig. de mayor prioridad.
    else:
        nodo_previo_mayor_prioridad.nextNode = nodo_mayor_prioridad.nextNode
    return nodo_mayor_prioridad.value
