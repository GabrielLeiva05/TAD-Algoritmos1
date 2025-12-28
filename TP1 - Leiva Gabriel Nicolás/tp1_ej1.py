from algo1 import * 
from random import *

vector = Array(3,0)
valor_mayor = 0

def inicializar_vector(array):
    for i in range(len(array)):
        array[i] = randint(0,10)
    return

def buscar_mayor(vector, valor_mayor):
    for i in range (0, len(vector)):
        if vector[i] > valor_mayor:
            valor_mayor = vector[i]
    imprimir_valores(valor_mayor)
    return

def imprimir_valores (valor) :
    print("El valor mayor es: ", valor)
    return

inicializar_vector(vector)
print("El vector es:", vector)
buscar_mayor(vector, valor_mayor)