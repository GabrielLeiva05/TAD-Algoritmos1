from algo1 import *

def search(array, element):
    for i in range(len(array)):
        if array[i] == element:
            return i
    return None

def insert(array, element, position):
    if position >= len(array): # >= porque en python se recorre hasta len(array)-1
        print(len(array))
        return None
    else:
        valor_siguiente = array[position]
        array[position] = element
        valor_temporal = 0
        for i in range(position+1, len(array)):
            valor_temporal = array[i]
            array[i] = valor_siguiente
            valor_siguiente = valor_temporal
        if array[position] == element:
            print(array)
            return position
        else:
            return None

def delete(array, element):
    posicion_elemento = -1
    for i in range(len(array)):
        if array[i] == element:
            posicion_elemento = i
    if posicion_elemento == -1:
        return None
    for j in range(posicion_elemento, len(array)-1):
        array[j] = array[j+1]
    array[(len(array)-1)] = None
    print(array)
    return posicion_elemento

def length(array):
    contador = 0
    for i in range(len(array)):
        if array[i] != None:
            contador +=1
    return contador