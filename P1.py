"""
Write a python program for class 'Flower', that has three instance variables of type str, int, and float
that respectively represent the name of the flower, number of petals, and price of the flower.
Your class must include a constructor method that initializes each variable to an appropriate value, and your class should include
for setting the value of each type, and retrieving the value of each type.
"""

class Flower:
    def __init__(self, name: str, petals: int, price: float):
        self.name = name
        self.petals = petals
        self.price = price

    # Setter methods
    def set_name(self, name: str):
        self.name = name

    def set_petals(self, petals: int):
        self.petals = petals
        
    def set_price(self, price: float):
        self.price = price
    
    # Getter methods
    def get_name(self) -> str:
        return self.name

    def get_petals(self) -> int:
        return self.petals
    
    def get_price(self) -> float:
        return self.price
    
# Example usage
if __name__ == "__main__":
    flower = Flower("Rose", 5, 10.99)
    print(f"Flower Name: {flower.get_name()}")
    print(f"Number of Petals: {flower.get_petals()}")
    print(f"Price: ${flower.get_price(): .2f}")

# Update flower attributes
    flower.set_name("Tulip")
    flower.set_petals(6)
    flower.set_price(12.50)

    print(f"Updated Flower Name: {flower.get_name()}")
    print(f"Update Number of Petals: {flower.get_petals()}")
    print(f"Updated Price: ${flower.get_price(): .2f}")
