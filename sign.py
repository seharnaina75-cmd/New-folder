
users = {}

print("1. Sign Up")
print("2. Sign In")

choice = input("Enter your choice: ")

if choice == "1":
    username = input("Enter username: ")
    password = input("Enter password: ")

    users[username] = password

    print("Sign Up Successful!")

elif choice == "2":
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("Sign In Successful!")
    else:
        print("Invalid Username or Password!")

else:
    print("Invalid Choice!")
  