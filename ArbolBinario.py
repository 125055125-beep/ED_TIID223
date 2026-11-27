class Nodo:
    def __init__(self,valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

raiz = Nodo(1)

raiz.izquierda = Nodo(2)
raiz.derecha = Nodo(3)

raiz.izquierda.izquierda = Nodo(4)
raiz.izquierda.derecha = Nodo(5)

raiz.derecha.izquieerda = Nodo(6)
raiz.derecha.derecha = Nodo(7)

def imprimir_arbol(nodo, nivel=0, prefijo="Raiz"):
    if nodo is  not None:
        print(" "* nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel +1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel +1, "Derecha: ")
            
imprimir_arbol(raiz)        

    
class Nodoo:
    def __init__(self,valor):
        self.valor = valor
        self.izquierdas = None
        self.derechas = None

raiz = Nodoo(1)

raiz.izquierdas = Nodoo(2)
raiz.derechas = Nodoo(3)

raiz.izquierdas.izquierdas = Nodoo(4)
raiz.izquierdas.derchas = Nodoo(5)
raiz.izquierdas.izquierdas.izquierdas = Nodoo(7)
raiz.izquierdas.izquierdas.derechas = Nodoo(8)
raiz.derechas.derechas = Nodoo(6)
raiz.derechas.derechas.derechas = Nodoo(10)
raiz.derechas.derechas.derechas.izquierdas = Nodoo(11)
raiz.derechas.derechas.derechas.derechas = Nodoo(12)
raiz.izquierdas.derechas.derechas = Nodoo(9)

def imprimir_arboles(nodoo, nivel=0, prefijo="Raiz: "):
    if nodoo is not None:
        print("  " * nivel + prefijo + str(nodoo.valor) )
        imprimir_arboles(nodoo.izquierdas, nivel +1 , "izquierdas: ")
        imprimir_arboles(nodoo.derechas, nivel +1, "drechas: ")

imprimir_arboles(raiz)        