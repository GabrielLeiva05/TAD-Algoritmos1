class CacheNode:
    key = None
    value = None
    nextNode = None

class LRUCache:
    
    def __init__(self, capacity):
        self.capacity = capacity
        self.size = 0
        self.head = None    # en el head se almacena el más reciente
    
    def get(self, key):
        nodo_previo = None
        nodo_actual = self.head
        
        while nodo_actual != None:
            if nodo_actual.key == key:
                if nodo_previo != None:
                    nodo_previo.nextNode = nodo_actual.nextNode
                    nodo_actual.nextNode = self.head
                    self.head = nodo_actual
                return nodo_actual.value
            nodo_previo = nodo_actual
            nodo_actual = nodo_actual.nextNode
        return None
    
    def put(self, key, value):
        nodo_previo = None
        nodo_actual = self.head
        
        while nodo_actual != None:
            if nodo_actual.key == key:
                nodo_actual.value = value
                if nodo_previo != None:
                    nodo_previo.nextNode = nodo_actual.nextNode
                    nodo_actual.nextNode = self.head
                    self.head = nodo_actual
                return
            nodo_previo = nodo_actual
            nodo_actual = nodo_actual.nextNode
        
        nodo_nuevo = CacheNode()
        nodo_nuevo.key = key
        nodo_nuevo.value = value
        nodo_nuevo.nextNode = self.head
        self.head = nodo_nuevo
        self.size += 1
        
        if self.size > self.capacity:
            self.remover_ultimo()
    
    def remover_ultimo(self):
        if self.head == None:
            return
        if self.head.nextNode == None:
            self.head = None
            self.size -= 1
            return
        nodo_actual = self.head
        
        while nodo_actual.nextNode.nextNode != None and nodo_actual.nextNode != None:
            nodo_actual = nodo_actual.nextNode
        
        nodo_actual.nextNode = None
        self.size -= 1

def mostrar_cache(cache):
    nodo_actual = cache.head
    print("MÁS RECIENTE A MENOS RECIENTE: ")
    while nodo_actual != None:
        if nodo_actual.nextNode != None:
            print("(", nodo_actual.key, ",\"",nodo_actual.value, "\") -> ", end='')
        else:
            print("(", nodo_actual.key, ",\"",nodo_actual.value, "\") ", end='')
        nodo_actual = nodo_actual.nextNode
    print("\n")

cache = LRUCache(3)
cache.put(1, "A")
cache.put(2, "B")
cache.put(3, "C")
mostrar_cache(cache)
print(cache.get(2))
mostrar_cache(cache)
cache.put(4, "D")
mostrar_cache(cache)
print(cache.get(1))
mostrar_cache(cache)
