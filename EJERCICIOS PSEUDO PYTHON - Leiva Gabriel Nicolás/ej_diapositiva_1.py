from algo1 import *

def ingresar_entero():
    valor_solicitado = input_int("Ingrese un número entero: ")
    return valor_solicitado

def listado_numeros(a, b):
    if (a+b)<50:
        if (a+b)<0:
            for n in range((a+b), 0, 2):
                print(n)
        else: 
            for n in range((a+b), 0, -2):
                print(n)
    else: 
        for n in range((a+b), 0, -5):
            print(n)
    return

primer_entero = ingresar_entero()
segundo_entero = ingresar_entero()

listado_numeros(primer_entero, segundo_entero)