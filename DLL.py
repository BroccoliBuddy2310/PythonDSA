"""Write a program to implement Doubly Linked list."""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        new_node.prev = temp

    def delete(self, key):
        temp = self.head

        if temp and temp.data == key:
            self.head = temp.next
            if self.head:
                self.head.prev = None
            temp = None
            return

        while temp and temp.data != key:
            temp = temp.next

        if temp is None:
            print("Value not found in list!")
            return

        if temp.next:
            temp.next.prev = temp.prev
        if temp.prev:
            temp.prev.next = temp.next
        temp = None

    def search(self, key):
        temp = self.head
        while temp:
            if temp.data == key:
                return True
            temp = temp.next
        return False

    def display_forward(self):
        temp = self.head
        if not temp:
            print("List is empty")
            return
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")

    def display_backward(self):
        temp = self.head
        if not temp:
            print("List is empty")
            return
        while temp.next:
            temp = temp.next
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.prev
        print("None")

if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.insert(10)
    dll.insert(20)
    dll.insert(30)
    print("Forward traversal:")
    dll.display_forward()
    print("Backward traversal:")
    dll.display_backward()
    print("Search for 20:", dll.search(20))
    dll.delete(20)
    print("After deleting 20, forward traversal:")
    dll.display_forward()
    print("Search for 20:", dll.search(20))
    print("Search for 40:", dll.search(40))