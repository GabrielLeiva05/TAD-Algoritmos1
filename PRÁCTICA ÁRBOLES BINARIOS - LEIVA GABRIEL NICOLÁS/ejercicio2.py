from binarytree import *

class BinaryTree:
    root = None

class BinaryTreeNode:
    key = None
    value = None
    leftnode = None
    rightnode = None
    parent = None

def arboles_iguales(nodo1, nodo2):
    if nodo1 == None and nodo2 == None:
        return True
    if nodo1 != None and nodo2 == None:
        return False
    if nodo1 == None and nodo2 != None:
        return False
    if nodo1.key != nodo2.key:
        return False
    
    return arboles_iguales(nodo1.leftnode, nodo2.leftnode) and arboles_iguales(nodo1.rightnode, nodo2.rightnode)

def es_subarbol(nodo, subnodo):
    if nodo == None and subnodo == None:
        return True
    if nodo == None and subnodo != None:
        return False
    if nodo != None and subnodo == None:
        return False
    if arboles_iguales(nodo, subnodo):
        return True
    
    return es_subarbol(nodo.leftnode, subnodo) or es_subarbol(nodo.rightnode, subnodo)

arbol = BinaryTree()

nodo10 = BinaryTreeNode()
nodo10.value = 10
nodo10.key = 10

nodo11 = BinaryTreeNode()
nodo11.value = 11
nodo11.key = 111

nodo9 = BinaryTreeNode()
nodo9.value = 9
nodo9.key = 9

nodo8 = BinaryTreeNode()
nodo8.value = 8
nodo8.key = 8

nodo7 = BinaryTreeNode()
nodo7.value = 7
nodo7.key = 7

nodo10.leftnode = nodo9
nodo10.rightnode = nodo11

nodo9.leftnode = nodo8
nodo8.parent = nodo9
nodo9.parent = nodo10
nodo11.parent = nodo10

arbol.root = nodo10

arbol2 = BinaryTree()

nodo20 = BinaryTreeNode()
nodo21 = BinaryTreeNode()
nodo19 = BinaryTreeNode()
nodo18 = BinaryTreeNode()
nodo20.value = 10
nodo20.key = 10
nodo21.value = 11
nodo21.key = 11
nodo19.value = 9
nodo19.key = 9
nodo18.key = 8
nodo18.value = 8
nodo21.parent = nodo20
nodo19.parent = nodo20
nodo20.leftnode = nodo19
nodo20.rightnode = nodo21
nodo19.leftnode = nodo18
nodo18.parent = nodo19
arbol2.root = nodo20

print(es_subarbol(arbol.root,arbol2.root))