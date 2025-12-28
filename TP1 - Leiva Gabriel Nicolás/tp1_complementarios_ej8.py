from algo1 import *
from random import *

matriz = Array(3, Array(3, 0))

def inicializar_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            matriz[i][j] = randint(0,10)
    return

def triangular_inferior(matriz):
    es_triangular_inferior = False
    for i in range(0,len(matriz)):
        for j in range(0, len(matriz[0])):
            if (i<j) :
                if matriz[i][j] == 0:
                    es_triangular_inferior = True
                else:
                    es_triangular_inferior = False
    return es_triangular_inferior

def transpuesta(matriz):
    matriz_transpuesta = [[0 for n in range (len(matriz))] for k in range(len(matriz[0]))]
    for i in range(0, len(matriz)):
        for j in range(0, len(matriz[0])):
            matriz_transpuesta[i][j] = matriz[j][i]
    
    print(matriz_transpuesta)
    return

inicializar_matriz(matriz)

resultado_triangular_inferior = triangular_inferior(matriz)
print("La matriz es triangular inferior: ",resultado_triangular_inferior)
transpuesta(matriz)