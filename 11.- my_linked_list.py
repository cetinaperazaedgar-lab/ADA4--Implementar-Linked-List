# Archivo: MyLinkedList.py
# Autor: Edgar Miguel Cetina Peraza
# Descripción: Implementación básica de una Linked List en Python

# Clase Nodo: representa cada elemento de la lista
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

# Clase MyLinkedList: define la estructura y métodos de la lista enlazada
class MyLinkedList:
    def __init__(self):
        self.cabeza = None

    # Inserta un nuevo elemento al final de la lista
    def insertar(self, dato):
        nuevo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

    # Elimina un elemento de la lista
    def eliminar(self, dato):
        actual = self.cabeza
        anterior = None
        while actual:
            if actual.dato == dato:
                if anterior:
                    anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente
                print(f"Elemento '{dato}' eliminado.")
                return True
            anterior = actual
            actual = actual.siguiente
        print(f"Elemento '{dato}' no encontrado.")
        return False

    # Muestra todos los elementos de la lista
    def mostrar(self):
        actual = self.cabeza
        if not actual:
            print("La lista está vacía.")
            return
        print("Elementos en la lista:")
        while actual:
            print(f" → {actual.dato}", end="")
            actual = actual.siguiente
        print(" → None")

    # Devuelve el tamaño de la lista
    def tamano(self):
        contador = 0
        actual = self.cabeza
        while actual:
            contador += 1
            actual = actual.siguiente
        return contador


# Bloque de prueba
if __name__ == "__main__":
    print("=== Ejemplo de Linked List Personalizada ===")
    lista = MyLinkedList()
    lista.insertar("A")
    lista.insertar("B")
    lista.insertar("C")
    lista.mostrar()

    lista.eliminar("B")
    lista.mostrar()

    print(f"Tamaño actual de la lista: {lista.tamano()}")
