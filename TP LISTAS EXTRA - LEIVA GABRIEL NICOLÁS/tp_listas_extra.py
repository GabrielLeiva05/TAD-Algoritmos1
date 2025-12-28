from linkedlist import *
from algo1 import *
from random import *

class FechaIngreso:
    def __init__(self, dia, mes, anio):
        self.dia = dia
        self.mes = mes
        self.anio = anio

class Empleado:
    def __init__(self, nombre, edad, nroLegajo, fechaIngreso):
        self.nombre = nombre
        self.edad = edad
        self.nroLegajo = nroLegajo
        self.fechaIngreso = fechaIngreso

nombres = Array(10, "")
nombres[0] = "Juan"
nombres[1] = "Pedro"
nombres[2] = "Raúl"
nombres[3] = "Gabriel"
nombres[4] = "Nicolás"
nombres[5] = "Martín"
nombres[6] = "José"
nombres[7] = "María"
nombres[8] = "Juana"
nombres[9] = "Mercedes"

lista_empleados = LinkedList()

def print_lista_empleados(lista):
    elementoLista = lista.head
    while elementoLista != None:
        print("[",elementoLista.value.nombre, elementoLista.value.edad, elementoLista.value.nroLegajo, 
              "[",elementoLista.value.fechaIngreso.dia, ", ",elementoLista.value.fechaIngreso.mes, ", ",elementoLista.value.fechaIngreso.anio, "]" , end="]")
        elementoLista = elementoLista.nextNode
    print("\n")

def asignar_nombre(nombres):
    indice = randint(0,9)
    return nombres[indice]

def asignar_edad():
    edad = randint(20,70)
    return edad

def asignar_nroLegajo(lista):
    legajo = randint(1,1000)
    nodo_actual = lista.head
    if lista.head == None:
        return legajo
    while nodo_actual != None:
        if nodo_actual.value.nroLegajo == legajo:
            legajo = randint(1, 1000)
        nodo_actual = nodo_actual.nextNode
    return legajo

def asignar_fecha_de_ingreso(edad):
    anio = 2025 - (edad - 20)
    fecha = FechaIngreso(randint(1,31), randint(1,12), anio)
    return fecha

def generar_empleados(nombre, edad, nroLegajo, fechaIngreso):
    empleado = Empleado(nombre, edad, nroLegajo, fechaIngreso)
    return empleado

def asignar_empleados_listas(lista, empleado):
    add(lista, empleado)
    return

def ordenar_lista_por_legajo(lista):
    nodo_actual = lista.head
    if nodo_actual == None:
        return None
    
    while nodo_actual != None:
        nodo_siguiente = nodo_actual.nextNode
        while nodo_siguiente != None:
            if nodo_actual.value.nroLegajo > nodo_siguiente.value.nroLegajo:
                nodo_transicion = nodo_actual.value
                nodo_actual.value = nodo_siguiente.value
                nodo_siguiente.value = nodo_transicion
            nodo_siguiente = nodo_siguiente.nextNode
        nodo_actual = nodo_actual.nextNode
    return

def eliminar_5_empleados(lista):
    for i in range(5):
        delete(lista, lista.head.value)
    return

for i in range(15):
    nombre = asignar_nombre(nombres)
    edad = asignar_edad()
    nroLegajo = asignar_nroLegajo(lista_empleados)
    fecha_de_ingreso = asignar_fecha_de_ingreso(edad)
    empleado = generar_empleados(nombre, edad, nroLegajo, fecha_de_ingreso)
    asignar_empleados_listas(lista_empleados, empleado)

print_lista_empleados(lista_empleados)
eliminar_5_empleados(lista_empleados)
print_lista_empleados(lista_empleados)