from linkedlist import *

def crear_empleados(nombre, edad, legajo): 
    return Empleado(nombre, edad, legajo)

def print_listas(lista):
    elementoLista = lista.head
    longitudLista = length(lista)
    for n in range (longitudLista):
        print("[",elementoLista.value, end="]")
        elementoLista = elementoLista.nextNode
    print("\n")

def print_lista_empleados(lista):
    elementoLista = lista.head
    while elementoLista != None:
        print("[",elementoLista.value.nombre, elementoLista.value.edad, elementoLista.value.nroLegajo, end="]")
        elementoLista = elementoLista.nextNode
    print("\n")

def agregar_elems_al_final(L, element):
    nodoNuevo = Node()
    nodoNuevo.value = element
    currentNode = L.head
    
    if L.head == None:
        L.head = nodoNuevo
        return
    
    while currentNode.nextNode != None:
        currentNode = currentNode.nextNode
    currentNode.nextNode = nodoNuevo
    return

def punto1():
    # a)
    listA = LinkedList()    # 24, 45, 3, 67, 89, 345, 54, 22, 3, 678
    listB = LinkedList()    # 46, 34, 64, 59, 12, 15, 234, 567, 12, 33
    add(listA, 24)
    add(listA, 45)
    add(listA, 3)
    add(listA, 67)
    add(listA, 89)
    add(listA, 345)
    add(listA, 54)
    add(listA, 22)
    add(listA, 3)
    add(listA, 678)
    
    add(listB, 46)
    add(listB, 34)
    add(listB, 64)
    add(listB, 59)
    add(listB, 12)
    add(listB, 15)
    add(listB, 234)
    add(listB, 567)
    add(listB, 12)
    add(listB, 33)
    
    print("La lista A es: ")
    print_listas(listA)
    print("La lista B es: ")
    print_listas(listB)
    # b)
    listC = LinkedList()
    currentNodeA = listA.head
    currentNodeB = listB.head
    
    while currentNodeA != None and currentNodeB != None:
        valorA = currentNodeA.value
        valorB = currentNodeB.value
        add(listC, valorA)
        add(listC, valorB)
        currentNodeA = currentNodeA.nextNode
        currentNodeB = currentNodeB.nextNode
    
    print("La lista C es: ")
    print_listas(listC)
    # c)
    currentNodeA2 = listA.head
    while currentNodeA2 != None:
        if (currentNodeA2.value) %2 == 0:
            valorC = currentNodeA2.value
            delete(listC, valorC)
        currentNodeA2 = currentNodeA2.nextNode
    
    print("La lista C después de sacar los valores pares de A es: ")
    print_listas(listC)
    # d)
    listD = LinkedList()
    currentNodeC = listC.head
    
    while currentNodeC != None:
        if currentNodeC.value %2 != 0:
            add(listD, currentNodeC.value)
        currentNodeC = currentNodeC.nextNode
    
    print("La lista D es: ")
    print_listas(listD)
    
    punteroIndiceA = listA.head
    # e)
    while punteroIndiceA != None:
        valorActual = punteroIndiceA.value
        punteroRecorrerA = punteroIndiceA.nextNode
        while punteroRecorrerA != None:
            if valorActual == punteroRecorrerA.value:
                delete(listA, punteroRecorrerA.value)
            punteroRecorrerA = punteroRecorrerA.nextNode
        punteroIndiceA = punteroIndiceA.nextNode
    
    punteroIndiceB = listB.head
    while punteroIndiceB != None:
        valorActualB = punteroIndiceB.value
        if valorActualB >= 50 and valorActualB <= 100:
            agregar_elems_al_final(listA, valorActualB)
        punteroIndiceB = punteroIndiceB.nextNode
    
    print("La lista A después de eliminar los repetidos y agregar elems de B que están entre 50 y 100 es: ")
    print_listas(listA)

punto1()

class Empleado:
    def __init__(self, nombre, edad, nroLegajo):
        self.nombre = nombre
        self.edad = edad
        self.nroLegajo = nroLegajo

def punto2y3():
    # 2)
    listaEmpleados = LinkedList()
    empleado1 = crear_empleados("Eduardo Ángel", 34, 2)
    empleado2 = crear_empleados("Juan Carlos", 23, 5)
    empleado3 = crear_empleados("Luis Esteban", 32, 7)
    empleado4 = crear_empleados("Juan Carlos", 23, 5)
    empleado5 = crear_empleados("Pedro Augusto", 40, 9)
    empleado6 = crear_empleados("Luis Esteban", 32, 7)
    empleado7 = crear_empleados("Pedro César", 45, 8)
    empleado8 = crear_empleados("Eduardo Ángel", 34, 2)
    empleado9 = crear_empleados("Luis Esteban", 32, 7)
    
    add(listaEmpleados, empleado1)
    add(listaEmpleados, empleado2)
    add(listaEmpleados, empleado3)
    add(listaEmpleados, empleado4)
    add(listaEmpleados, empleado5)
    add(listaEmpleados, empleado6)
    add(listaEmpleados, empleado7)
    add(listaEmpleados, empleado8)
    add(listaEmpleados, empleado9)
    
    print("La lista de empleados es: ")
    print_lista_empleados(listaEmpleados)
    
    # 3)
    # a)
    currentNode = listaEmpleados.head
    while currentNode != None:
        currentNode2 = currentNode.nextNode
        while currentNode2 != None:
            if currentNode.value.nroLegajo == currentNode2.value.nroLegajo:
                delete(listaEmpleados,currentNode.value)
            currentNode2 = currentNode2.nextNode
        currentNode = currentNode.nextNode
    
    # b)
    punteroEmpleados = listaEmpleados.head
    empleadoNuevo = crear_empleados("Ernesto Andrés", 55, 6)
    while punteroEmpleados != None:
        if punteroEmpleados.value.nroLegajo == 7:
            posAnteriorLegajo7 = search(listaEmpleados, punteroEmpleados.value)
            insert(listaEmpleados, empleadoNuevo, posAnteriorLegajo7)
        punteroEmpleados = punteroEmpleados.nextNode
    
    # c) # Agregamos el elemento con legajo 9 adelante del elemento con legajo 8.
    punteroEmpleados2 = listaEmpleados.head
    while punteroEmpleados2 != None:
        if punteroEmpleados2.value.nroLegajo == 8:
            posAnteriorLegajo9 = search(listaEmpleados, punteroEmpleados2.value)
            insert(listaEmpleados, punteroEmpleados2.value, posAnteriorLegajo9)
        punteroEmpleados2 = punteroEmpleados2.nextNode
    punteroEmpleados3 = listaEmpleados.head
    
    # Luego, borramos el elemento duplicado 
    while punteroEmpleados3 != None:
        currentNode2 = punteroEmpleados3.nextNode
        while currentNode2 != None:
            if punteroEmpleados3.value.nroLegajo == currentNode2.value.nroLegajo:
                delete(listaEmpleados,punteroEmpleados3.value)
            currentNode2 = currentNode2.nextNode
        punteroEmpleados3 = punteroEmpleados3.nextNode
    
    print("La lista de empleados resultante es: ")
    print_lista_empleados(listaEmpleados)

punto2y3()