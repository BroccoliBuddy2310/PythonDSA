# Stack Implementation
class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return "Stack is empty"
    
    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return "Stack is empty"
    
    def is_empty(self):
        return len(self.stack) == 0
    
    def display(self):
        return self.stack
    


# Queue Implementation
class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        return "Queue is empty"
    
    def is_empty(self):
        return len(self.queue) == 0
    
    def display(self):
        return self.queue
    

# Example usage
if __name__ == "__main__":

    # Stack example
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)

    print("Stack:", s.display())
    print("Popped from stack:", s.pop())
    print("Top element is:", s.peek())
    print("Is stack empty?", s.is_empty())

    # Queue example
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)

    print("Queue:", q.display())
    print("Dequeued from queue:", q.dequeue())
    print("Is queue empty?", q.is_empty())