from linkedlist import *

def push(S, element):
    add(S, element)
    return

def pop(S):
    primer_elemento_pila = S.head
    if primer_elemento_pila == None:    # Verifico si la pila está vacía
        return None
    
    valor_a_eliminar = primer_elemento_pila.value     # Si no lo está, guardo el valor a eliminar para luego retornarlo y 
    S.head = S.head.nextNode                          # hago que head apunte al siguiente del que eliminamos.
    return valor_a_eliminar