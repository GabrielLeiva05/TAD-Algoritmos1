from algo1 import *

valor_minimo = 0
valor_intermedio = 0
valor_maximo = 0
numeros_reales = [0, 0, 0]

def ingresar_real(array):
    for n in range(0, 3):
        valor_solicitado = input_real("Ingrese un número real: ")
        array[n] = valor_solicitado
    return array

def comparar_valores(array, min, intermedio, max):
    min = max = array[0]
    intermedio = array[1]
    for n in range (0, 3):
        if array[n] > max :
            max = array[n]
        elif array[n] < min:
            min = array[n]
        elif array[n] != min and array[n] != max:
            intermedio = array[n]
    valores_ordenados(array, min, intermedio, max)
    return

def valores_ordenados(array, min, intermedio, max):
    array[0] = min
    array[1] = intermedio
    array[2] = max
    print("Los números ordenados son: ", array)
    return

def promedio_extremos(array):
    promedio = (array[0] + array[2]) / 2
    print("El promedio de los extremos es: ", promedio)
    return

ingresar_real(numeros_reales)
comparar_valores(numeros_reales, valor_minimo, valor_intermedio, valor_maximo)
promedio_extremos(numeros_reales)