from binarytree import *

class BinaryTree:
    root = None

class BinaryTreeNode:
    key = None
    value = None
    leftnode = None
    rightnode = None
    parent = None

def obtener_altura(nodo):
    if nodo == None:
        return 0
    altura_nodo_izquierdo = obtener_altura(nodo.leftnode)
    altura_nodo_derecho = obtener_altura(nodo.rightnode)
    
    if altura_nodo_derecho > altura_nodo_izquierdo:
        altura = altura_nodo_derecho + 1
        return altura
    else:
        altura = altura_nodo_izquierdo + 1
        return altura

def verificar_arbol_balanceado(nodo):
    if nodo == None:
        return "El árbol está balanceado"
    
    altura_nodo_izquierda = obtener_altura(nodo.leftnode)
    altura_nodo_derecha = obtener_altura(nodo.rightnode)

    if abs(altura_nodo_derecha-altura_nodo_izquierda) > 1:
        return "El árbol no está balanceado"
    
    return verificar_arbol_balanceado(nodo.leftnode) and verificar_arbol_balanceado(nodo.rightnode)

arbol = BinaryTree()

nodo10 = BinaryTreeNode()
nodo10.value = 10
nodo10.key = 10

nodo11 = BinaryTreeNode()
nodo11.value = 11
nodo11.key = 11

nodo9 = BinaryTreeNode()
nodo9.value = 9
nodo9.key = 9

nodo8 = BinaryTreeNode()
nodo8.value = 8
nodo8.key = 8

#nodo7 = BinaryTreeNode()
#nodo7.value = 7
#nodo7.key = 7

nodo10.leftnode = nodo9
nodo10.rightnode = nodo11

nodo9.leftnode = nodo8
#nodo8.leftnode = nodo7
#nodo7.parent = nodo8
nodo8.parent = nodo9
nodo9.parent = nodo10
nodo11.parent = nodo10

arbol.root = nodo10
print(obtener_altura(arbol.root))

#print(verificar_arbol_balanceado(arbol.root))