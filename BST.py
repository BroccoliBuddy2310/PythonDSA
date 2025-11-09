"""Write a program to implement Binary Search Tree."""

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self._insert_recursive(self.root, data)
    
    def _insert_recursive(self, node, data):
        if data < node.data:
            if node.left is None:
                node.left = Node(data)
            else:
                self._insert_recursive(node.left, data)
        else:
            if node.right is None:
                node.right = Node(data)
            else:
                self._insert_recursive(node.right, data)
    
    def search(self, data):
        return self._search_recursive(self.root, data)
    
    def _search_recursive(self, node, data):
        if node is None or node.data == data:
            return node
        if data < node.data:
            return self._search_recursive(node.left, data)
        return self._search_recursive(node.right, data)
    
    def delete(self, data):
        self.root = self._delete_recursive(self.root, data)
    
    def _delete_recursive(self, node, data):
        if node is None:
            return node
        
        if data < node.data:
            node.left = self._delete_recursive(node.left, data)
        elif data > node.data:
            node.right = self._delete_recursive(node.right, data)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            node.data = self._min_value(node.right)
            node.right = self._delete_recursive(node.right, node.data)
        
        return node
    
    def _min_value(self, node):
        current = node
        while current.left:
            current = current.left
        return current.data
    
    def inorder(self):
        self._inorder_recursive(self.root)
        print()
    
    def _inorder_recursive(self, node):
        if node:
            self._inorder_recursive(node.left)
            print(node.data, end=" ")
            self._inorder_recursive(node.right)

if __name__ == "__main__":
    bst = BST()
    
    nodes = [50, 30, 70, 20, 40, 60, 80]
    for node in nodes:
        bst.insert(node)
    
    print("Inorder Traversal:")
    bst.inorder()
    
    print("\nSearching for 40:", "Found" if bst.search(40) else "Not Found")
    print("Searching for 90:", "Found" if bst.search(90) else "Not Found")
    
    print("\nDeleting 30...")
    bst.delete(30)
    print("Inorder Traversal after deletion:")
    bst.inorder()