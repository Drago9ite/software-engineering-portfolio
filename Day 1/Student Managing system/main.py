from students import (
    add_students,
    remove_students,
    search_students,
    update_students,
    display_students,
    show_top_students
)

students = []

while True:
    print("\n==== Student Management System ====")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Display All Students")
    print("6. Show Top Student")
    print("7. Exit")

    choice = input("\nEnter an option: ")

    if choice == "1":
        add_students(students)

    elif choice == "2":
        remove_students(students)

    elif choice == "3":
        search_students(students)

    elif choice == "4":
        update_students(students)

    elif choice == "5":
        display_students(students)

    elif choice == "6":
        show_top_students(students)

    elif choice == "7":
        break

    else:
        print("Invalid option")
        