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