from algo1 import *

def create_set(array):
    array2 = Array(len(array), 0)
    longitud_establecida = 0
    
    for i in range(0, len(array)):
        array2[i] = array[i]
        for j in range(i+1, len(array)):
            if array[i] == array[j] :
                array2[i] = None
    
    for k in range(0, len(array2)):
        if array2[k] != None:
            longitud_establecida = longitud_establecida + 1
    
    array_resultado = Array(longitud_establecida, 0)
    indice = 0
    
    for n in range (0, len(array2)):
        if array2[n] != None: 
            array_resultado[indice] = array2[n]
            indice = indice +1
    return array_resultado

def check_duplicates(array):
    elemento_duplicado = False
    for i in range (0,len(array)):
        elemento = array[i]
        for j in range (i+1, len(array)):
            if elemento == array[j] : 
                elemento_duplicado = True
    return elemento_duplicado

def union(array1, array2):
    conjunto1 = create_set(array1)
    conjunto2 = create_set(array2)
    duplicados_conjunto1 = check_duplicates(conjunto1) #devuelve true o false
    duplicados_conjunto2 = check_duplicates(conjunto2) #devuelve true o false
    
    if duplicados_conjunto1 or duplicados_conjunto2:
        return("Error. Uno de los conjuntos tiene elementos duplicados.")
    
    array_resultado = Array(len(conjunto1) + len(conjunto2), 0)
    
    for i in range (0, len(conjunto1)):
        array_resultado[i] = conjunto1[i]
    
    for j in range (0, len(conjunto2)):
        array_resultado[j+len(conjunto1)] = conjunto2[j]
    
    return create_set(array_resultado)

def interseccion(array1, array2):
    conjunto1 = create_set(array1)
    conjunto2 = create_set(array2)
    duplicados_conjunto1 = check_duplicates(conjunto1) #devuelve true o false
    duplicados_conjunto2 = check_duplicates(conjunto2) #devuelve true o false
    
    if duplicados_conjunto1 or duplicados_conjunto2:
        return("Error. Uno de los conjuntos tiene elementos duplicados.")
    
    array_resultado = Array(len(conjunto1) + len(conjunto2), 0)
    
    for i in range(0,len(conjunto1)):
        for j in range(0, len(conjunto2)):
            if conjunto1[i] == conjunto2[j] :
                array_resultado[i] = conjunto1[i]
    
    return create_set(array_resultado)

def diferencia(array1, array2):
    conjunto1 = create_set(array1)
    conjunto2 = create_set(array2)
    duplicados_conjunto1 = check_duplicates(conjunto1) #devuelve true o false
    duplicados_conjunto2 = check_duplicates(conjunto2) #devuelve true o false
    
    if duplicados_conjunto1 or duplicados_conjunto2:
        return("Error. Uno de los conjuntos tiene elementos duplicados.")
    
    array_resultado = Array(len(conjunto1) + len(conjunto2), 0)
    
    for i in range (0, len(conjunto1)):
        for j in range (0, len(conjunto2)):
            if conjunto1[i] != conjunto2[j] :
                array_resultado[i] = conjunto1[i]
    
    return create_set(array_resultado)
