from linkedlist import *
from bheap import *

def print_listas(lista):
    elementoLista = lista.head
    longitudLista = length(lista)
    for n in range (longitudLista):
        print("[",elementoLista.value, end="]")
        elementoLista = elementoLista.nextNode
    print("\n")

def quick_sort(L):
    sublista = LinkedList()
    sublista = quick_sortR(L, sublista)
    
    L.head = None
    nodo_actual = sublista.head
    while nodo_actual != None:
        add(L, nodo_actual.value)
        nodo_actual = nodo_actual.nextNode
    return L

def quick_sortR(lista, sublista):
    sublista_menor = LinkedList()
    sublista_mayor = LinkedList()
    longitud_lista = length(lista)
    if longitud_lista > 1:
        pivote = lista.head
        nodo_actual = lista.head
        
        while nodo_actual != None:
            if pivote.value > nodo_actual.value:
                add(sublista_menor, nodo_actual.value)
            else:
                add(sublista_mayor, nodo_actual.value)
            nodo_actual = nodo_actual.nextNode
        quick_sortR(sublista_menor, sublista)
        quick_sortR(sublista_mayor, sublista)
    elif lista.head != None:
        add(sublista, lista.head.value)
    return sublista

def merge(sublista1, sublista2):
    lista_mezclada = LinkedList()
    i = 0
    j = 0
    longitud_sublista1 = length(sublista1)
    longitud_sublista2 = length(sublista2)
    
    while i < longitud_sublista1 and j < longitud_sublista2:
        if access(sublista1, i) <= access(sublista2, j):
            insert(lista_mezclada, access(sublista1, i), length(lista_mezclada))
            i += 1
        else:
            insert(lista_mezclada, access(sublista2, j), length(lista_mezclada))
            j += 1
    
    while i < longitud_sublista1:
        insert(lista_mezclada, access(sublista1, i), length(lista_mezclada))
        i += 1
    
    while j < longitud_sublista2:
        insert(lista_mezclada, access(sublista2, j), length(lista_mezclada))
        j += 1
    
    return lista_mezclada

def merge_sort(L):
    if length(L) <= 1:
        return L
    
    mitad_longitud_lista = length(L) // 2
    sublista_izquierda = LinkedList()
    sublista_derecha = LinkedList()
    
    for i in range(mitad_longitud_lista):
        insert(sublista_izquierda, access(L, i), length(sublista_izquierda))
    for i in range(mitad_longitud_lista, length(L)):
        insert(sublista_derecha, access(L, i), length(sublista_derecha))
    
    sublista_izquierda_ordenada = merge_sort(sublista_izquierda)
    sublista_derecha_ordenada = merge_sort(sublista_derecha)
    
    return merge(sublista_izquierda_ordenada, sublista_derecha_ordenada)

def heap_sortR(BH, L, tamaño):
    k = delMax(BH)
    linkedlist.add(L, k)
    shiftDown(BH, 1)
    if tamaño > 1:
        heap_sortR(BH, L, tamaño-1)

def heap_sort(L):
    if L.head != None:
        BH = Bheap()
        heapify(BH, L)
        L.head = None
        heap_sortR(BH, L, linkedlist.length(BH.bheaplist))
    return L