from datetime import datetime
import random


def show_menu():
    menu_string = """You may select one of the following:
                1) Add student
                2) Search student
                3) Search course
                4) Add course completion
                5) Show student's record
                0) Exit
          """
    print(menu_string)
    
def handle_input() -> str:
    correct_inputs = ["1", "2", "3", "4", "5", "0"]

    user_input = input("What is your selection? ")
    if user_input in correct_inputs:
        return user_input
    return "Fail"
    

    

# Choice 1
def add_student():
    # First name
    first_name = input("Enter the first name of the student: ")
    while not (len(first_name) > 2 and first_name[0].isupper() and first_name[1:].islower() and first_name.isalpha()):
        print("Names should contain only letters and start with capital letters")
        first_name = input("Enter the first name of the student: ")

    # Last name
    last_name = input("Enter the last name of the student: ")
    while not (len(last_name) > 2 and last_name[0].isupper() and last_name[1:].islower() and last_name.isalpha()):
        print("Names should contain only letters and start with capital letters")
        last_name = input("Enter the last name of the student: ")
    
    # Middle name
    middle_name = input("Enter the middle name (just press enter and leave it blank if no middle name) of the student: ")
    if middle_name == "":
        middle_name = middle_name # Nothing happens
    else:
        while not (middle_name[0].isupper() and middle_name[1:].islower() and middle_name.isalpha()):
                print("Names should contain only letters and start with capital letters")
                middle_name = input("Enter the middle name (just press enter and leave it blank if no middle name) of the student: ")

    
    major = ""
    selections = ["CE", "EE", "ET", "ME", "SE"]
    while major not in selections:
        print("""Select student's major:
                CE: Computational Engineering
                EE: Electrical Engineering
                ET: Energy Technology
                ME: Mechanical Engineering
                SE: Software Engineering""")
        major = input("What is your selection? ")

    # Generating date
    year = datetime.today().year

    # Generating email
    email = f"{first_name.lower()}.{last_name.lower()}@lut.fi"

    # Generating unique id
    file = open("students.txt", "r")
    ids = []
    for i in file:
        parts = i.strip().split(",")
        ids.append(int(parts[0]))

    id = ids[0]
    while id not in ids:
        id = random.randint(100000, 999999)

    file.close()

    # Adding the student to the file
    students_file = open("students.txt", "a")

    students_file.write(f"{id},{last_name},{first_name},{middle_name},{email},{year},{major}")

    print("Student added successfully!")
    students_file.close()


# Choice 2
def search_student():
    students_file = open("students.txt", "r")

    search_input = input("Give at least 3 characters of the students first, middle or last name: ")
    while len(search_input) < 3:
        search_input = input("Give at least 3 characters of the students first, middle or last name: ")


    matching_students = []
    search_input = search_input.lower()
    for i in students_file:
        parts = i.strip().split(",")
        if search_input in parts[1].lower() or search_input in parts[2].lower() or search_input in parts[3].lower():
            matching_students.append([parts[0], parts[1], parts[2], parts[3]]) 
    
    print("Matching students:")
    for i in matching_students:
        print(f"ID: {i[0]}, {i[1]}, {i[2]} {i[3]}")
    

# Choice 3
def search_course():
    course_file = open("courses.txt", "r")

    course_input = input("Enter at least 3 characters of the name of the course or the teacher: ")
    while len(course_input) < 3:
        course_input = input("Enter at least 3 characters of the name of the course or the teacher: ")

    matching_courses = []
    course_input = course_input.lower()
    for i in course_file:
        parts = i.strip().split(",")
        for j in range(len(parts)):
            if j != 0 or j != 2:
                if course_input in parts[j].lower():
                    matching_courses.append(parts[0:])

    for i in matching_courses:
        print(f"ID: {i[0]}, Name: {i[1]}, Teacher(s): {', '.join(i[3:])}")
     

# Choice 4
def add_course_completion():
    pass

# Choice 5
def show_student_record():
    pass

# Main loop
def main():
    while True:
        show_menu()
        match handle_input():
            case "1":
                add_student()
            case "2":
                search_student()
            case "3":
                search_course()
            case "4":
                add_course_completion()
            case "5":
                show_student_record()
            case "0":
                break
            case "Fail":
                print("\nPlease enter a valid input!\n")

main()
