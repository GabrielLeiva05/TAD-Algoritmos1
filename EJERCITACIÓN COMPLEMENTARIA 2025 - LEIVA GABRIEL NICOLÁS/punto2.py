from linkedlist import * 

def imprimir_subconjuntos(subconjuntos):
    nodo_actual = subconjuntos.head
    while nodo_actual != None:
        subconjunto_individual = nodo_actual.value
        valores_subconjunto = subconjunto_individual.head
        print("{", end=' ')
        while valores_subconjunto != None:
            if valores_subconjunto.nextNode != None:
                print(valores_subconjunto.value, end=', ')
            else:
                print(valores_subconjunto.value, end=' ')
            valores_subconjunto = valores_subconjunto.nextNode
        print("}\n")
        nodo_actual = nodo_actual.nextNode

def copiar_listas(lista):
    nueva_lista = LinkedList()
    longitud_lista = length(lista)
    for i in range(longitud_lista-1, -1, -1):
        add(nueva_lista, access(lista, i))
    return nueva_lista

def subset(lista):
    if length(lista) == 0:
        conjunto_vacio = LinkedList()
        lista_resultado = LinkedList()
        add(lista_resultado, conjunto_vacio)
        return lista_resultado
    primer_elemento = access(lista, 0)
    resto_de_elementos = LinkedList()
    for i in range(1, length(lista)):
        add(resto_de_elementos, access(lista, length(lista) - i))
    
    subconjuntos_sin_elementos = subset(resto_de_elementos)
    subconjuntos_con_elementos = LinkedList()
    
    nodo_actual = subconjuntos_sin_elementos.head
    while nodo_actual != None:      ## en este paso a cada subconjunto lo vamos a duplicar y le agregamos otro elemento.
        subconjunto = nodo_actual.value
        copia_de_la_lista = copiar_listas(subconjunto)
        add(copia_de_la_lista, primer_elemento)
        add(subconjuntos_con_elementos, copia_de_la_lista)
        nodo_actual = nodo_actual.nextNode
    
    lista_final = LinkedList()
    nodo_actual = subconjuntos_sin_elementos.head
    while nodo_actual != None:
        add(lista_final, nodo_actual.value)
        nodo_actual = nodo_actual.nextNode
    nodo_actual = subconjuntos_con_elementos.head
    while nodo_actual != None:
        add(lista_final, nodo_actual.value)
        nodo_actual = nodo_actual.nextNode
    return lista_final

lista_prueba = LinkedList()
add(lista_prueba, 1)
add(lista_prueba, 2)
add(lista_prueba, 3)

subconjuntos = subset(lista_prueba)
imprimir_subconjuntos(subconjuntos)