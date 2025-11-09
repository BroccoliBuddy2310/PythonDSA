# Check the username and password with the user input and print the result. 
# Username and password are admin and admin respectively.

def login_system():
    username = "admin"
    password = "admin"

    input_username = input("Enter username: ")
    input_password = input("Enter password: ")

    if input_username == username and input_password == password:
        print("Login successful!")
    else:
        print("Login failed! Incorrect username or password.")

if __name__ == "__main__":
    login_system()