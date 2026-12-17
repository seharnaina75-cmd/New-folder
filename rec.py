
records = {}

while True:
    print("\n===== Student Records Management System =====")
    print("A - Add Student")
    print("V - View All Students")
    print("S - Search Student")
    print("Q - Quit")

    choice = input("Enter your choice: ").lower()

    if choice == "a":
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        marks = input("Enter Student Marks: ")

        records[roll] = {"Name": name, "Marks": marks}

        print("Student Record Added Successfully!")

    elif choice == "v":
        if records:
            print("\nAll Student Records:")

            for roll, info in records.items():
                print("Roll Number:", roll)
                print("Name:", info["Name"])
                print("Marks:", info["Marks"])
                print("----------------------")
        else:
            print("No Records Found!")

    elif choice == "s":
        roll = input("Enter Roll Number to Search: ")

        student = records.get(roll)

        if student:
            print("Roll Number:", roll)
            print("Name:", student["Name"])
            print("Marks:", student["Marks"])
        else:
            print("Not Found")

    elif choice == "q":
        print("Program Exited Successfully!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
