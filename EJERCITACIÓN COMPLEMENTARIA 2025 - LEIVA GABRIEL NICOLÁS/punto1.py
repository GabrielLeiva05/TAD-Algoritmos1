from algo1 import *
from random import *

def imprimir_matrices(matriz, filas, columnas):
    for i in range(filas):
        for j in range(columnas):
            print("[", matriz[i][j], "] ", end= '')
        print("\n")
    return

def bubble_sort(arreglo, longitud):
    for i in range(longitud):
        for j in range(0 , longitud - i - 1):
            if arreglo[j] > arreglo[j + 1]:
                variable_temporal = arreglo[j]
                arreglo[j] = arreglo[j + 1]
                arreglo[j + 1] = variable_temporal

def asignar_valores_a_matrices(matriz, filas, columnas):
    valores_totales = Array(filas * columnas, 0)
    for i in range(filas * columnas):
        valores_totales[i] = randint(1,150)     ## en este array se almacenan los valores desordenados
    bubble_sort(valores_totales, filas*columnas)    ## llamo a bubble sort para ordenar los valores en orden ascendente
    indice_valores = 0
    for i in range(filas):
        for j in range(columnas):
            matriz[i][j] = valores_totales[indice_valores]  ## agrego los valores a la matriz de forma ordenada
            indice_valores += 1
    return matriz

def crear_matriz(m, n):
    matriz = Array(m, Array(n, 0))  ## creo la matriz
    for i in range(0, m):
        matriz[i] = Array(n, 0) ## para cada fila de la matriz se la asocia con otra estructura para
    return matriz               ## poder tener distintos valores. Si no hicieramos esto, al cambiar un valor se cambiaría en todos.

def buscar_valor(fila, indice_columna, valor):
    inicio = 0
    fin = indice_columna - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        if fila[medio] == valor:
            return True
        elif fila[medio] < valor:   ## si fila[medio] < valor significa que todos los de la izquierda son menores
            inicio = medio + 1      ## entonces buscamos mas adelante
        else:
            fin = medio - 1         ## si fila[medio] > valor significa que todos los de la derecha son mayores 
    return False                    ## entonces buscamos mas atras

def buscar_valor_en_matriz(matriz, indice_fila, indice_columna, valor):
    for i in range(0, indice_fila):
        if buscar_valor(matriz[i], indice_columna, valor):  ## realizamos la búsqueda fila a fila
            return True
    return False

cantidad_filas = input_int("Ingrese la cantidad de filas de la matriz: ")
cantidad_columnas = input_int("Ingrese la cantidad de columnas de la matriz: ")
matriz = crear_matriz(cantidad_filas, cantidad_columnas)
asignar_valores_a_matrices(matriz, cantidad_filas, cantidad_columnas)
valor_a_buscar = input_int("Ingrese un valor a buscar en la matriz: ")
if buscar_valor_en_matriz(matriz, cantidad_filas, cantidad_columnas, valor_a_buscar):
    print("El valor ", valor_a_buscar, " fue encontrado.")
else:
    print("El valor ", valor_a_buscar, " no fue encontrado.")
imprimir_matrices(matriz, cantidad_filas, cantidad_columnas)