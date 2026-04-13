class node_simple:
    """Nodo para lista simplemente ligada"""
    def __init__(self, data):
        self.data = data
        self.next = None

class linked_list:
    """Lista simplemente ligada"""
    def __init__(self):
        self.head = None

    def insert_to_end(self, data):
        new_node = node_simple(data)
        if self.head is None:
            self.head = new_node
            return
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node

    def insert_to_beginning(self, data):
        new_node = node_simple(data)
        new_node.next = self.head
        self.head = new_node


    def print_list(self):
        elemets=[]
        current_node = self.head
        while current_node:
            elemets.append(str(current_node.data))
            current_node = current_node.next
        if elemets:
            print(" -> ".join(elemets) + " -> None")
        else:
            print("La lista está vacía.")
    def get_length(self):
        count = 0
        current_node = self.head
        while current_node:
            count += 1
            current_node = current_node.next
        return count





