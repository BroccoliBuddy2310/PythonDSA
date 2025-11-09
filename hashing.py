class Person:
    def __init__(self, age, name):
        self.age = age
        self.name = name

    def __eq__(self, other):
        return self.age == other.age and self.name == other.name
    
    def __hash__(self):
        print("hash: ")
        return hash((self.age, self.name))
    
person = Person(23, 'Sam')
print(hash(person))