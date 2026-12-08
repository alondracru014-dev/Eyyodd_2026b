
# Importar el elemento Nodo
from S02t0201_linked_list import Node

# Empezar la definicion de stack
class Stack:
    # Constructor
    def __init__(self):
        self.top = None
        self.size = 0

    # Verifica si esta vacia
    def is_empty(self):
        return self.size == 0

    # Metodo push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Metodo pop
    def pop(self):
        if self.is_empty():
            return None

        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    # Peek
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    # Borrado de la pila
    def clear(self):
        self.top = None
        self.size = 0

    # Retorna el tamano de la pila
    def get_size(self):
        return self.size

    # Imprima el stack
    def print_stack(self):
        current = self.top
        stack_values = []

        while current:
            stack_values.append(current.data)
            current = current.next

        print(stack_values)


# Crear una funcion principal
def main():
    # Creo el stack
    book_stack = Stack()

    # Agregar
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de las fibras")
    book_stack.push("Pequeño cerdo capitalista")
    book_stack.push("Money Coach")
    book_stack.push("Padre rico padre pobre")

    # Orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden:")

    while book_stack.is_empty() == False:
        print(book_stack.pop())


if __name__ == "__main__":
    main()
