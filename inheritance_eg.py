"""
Develop an inheritance heirarachy based upon a Polygon class that has a abstract methods area()
and perimeter(). Implement classes Triangle, Quadrilateral, and Pentagon that extend this base class,
with the obvious meanings for the area() and perimeter() methods. Write a simple program that allows that users
to create polygons of the various types and inputs their geometric dimensions, and the program then outputs
their area and perimeter.
"""

from abc import ABC, abstractmethod
import math

# Abstract base class
class Polygon(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


# Triangle class
class Triangle(Polygon):
    def _init_(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    
    def perimeter(self):
        return self.a + self.b + self.c
    
# Quadrilateral class(Rectangle Recommended)
class Quadrilateral(Polygon):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth
    
    def perimeter(self):
        return 2 * (self.length + self.breadth)
    
# Pentagon class(Regular Pentagon)
class Pentagon(Polygon): 
    def __init__(self, side): 
        self.side = side 
    
    def area(self): 
        return (1/4) * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * self.side ** 2 
    
    def perimeter(self): 
        return 5 * self.side
    
# Main Program
if __name__ == "__main__":
    print("Choose Polygon: 1. Triangle 2. Quadrilateral 3. Pentagon")
    choice = int(input("Enter choice: "))

    if choice == 1: 
        a = float(input("Enter side a: ")) 
        b = float(input("Enter side b: ")) 
        c = float(input("Enter side c: ")) 
        t = Triangle(a, b, c) 
        print("Area of Triangle:", t.area()) 
        print("Perimeter of Triangle:", t.perimeter())

    elif choice == 2: 
        l = float(input("Enter length: ")) 
        b = float(input("Enter breadth: ")) 
        q = Quadrilateral(l, b) 
        print("Area of Quadrilateral:", q.area()) 
        print("Perimeter of Quadrilateral:", q.perimeter())

    elif choice == 3: 
        s = float(input("Enter side length: ")) 
        p = Pentagon(s) 
        print("Area of Pentagon:", p.area())
        print("Perimeter of Pentagon:", p.perimeter())

    else: 
        print("Invalid Choice")
        
