class Node:
    def __init__(self, v):
        self.data = v
        self.left = None
        self.right = None

def printPostorder(node):
    if node == None:
        return
    
    printPostorder(node.left)
    printPostorder(node.right)
    print(node.data, end= ' ')

if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.right = Node(6)

    print("Postorder: ")
    printPostorder(root)