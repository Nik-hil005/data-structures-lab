class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
# Singly Linked List class
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning (used for Stack)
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


class Stack:
    def __init__(self):
        self.list = SinglyLinkedList()

    def push(self, data):
        self.list.insert_at_beginning(data)

    def pop(self):
        return self.list.remove_from_beginning()

    def peek(self):
        return self.list.get_first()

s = Stack()
s.push(10)
s.push(20)
s.push(30)

print(s.peek())  # 30
print(s.pop())   # 30
print(s.pop())   # 20