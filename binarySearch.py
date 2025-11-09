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