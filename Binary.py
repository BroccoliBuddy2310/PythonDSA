""" Write a program for Linear Search and Binary Search. """

# Linear Search
def search(arr, x):
    n = len(arr)


    for i in range(0, n):
        if (arr[i] == x):
            return i
    return -1

if __name__ == "__main__":
    arr = [2,3,5,6,8,4,24,67]
    x = 24

    result = search(arr, x)
    if (result == -1):
        print("Not present")
    else:
        print("Element is present", result)


# Binary Search
def binarySearch(arr, x):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = low + (high - low) // 2

        if arr[mid] == x:
            return mid
        
        elif arr[mid] < x:
            low = mid + 1

        else:
            high = mid - 1
    
    return -1

if __name__ == "__main__":
    arr = [2,47,3,8,10,55]
    x = 10

    result = binarySearch(arr, x)
    if result != 1:
        print("Element is present: ", result)
    else:
        print("Element is not present")