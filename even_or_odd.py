# To check the input given by the user is even or odd and print the result. 
# If the input is not an integer, it will raise an error and it will also check if the input is negative or not.

def check_even_or_odd():
    try:
        num = int(input("Enter an integer: "))
        if num < 0:
            print("Negative numbers are not allowed.")
        elif num % 2 == 0:
            print(f"{num} is even.")
        else:
            print(f"{num} is odd.")
    except ValueError:
        print("Invalid input! Please enter a valid integer.")

if __name__ == "__main__":
    check_even_or_odd()