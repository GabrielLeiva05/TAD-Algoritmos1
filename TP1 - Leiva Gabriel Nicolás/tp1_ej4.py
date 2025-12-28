from algo1 import *
from random import *

matriz1 = Array(3, Array(3, 0))

matriz2 = Array(3, Array(3, 0))

def inicializar_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            matriz[i][j] = randint(0,10)
    return

def verificacion_dimensiones(matriz1,matriz2):
    filas_matriz1 = len(matriz1)
    filas_matriz2 = len(matriz2)
    columnas_matriz1 = len(matriz1[0])
    columnas_matriz2 = len(matriz2[0])
    matriz_resultado = [[0] * columnas_matriz2 for n in range(filas_matriz1)]
    if (filas_matriz1 == filas_matriz2) and (columnas_matriz1 == columnas_matriz2) :
        for i in range (0, filas_matriz1):
            for j in range (0, columnas_matriz2):
                matriz_resultado[i][j] = matriz_resultado[i][j]+(matriz1[i][j] - matriz2[i][j])
    else:
        print("No se puede hacer la diferencia de matrices.")
    print(matriz_resultado)

inicializar_matriz(matriz1)
inicializar_matriz(matriz2)

verificacion_dimensiones(matriz1, matriz2)