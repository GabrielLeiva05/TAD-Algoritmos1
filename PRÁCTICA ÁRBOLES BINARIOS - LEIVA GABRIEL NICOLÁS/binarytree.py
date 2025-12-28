from linkedlist import *
from myqueue import *

class BinaryTree:
    root=None

class BinaryTreeNode:
    key=None
    value=None
    leftnode=None
    rightnode=None
    parent=None

def search_node(node, element):
    if node == None:        # (caso base 1)si el nodo está vacío retorna none.
        return None
    
    if node.value == element:       # (caso base 2)si el valor del nodo es igual al elemento, devolvemos el nodo.
        return node
    
    nodo_izquierda = search_node(node.leftnode, element)    # buscamos a la izquierda del root el nodo con ese elemento, si se encuentra es distinto de none y retorna el nodo
    if nodo_izquierda != None:
        return nodo_izquierda
    
    nodo_derecha = search_node(node.rightnode, element)     # buscamos a la derecha del root el nodo con ese elemento, si se encuentra es distinto de none y retorna el nodo
    if nodo_derecha != None:
        return nodo_derecha

def search(B, element):
    nodo = search_node(B.root, element)
    if nodo == None:
        return None
    else:
        return nodo.key

def insertR(node, element, key):
    if key < node.key:
        if node.leftnode == None:
            nodo_nuevo = BinaryTreeNode()
            nodo_nuevo.value = element
            nodo_nuevo.key = key
            nodo_nuevo.parent = node
            node.leftnode = nodo_nuevo
            return key
        else:
            return insertR(node.leftnode, element, key)
    
    if key > node.key:
        if node.rightnode == None:
            nodo_nuevo = BinaryTreeNode()
            nodo_nuevo.value = element
            nodo_nuevo.key = key
            nodo_nuevo.parent = node
            node.rightnode = nodo_nuevo
            return key
        else:
            return insertR(node.rightnode, element, key)
    
    if key == node.key:
        return None

def insert(B, element, key):
    raiz = B.root
    if raiz == None:                    # (caso base) el arbol está vacío 
        nodo_nuevo = BinaryTreeNode()
        nodo_nuevo.value = element
        nodo_nuevo.key = key
        B.root = nodo_nuevo
        return key
    insertR(B.root, element, key)
    return

def eliminar_segun_caso(B, nodo):
    key_nodo = nodo.key
    
    # caso en el que el nodo a eliminar sea el root
    if nodo.parent == None and nodo.leftnode == None and nodo.rightnode == None:
        B.root = None
        return key_nodo
    
    # caso en el que el nodo sea una hoja
    if nodo.leftnode == None and nodo.rightnode == None:
        if nodo.parent.leftnode == nodo:
            nodo.parent.leftnode = None
            return key_nodo
        else:
            nodo.parent.rightnode = None
        return key_nodo
    
    # caso en el que tenga un hijo menor
    # caso en que el nodo tiene un solo hijo (izquierdo)
    if nodo.leftnode != None and nodo.rightnode == None:
        if nodo.parent.leftnode == nodo:
            nodo.parent.leftnode = nodo.leftnode
        else:
            nodo.parent.rightnode = nodo.leftnode
        nodo.leftnode.parent = nodo.parent
        return key_nodo

    # caso en que el nodo tiene un solo hijo (derecho)
    if nodo.leftnode == None and nodo.rightnode != None:
        if nodo.parent.leftnode == nodo:
            nodo.parent.leftnode = nodo.rightnode
        else:
            nodo.parent.rightnode = nodo.rightnode
        nodo.rightnode.parent = nodo.parent
        return key_nodo
    
    # caso en el que tenga dos hijos
    if nodo.leftnode != None and nodo.rightnode != None:
        nodo_sucesor = nodo.rightnode
        # vamos a buscar el nodo con key más chica dentro de los que tienen la mayor key.
        while nodo_sucesor.leftnode != None:
            nodo_sucesor = nodo_sucesor.leftnode
        
        nodo.value = nodo_sucesor.value
        nodo.key = nodo_sucesor.key
        
        # desvinculo el nodo sucesor del árbol
        if nodo_sucesor.parent.leftnode == nodo_sucesor:
            nodo_sucesor.parent.leftnode = nodo_sucesor.rightnode
        else:
            nodo_sucesor.parent.rightnode = nodo_sucesor.rightnode
        
        if nodo_sucesor.rightnode != None:
            nodo_sucesor.rightnode.parent = nodo_sucesor.parent
        
        return key_nodo

def delete(B, element):
    nodo = search_node(B.root, element)
    if nodo == None:
        return None
    key_nodo = eliminar_segun_caso(B, nodo)
    return key_nodo

def search_node_by_key(node, key):
    if node == None:
        return None
    
    if node.key == key:
        return node
    
    nodo_izquierda = search_node_by_key(node.leftnode, key)
    if nodo_izquierda != None:
        return nodo_izquierda
    
    nodo_derecha = search_node_by_key(node.rightnode, key)
    if nodo_derecha != None:
        return nodo_derecha

def delete_key(B, key):
    nodo = search_node_by_key(B.root, key)
    if nodo == None:
        return None
    key_nodo = eliminar_segun_caso(B, nodo)
    return key_nodo

def access(B, key):
    nodo = search_node_by_key(B.root, key)
    if nodo == None:
        return None
    else:
        return nodo.value

def update(B, element, key):
    nodo = search_node_by_key(B.root, key)
    if nodo == None:
        return None
    else:
        nodo.value = element
        return nodo.key

def invertir_lista(lista):      # se usa en las de recorrer el árbol porque al hacer add, el primer nodo quedará último por como funciona el add.
    nodo_actual = lista.head
    nueva_lista = LinkedList()
    while nodo_actual != None:
        add(nueva_lista, nodo_actual.value)
        nodo_actual = nodo_actual.nextNode
    return nueva_lista

def traverseInOrderR(nodo, lista):
    if nodo != None:
        traverseInOrderR(nodo.leftnode, lista)
        add(lista, nodo.value)
        traverseInOrderR(nodo.rightnode, lista)

def traverseInOrder(B):
    raiz = B.root
    if raiz == None:
        return None
    lista = LinkedList()
    traverseInOrderR(B.root, lista)
    return invertir_lista(lista)

def traverseInPostOrderR(nodo, lista):
    if nodo != None:
        traverseInPostOrderR(nodo.leftnode, lista)
        traverseInPostOrderR(nodo.rightnode, lista)
        add(lista, nodo.value)

def traverseInPostOrder(B):
    raiz = B.root
    if raiz == None:
        return None
    lista = LinkedList()
    traverseInPostOrderR(B.root, lista)
    return invertir_lista(lista)

def traverseInPreorderR(nodo, lista):
    if nodo != None:
        add(lista, nodo.value)
        traverseInPreorderR(nodo.leftnode, lista)
        traverseInPreorderR(nodo.rightnode, lista)

def traverseInPreOrder(B):
    raiz = B.root
    if raiz == None:
        return None
    lista = LinkedList()
    traverseInPreorderR(B.root, lista)
    return invertir_lista(lista)

def dequeue_nodo(Q):
    nodo_actual = Q.head
    if nodo_actual == None:
        return None
    if nodo_actual.nextNode == None:
        Q.head = None
        return nodo_actual
    nodo_previo = None
    while nodo_actual.nextNode != None:
        nodo_previo = nodo_actual
        nodo_actual = nodo_actual.nextNode
    nodo_previo.nextNode = None
    return nodo_actual

def traverseBreadFirst(B):
    raiz = B.root
    if raiz == None:
        return None
    cola = LinkedList()
    valores_recorridos = LinkedList()
    enqueue(cola, B.root)
    while cola.head != None:
        nodo_lista = dequeue_nodo(cola).value
        enqueue(valores_recorridos, nodo_lista.value)
        if nodo_lista.leftnode != None:
            enqueue(cola, nodo_lista.leftnode)
        if nodo_lista.rightnode != None:
            enqueue(cola, nodo_lista.rightnode)
    return invertir_lista(valores_recorridos)