

#Importando clase Node
from S02t0201_linked_list import Node
#Creando la clase de una lista enlazada
class SinglyLinkedList:
   
   #constructor
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    #Método de incerción de Nodo de la lista
    def append(self, data):
        #Creo el nodo
        new_node = Node(data)

        #Si hay un tail, el nuevo nodo,
        #pasa a ser el nuevo tail
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        #Si no hay tail
        else:
            self.tail = new_node
            self.head = new_node
        #se incrementa size en 1
        self.size += 1

    #insertando en posición intermedia
    #[A->B->C]  0 4
    #[1,2,3]
    #size = 3
    def append_at_location(self, data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        #Crear un nuevo nodo
        new_node = Node(data)

        #Insertar al inicio de la lista
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail == None:
                self.tail = new_node
            #Incremento en 1 el tamaño
            self.size += 1

        #Creando variables de control
        #para las inserciones intermedias
        current = self.head
        prev = None
        position = 1

        #Traversal (Recorrido)
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        #Llegando a la posición
        #Estoy al final?
        if current is None:
            return
            new_node.next = current
        prev.next = new_node
        self.size += 1

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

def main():
    #Creando una instancia de una lista enlazada
    my_list = SinglyLinkedList()

    #Agregar elementos a la lista
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")

    #Imprimiendo lista
    my_list.print_list()

    print("\n--- Insertando dato intermedio ---")

    my_list.append_at_location("Salt", 2)
    my_list.print_list()

#Evaluo el valor de __name__
if __name__ == "__main__" :
  main()