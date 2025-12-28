from algo1 import *
from random import *

matriz = Array(3, Array(3, 0))

def inicializar_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            matriz[i][j] = randint(0,10)
    return

def verificar_triangular_superior(matriz):
    filas_matriz = len(matriz)
    columnas_matriz = len(matriz[0])
    es_triangular_superior = False
    for i in range(0, filas_matriz):
        for j in range (0, columnas_matriz):
            if (i > j):
                if matriz[i][j] == 0 :
                    es_triangular_superior = True
                else:
                    es_triangular_superior = False
    return es_triangular_superior

def determinante_matriz_triangular(matriz, es_triangular):
    determinante = 1
    filas_matriz = len(matriz)
    columnas_matriz = len(matriz[0])
    if es_triangular : 
        for n in range(0,filas_matriz):
            for k in range(0, columnas_matriz):
                if n == k:
                    determinante = determinante * matriz[n][k]
    else:
        return print("No es una matriz triangular, por lo que su determinante no puede ser el producto de los elementos de la diagonal.")
    return determinante

inicializar_matriz(matriz)
valor= verificar_triangular_superior(matriz)

print("Es una matriz triangular superior: ", valor)
print("Su determinante es: ", determinante_matriz_triangular(matriz, valor))
