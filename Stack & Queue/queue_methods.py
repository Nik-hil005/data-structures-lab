class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Remove from beginning (used for Stack & Queue)
    def remove_from_beginning(self):
        if self.head is None:
            return None
        
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    # Insert at end (used for Queue)
    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        
        current.next = new_node

    # Peek first element
    def get_first(self):
        if self.head is None:
            return None
        return self.head.data


class Queue:
    def __init__(self):
        self.list = SinglyLinkedList()

    def enqueue(self, data):
        self.list.insert_at_end(data)

    def dequeue(self):
        return self.list.remove_from_beginning()

    def front(self):
        return self.list.get_first()

q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print(q.front())    # 10
print(q.dequeue())  # 10
print(q.dequeue())  # 20