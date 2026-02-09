students = []

while True:
    print("1. Add")
    print("2. View")
    print("3. Remove")
    print("4. Exit")

    choice = int(input("choice: "))

    if choice == "1":
        students.append(input("Enter student name: "))
    elif choice == "2":
        print("Student")
    elif choice == "3":
        students.remove(input("Enter student name: "))
    elif choice == "4":
        break
