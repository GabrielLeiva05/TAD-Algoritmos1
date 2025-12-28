from linkedlist import *

def bubble_sort(L):
    longitud_lista = length(L)
    
    for i in range(longitud_lista-1):
        for j in range(longitud_lista-1-i):
            if access(L, j) > access(L, j+1):
                elemento_actual = access(L, j)
                update(L, access(L, j+1), j)
                update(L, elemento_actual, j+1)
    return L

def selection_sort(L):
    longitud_lista = length(L)
    for i in range(longitud_lista):
        posicion_minima = i
        for j in range(i+1, longitud_lista):
            if access(L, posicion_minima) > access(L, j):
                posicion_minima = j
        
        if posicion_minima != i:
            elemento_actual = access(L, i)
            elemento_a_cambiar = access(L, posicion_minima)
            update(L, elemento_a_cambiar, i)
            update(L, elemento_actual, posicion_minima)
    return L

def insertion_sort(L):
    longitud_lista = length(L)
    for i in range(1, longitud_lista):
        elemento_actual = access(L, i)
        posiciones_anteriores = i-1
        while posiciones_anteriores >= 0 and access(L, posiciones_anteriores) > elemento_actual:
            elementos_anteriores = access(L, posiciones_anteriores)
            update(L, elementos_anteriores, posiciones_anteriores + 1)
            posiciones_anteriores -= 1
        update(L, elemento_actual, posiciones_anteriores + 1)
    return L