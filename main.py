from student_service import *


while True:

    print("\n1 Add Student")
    print("2 View Students")
    print("3 Update Student")
    print("4 Delete Student")
    print("5 Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")

        add_student(name, age, course)

    elif choice == 2:
        view_students()

    elif choice == 3:
        sid = int(input("Enter student id: "))
        age = int(input("Enter new age: "))

        update_student(sid, age)

    elif choice == 4:
        sid = int(input("Enter student id: "))

        delete_student(sid)

    elif choice == 5:
        break