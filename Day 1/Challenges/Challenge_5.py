students = [
    {"name": "Ali", "marks": 85},
    {"name": "Sara", "marks": 92},
    {"name": "Ahmed", "marks": 71},
    {"name": "Zara", "marks": 96}
]

def highest_marks(students):

    top = students[0]["marks"]
    top_name = students[0]["name"]
    for student in students:
        if student["marks"] > top:
            top = student["marks"]
            top_name = student["name"]

    print(top_name,"\n",top)

highest_marks(students)