from collections import deque


class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izq = None
        self.der = None


class ArbolBinario:
    def __init__(self, dato_raiz):
        self.raiz = Nodo(dato_raiz)
        self.pendientes = deque()
        self.nodo_en_turno = self.raiz

    def agregar_hijo(self, lado, dato):
        hijo = Nodo(dato)
        if lado == "izq":
            self.nodo_en_turno.izq = hijo
        else:
            self.nodo_en_turno.der = hijo
        self.pendientes.append(hijo)

    def avanzar(self):
        if not self.pendientes:
            return False
        self.nodo_en_turno = self.pendientes.popleft()
        return True

    def mostrar(self, nodo=None, sangria="", etiqueta="Raíz: ", primero=True):
        if primero:
            nodo = self.raiz
        if nodo is None:
            return
        print(sangria + etiqueta + str(nodo.dato))
        self.mostrar(nodo.izq, sangria + "    ", "Izquierda: ", False)
        self.mostrar(nodo.der, sangria + "    ", "Derecha: ", False)


def pedir_numero(texto):
    while True:
        try:
            return int(input(texto))
        except ValueError:
            print("  Escribe un número entero.")


def main():
    arbol = ArbolBinario(pedir_numero("Valor para la raíz: "))
    seguir = True

    while seguir:
        nodo = arbol.nodo_en_turno
        print()
        eleccion = input(
            f"Nodo actual [{nodo.dato}] - ¿Agregar (i)zquierdo, (d)erecho, "
            f"(s)iguiente nodo o (t)erminar?: "
        ).strip().lower()

        acciones = {"i": ("izq", "izquierdo"), "d": ("der", "derecho")}

        if eleccion in acciones:
            lado, nombre = acciones[eleccion]
            if getattr(nodo, lado) is not None:
                print(f"  Ya existe un hijo {nombre}.")
            else:
                dato = pedir_numero(f"  -> Valor para el hijo {nombre}: ")
                arbol.agregar_hijo(lado, dato)
        elif eleccion == "s":
            if not arbol.avanzar():
                print("  No hay más nodos en la cola.")
                seguir = False
        elif eleccion == "t":
            seguir = False
        else:
            print("  Opción no válida.")

    print("\nÁrbol resultante:")
    arbol.mostrar()


main()