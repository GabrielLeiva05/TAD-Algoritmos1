from linkedlist import *

def enqueue(Q, element):
    add(Q, element)
    return

def dequeue(Q):
    elemento_a_retornar = None
    nodo_actual = Q.head
    if nodo_actual == None:      # Verifico si la cola está vacía
        return None
    
    if nodo_actual.nextNode == None:         # Verifico si la cola tiene un solo elemento
        elemento_a_retornar = nodo_actual.value
        nodo_actual.value = None
        return elemento_a_retornar
    
    nodo_previo = None
    while nodo_actual != None:                  # Recorro la cola hasta llegar al último elemento, lo guardo para devolverlo
        if nodo_actual.nextNode == None:        # y luego hago que el nodo previo apunte a None
            elemento_a_retornar = nodo_actual.value
            nodo_previo.nextNode = None
        nodo_previo = nodo_actual
        nodo_actual = nodo_actual.nextNode
    
    return elemento_a_retornar