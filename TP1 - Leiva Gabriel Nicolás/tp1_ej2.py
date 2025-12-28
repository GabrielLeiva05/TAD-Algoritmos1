from algo1 import *
from random import *

array1 = Array(3,0)
array2 = Array(3,0)
array3 = Array(len(array2),0)

def inicializar_vector(array):
    for i in range(len(array)):
        array[i] = randint(0,10)
    return

def verificar_dimension(array1, array2, array3):
    if len(array1) == len(array2):
        for k in range (0, len(array1)):
            array3[k]= (array1[k] + array2[k])
        imprimir_arrays(array3)
        norma_arrays(array3)
    else:
        print("Los vectores no tienen la misma dimensión.")
    return

def norma_arrays(array):
    norma_cuadrada = 0
    for n in range (0, len(array)):
        norma_cuadrada = norma_cuadrada + array[n] * array[n]
    print ("La norma cuadrada del vector resultante es: ", norma_cuadrada)
    return

def imprimir_arrays(array):
    print("El vector resultado es: ", array)
    return

inicializar_vector(array1)
inicializar_vector(array2)
print("El vector 1 es: ",array1,", el 2: ", array2)
verificar_dimension(array1, array2, array3)
