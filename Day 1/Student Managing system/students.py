def add_students(students):
    student_id = input("\nEnter ID: ")
    Name = input("Enter Student Name: ")
    Age = input("Enter Age: ")
    Marks = input("Enter Marks: ")

    student = {
        "id": student_id,
        "name": Name,
        "age": Age,
        "marks": Marks
    }

    students.append(student)

def remove_students(students):

    student_id = input("\nEnter Student ID: ")
    
    found = False

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            found = True

    if found:
        print("Student Removed")
    else:
        print("Student not found")

def search_students(students):
    student_id = input("\nEnter Student ID: ")
    
    found = False

    for student in students:
        if student["id"] == student_id:
            print("\nID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            found = True

    if not found:
        print("Student not found")

def update_students(students):
    student_id = input("\nEnter Student ID: ")
            
            
    found = False

    for student in students:
        if student["id"] == student_id:
            found = True
        
            print("What to Update?")
            print("1. Name")
            print("2. Age")
            print("3. Marks")

            user_input = input("Choice: ")

            if user_input == "1":

                Name_input = input("New Name: ")
                student["name"] = Name_input
                print("Update Successful")

            elif user_input == "2":

                Age_input = input("New Age: ")
                student["age"] = Age_input
                print("Update Successful")

            elif user_input == "3":

                Marks_input = input("New Marks: ")
                student["marks"] = Marks_input
                print("Update Successful")

            else:

                print("Error: Wrong Option ",user_input)

            break
    if not found:
        print("Student not found")
    
def display_students(students):
    if not students:
        print("\nNo students present")
    else:
        print("\n==Display Students==")
        for student in students:
            print("\nID: ", student["id"])
            print("Name: ", student["name"])
            print("Age: ", student["age"])
            print("Marks: ", student["marks"])

def show_top_students(students):
    if not students:
        print("\nNo Students")
    else:
        highest = students[0]
        for student in students:
            if student["marks"] > highest["marks"]:
                highest = student
        print("\nID:", highest["id"])
        print("Name:", highest["name"])
        print("Age:", highest["age"])
        print("Marks:", highest["marks"])

