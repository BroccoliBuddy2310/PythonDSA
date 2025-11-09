""" Write a python program to implement Method Overloading and Method Overriding."""

# Method Overloading
class Calculator:
    def add(self, a=0, b=0, c=0):
        return a + b + c

calc = Calculator()

print('One argument:', calc.add(5))
print('Two arguments:', calc.add(5, 10))
print('Three arguments:', calc.add(5, 10, 20))


# Method Overriding
class Animal:
    def sound(self):
        print('Animals make different sounds')

class Dog(Animal):
    def sound(self):
        print('Dog barks')

class Cat(Animal):
    def sound(self):
        print('Cat meows')

a = Animal()
d = Dog()
c = Cat()

a.sound()
d.sound() 
c.sound() 