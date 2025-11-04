class Node:
    """Clase que representa un nodo de la lista enlazada"""
    def __init__(self, data):
        self.data = data
        self.next = None


class MyLinkedList:
    """Implementación propia de una lista enlazada simple"""
    
    def __init__(self):
        self.head = None  # Puntero al primer nodo

    def is_empty(self):
        """Verifica si la lista está vacía"""
        return self.head is None

    def append(self, data):
        """Agrega un nuevo nodo al final de la lista"""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        """Agrega un nodo al inicio de la lista"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert(self, index, data):
        """Inserta un nodo en una posición específica"""
        if index == 0:
            self.prepend(data)
            return
        new_node = Node(data)
        current = self.head
        count = 0
        while current and count < index - 1:
            current = current.next
            count += 1
        if not current:
            raise IndexError("Índice fuera de rango")
        new_node.next = current.next
        current.next = new_node

    def delete(self, data):
        """Elimina el primer nodo que contiene el valor especificado"""
        current = self.head
        if current and current.data == data:
            self.head = current.next
            return
        prev = None
        while current and current.data != data:
            prev = current
            current = current.next
        if current is None:
            raise ValueError(f"El valor {data} no se encontró en la lista")
        prev.next = current.next

    def search(self, data):
        """Busca un valor en la lista y devuelve su posición"""
        current = self.head
        index = 0
        while current:
            if current.data == data:
                return index
            current = current.next
            index += 1
        return -1

    def display(self):
        """Muestra los elementos de la lista enlazada"""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) if elements else "Lista vacía")

    def length(self):
        """Devuelve el número de elementos en la lista"""
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count