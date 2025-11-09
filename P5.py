# Write a python program to generate the combinations of n distinct objects taken from the elements of a given list.

# Example: Original list: [1,2,3,4,5,6,7,8,9]
# Combinations of 2 distinct objects: [1,2], [1,3], [1,4], [1,5], [1,6], ..........[7,8], [8,9]


def generate_combinations(list, n):
    result = []

    def backtrack(start, path):
        if len(path) == n:
            result.append(path[:])
            return
        
        for i in range(start, len(list)):
            path.append(list[i])
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(0, [])
    return result


original_list = [1,2,3,4,5,6,7,8,9]
n = 2

result = generate_combinations(original_list, n)

print(f"Original List: {original_list}")
print(f"Combinations of {n} distinct objects:")

for combo in result:
    print(combo, end=" ")

