from algo1 import *
from random import *

matriz1 = Array(3, Array(3, 0))

matriz2 = Array(3, Array(3, 0))

def inicializar_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            matriz[i][j] = randint(0,10)
    return

def producto_matrices(matriz1, matriz2):
    filas_matriz1 = len(matriz1)
    filas_matriz2 = len(matriz2)
    columnas_matriz1 = len(matriz1[0])
    columnas_matriz2 = len(matriz2[0])
    
    matriz_resultado = [[0 for n in range(columnas_matriz2)] for k in range(filas_matriz1)]
    
    if columnas_matriz1 == filas_matriz2 :
        for i in range(0,filas_matriz1):
            for j in range(0, columnas_matriz2):
                for k in range(0,filas_matriz2):
                    matriz_resultado[i][j] += (matriz1[i][k] * matriz2[k][j])
    else:
        return print("No se pueden multiplicar estas matrices.")
    return matriz_resultado

def diagonal_dominante(matriz):
    contador_filas_dominantes = 0
    
    for i in range (0, len(matriz)):
        elemento_diagonal = 0
        suma_elementos_restantes = 0    
        for j in range (0, len(matriz[0])):
            if i == j :
                elemento_diagonal = abs(matriz[i][j])
            else:
                suma_elementos_restantes = suma_elementos_restantes + (matriz[i][j])
        if (elemento_diagonal >= suma_elementos_restantes):
            contador_filas_dominantes += 1
    if contador_filas_dominantes == len(matriz[0]):
        return print("La matriz es diagonalmente dominante.")
    else:
        return print("La matriz no es diagonalmente dominante.")

inicializar_matriz(matriz1)
inicializar_matriz(matriz2)

matriz_resultado = producto_matrices(matriz1, matriz2)
print ("La matriz resultado es: ",matriz_resultado)
diagonal_dominante(matriz1)