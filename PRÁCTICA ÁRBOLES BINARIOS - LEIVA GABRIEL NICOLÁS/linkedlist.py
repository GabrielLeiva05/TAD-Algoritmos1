class LinkedList:
    head = None

class Node:
    value = None
    nextNode = None

def add(L, element):
    currentNode = L.head
    nodoNuevo = Node()
    nodoNuevo.value = element
    
    if currentNode == None: # si la lista está vacía, el head será el nodo creado
        L.head = nodoNuevo
    else:   # si la lista no está vacía, hacemos que el siguiente al nodo creado apunte al actual y luego asignamos como head al creado.
        nodoNuevo.nextNode = currentNode
        L.head = nodoNuevo
    return

def search(L, element):
    currentNode = L.head
    contador = 0
    
    while currentNode != None:
        
        if currentNode.value == element:    # se fija si el valor del nodo actual es el que estamos buscando, si es así devuelve la pos.
            return contador
        else:
            currentNode = currentNode.nextNode  # si el nodo actual no tiene el valor que buscamos, intentamos con el siguiente.
            contador = contador + 1
    return None

def insert(L, element, position):
    currentNode = L.head
    contador = 1    # empieza en uno porque para la pos. 0 creamos una alternativa aparte.

    if position == 0:   # caso en el que la position = 0.
        add(L, element)
        return position
    
    if currentNode == None:     # se verifica que la lista no esté vacía. Si lo está, hay que usar add para agregar nodos.
        return None
    
    if position >= 1:   # caso en el que la position >= 1.
        nodoNuevo = Node()
        nodoNuevo.value = element
        while currentNode != None:
            if contador == position:
                nodoNuevo.nextNode = currentNode.nextNode   # hacemos que el siguiente nodo al creado apunte al nodo actual para que no se pierda.
                currentNode.nextNode = nodoNuevo    # hacemos que el anterior al nodo creado apunte al nuevo nodo para que se enlacen y no se pierdan.
                return position
            else:
                currentNode = currentNode.nextNode
                contador = contador + 1
    return None

def delete(L, element):
    currentNode = L.head
    previousNode = None
    contador = 0
    if currentNode == None:
        return None
    if currentNode.value == element:    # caso en el que quisiéramos borremos el head.
        L.head = currentNode.nextNode
        return contador
    while currentNode != None:
        
        if currentNode.value == element:
            previousNode.nextNode = currentNode.nextNode
            return contador
        
        previousNode = currentNode
        currentNode = currentNode.nextNode
        
        contador = contador + 1
    return None


def length(L):
    currentNode = L.head
    contador = 0
    
    while currentNode != None:
        currentNode = currentNode.nextNode
        contador = contador + 1
    
    return contador

def access(L, position):
    longitud = length(L)
    if position >= longitud:
        return None
    
    currentNode = L.head
    contador = 0
    while currentNode != None:
        if contador == position:
            return currentNode.value
        currentNode = currentNode.nextNode
        contador = contador + 1
    
    return

def update(L, element, position):
    longitud = length(L)
    if position >= longitud:
        return None
    
    currentNode = L.head
    contador = 0
    while currentNode != None:
        if contador == position:
            currentNode.value = element
            return contador
        currentNode = currentNode.nextNode
        contador = contador + 1
    
    return