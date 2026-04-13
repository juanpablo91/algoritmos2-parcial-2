class node_double:
    """Nodo para lista doblemente ligada"""
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
        
class linked_list_double:
    def __init__(self):
        self.head = None
        self.tail = None
#insertar al final de la lista
    def insert_to_end(self, data):
        new_node = node_double(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node


#mostrar la lista desde el inicio hasta el final
    def print_list(self):
        elements = []
        current_node = self.head
        while current_node:
            elements.append(str(current_node.data))
            current_node = current_node.next
        if elements:
            print("Adelante: " + " <-> ".join(elements) + " <-> None")
        else:
            print("La lista está vacía.")
#obtener la longitud de la lista
    def get_length(self):
        count = 0
        current_node = self.head
        while current_node:
            count += 1
            current_node = current_node.next
        return count
#Podemos agregar más métodos como insertar al inicio, eliminar un nodo, etc.