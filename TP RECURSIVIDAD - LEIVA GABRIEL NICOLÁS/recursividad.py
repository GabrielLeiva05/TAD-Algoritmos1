from linkedlist import *
from mystack import *

def print_listas(lista):
    elementoLista = lista.head
    longitudLista = length(lista)
    for n in range (longitudLista):
        print("[",elementoLista.value, end="]")
        elementoLista = elementoLista.nextNode
    print("\n")

def fibonacci(numero):
    if numero == 0:
        return 0
    if numero == 1:
        return 1
    numero_fibonacci = fibonacci(numero-1) + fibonacci(numero-2)
    return numero_fibonacci

def suma_enteros(numero):
    if numero == 0:
        return 0
    suma_primeros_n_enteros = 0
    suma_primeros_n_enteros += numero + suma_enteros(numero-1)
    return suma_primeros_n_enteros

def suma_enteros_pares(numero):
    if numero %2 != 0:
        return "Error, el número n es impar. Ingrese un número par mayores o iguales a 2."
    if numero == 2:
        return 2
    suma_a_retornar = 0
    suma_a_retornar += numero + suma_enteros_pares(numero-2)
    return suma_a_retornar

def move(lista, posicion_original, posicion_destino):
    valor_a_mover = access(lista, posicion_original)
    delete(lista, valor_a_mover)
    insert(lista, valor_a_mover, posicion_destino)
    return lista

def ordenar_lista(lista):
    nodo_actual = lista.head
    if nodo_actual == None:
        return lista
    if nodo_actual.nextNode == None:
        return lista
    
    posicion_minimo = 0
    valor_posicion_minimo = nodo_actual.value
    
    for i in range(1, length(lista)):
        valor_actual = access(lista, i)
        if valor_actual <= valor_posicion_minimo:
            valor_posicion_minimo = valor_actual
            posicion_minimo = i
    
    if posicion_minimo != 0:
        move(lista, posicion_minimo, 0)
    
    lista2 = LinkedList()
    nodo_actual = lista.head.nextNode
    while nodo_actual != None:
        insert(lista2, nodo_actual.value, length(lista2))
        nodo_actual = nodo_actual.nextNode
    
    ordenar_lista(lista2)
    lista.head.nextNode = lista2.head
    
    return lista

def fibonacci_no_recursivo(numero):
    pila = LinkedList()
    resultados = LinkedList()
    
    while numero > 1:
        push(pila, numero)
        numero -= 1
    
    push(resultados, 0)
    push(resultados, 1)
    
    while length(pila) > 0:
        numero_actual = pop(pila)
        
        primer_numero = pop(resultados)
        segundo_numero = pop(resultados)
        
        resultado = primer_numero + segundo_numero
        
        push(resultados, primer_numero)
        push(resultados, resultado)
    
    return pop(resultados)