"""
Write a Python program to illustrate the following comprehensions: a) List Comprehensions b) Dictionary Comprehensions
c) Set Comprehensions d) Generator Comprehensions
"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
words = ["apple", "banana", "cherry", "date", "strawberry"]

# a) List Comprehension
squares = [x**2 for x in numbers if x % 2 == 0]
print("List Comprehension (squares of even numbers):")
print(squares)

# b) Dictionary Comprehension
word_lengths = {word: len(word) for word in words}
print("\nDictionary Comprehension (word lengths):")
print(word_lengths)

# c) Set Comprehension
vowels = {char for word in words for char in word if char.lower() in 'aeiou'}
print("\nSet Comprehension (unique vowels in words):")
print(vowels)

# d) Generator Comprehension
cubes = (x**3 for x in numbers if x % 2 != 0)
print("\nGenerator Comprehension (cubes of odd numbers):")
for cube in cubes:
    print(cube, end=' ')
