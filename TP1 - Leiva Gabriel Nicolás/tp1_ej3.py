from algo1 import *
from random import *

matriz = Array(3, Array(3,0))

vector = Array(3,0)

def inicializar_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            matriz[i][j] = randint(0,10)
    return

def inicializar_vector(array):
    for i in range(len(array)):
        array[i] = randint(0,10)
    return

def verificacion_multiplicacion(matriz, vector):
    filas_matriz = len(matriz)
    columnas_matriz = len(matriz[0])
    vector_resultado = [0] * filas_matriz
    if len(vector) != columnas_matriz :
        print("Dimensiones incorrectas.")
    else:
        for n in range (0, filas_matriz):
            for i in range (0, columnas_matriz):
                vector_resultado[n] = (matriz[n][i] * vector[i])
        print("El vector resultado es: ",vector_resultado)
    return vector_resultado

inicializar_matriz(matriz)
inicializar_vector(vector)
verificacion_multiplicacion(matriz, vector)