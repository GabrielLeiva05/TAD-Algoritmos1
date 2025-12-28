from algo1 import * 
from set import *
from random import *

def inicializar_vector(array):
    for i in range(len(array)):
        array[i] = randint(0,10)
    return

array=Array(3, 0)
inicializar_vector(array)
nuevo_array=create_set(array)
print("El array nuevo es: ",nuevo_array)

array2 = Array(5,0)
inicializar_vector(array2)
hay_duplicado = check_duplicates(array2)
print("Hay elementos duplicados: ",hay_duplicado)

array_union =union(array, array2)
print ("La unión entre estos dos arrays es: ", array_union)


array_interseccion = interseccion(array, array2)
print ("La intersección entre estos dos arrays es: ", array_interseccion)

array_diferencia = diferencia(array, array2)
print("La diferencia de estos dos arrays es: ", array_diferencia)