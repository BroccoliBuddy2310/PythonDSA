class Calculator:
    def add(self, a=0, b=0, c=0):
        return a + b + c
    
calc = Calculator()

print("One argument:", calc.add(5))  # Output: 5
print("Two arguments:", calc.add(5, 10))  # Output: 15
print("Three arguments:", calc.add(5, 10, 15))  # Output: 30