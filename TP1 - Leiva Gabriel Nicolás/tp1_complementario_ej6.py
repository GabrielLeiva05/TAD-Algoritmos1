from algo1 import *
from random import *

vector1 = Array(3,0)
vector2= Array(3,0)

def inicializar_vector(array):
    for i in range(len(array)):
        array[i] = randint(0,10)
    return

def verificar_dimension(vector1, vector2):
    dimension_vector1 = len(vector1)
    dimension_vector2 = len(vector2)
    igual_dimension = False
    
    if dimension_vector1 == dimension_vector2 :
        igual_dimension = True
    
    return igual_dimension

def producto_escalar(vector1, vector2):
    misma_dimension = verificar_dimension(vector1,vector2)
    resultado = 0
    
    if misma_dimension : 
        for i in range(0, len(vector1)):
            resultado = resultado + (vector1[i]*vector2[i])
    else:
        return ("Las dimensiones de los vectores son distintas entre sí.")
    
    return resultado

inicializar_vector(vector1)
inicializar_vector(vector2)

resultado = producto_escalar(vector1, vector2)
print("El producto escalar entre los vectores es: ", resultado)