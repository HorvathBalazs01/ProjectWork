from datetime import datetime
import random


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
    run = True
    middle_name = input("Enter the middle name (just press enter and leave it blank if no middle name) of the student: ")
    while run == True:
        if middle_name == "":
            middle_name = middle_name
            run = False
        elif not (middle_name[0].isupper() and middle_name[1:].islower() and middle_name.isalpha()):
            print("Names should contain only letters and start with capital letters")
            middle_name = input("Enter the middle name (just press enter and leave it blank if no middle name) of the student: ")
        else:
            run = False

    
    selections = {
        "CE": "Computational Engineering",
        "EE": "Electrical Engineering",
        "ET": "Energy Technology",
        "ME": "Mechanical Engineering",
        "SE": "Software Engineering"
    }

    major = ""
    while True:
        print("Select student's major:")
        for i in selections:
            print(f"    {i}: {selections[i]}")

        user_input = input("What is your selection? ")

        found = False
        for i in selections:
            if i == user_input:
                found = True
                major = user_input
                break
        if found:
            break    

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

    id = random.randint(100000, 999999)
    for i in ids:
        if id == i:
            id = random.randint(100000, 999999)
        else:
            break

    file.close()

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
        if (parts[1].lower().find(search_input) != -1 or 
            parts[2].lower().find(search_input) != -1 or 
            parts[3].lower().find(search_input) != -1):
            matching_students.append([parts[0], parts[1], parts[2], parts[3]])
    
    if len(matching_students) != 0:
        print("Matching students:")
        for i in matching_students:
            print(f"ID: {i[0]}, {i[1]}, {i[2]} {i[3]}")
    else:
        print("No matching students")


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
                if parts[j].lower().find(course_input) != -1:
                    matching_courses.append(parts[0:])

    for i in matching_courses:
        print(f"ID: {i[0]}, Name: {i[1]}, Teacher(s): {', '.join(i[3:])}")
     

def write_to_file(filename, parts: list, entered_date:datetime, grade):
    file = open(filename, "r")
    lines = file.readlines()
    file.close()

    write_file = open(filename, "w")

    for line in lines:
        if line.find(parts[0]) != -1 and line.find(parts[1]) != -1:
            original_grade = int(parts[3])
            new_grade = max(original_grade, int(grade))
            write_file.write(f"{parts[0]},{parts[1]},{entered_date},{new_grade}")
        else:
            write_file.write(line)

    write_file.close()


# Choice 4
def add_course_completion():
    courses_file = open("courses.txt", "r")

    course_match = False
    while course_match == False:
        course_input = input("Give the course ID: ")
        for i in courses_file:
            parts = i.strip().split(",")
            if parts[0] == course_input:
                course_match = True
                break
    courses_file.close()

    students_file = open("students.txt", "r")

    students_match = False
    while students_match == False:
        students_input = input("Give the student ID: ")
        for i in students_file:
            parts = i.strip().split(",")
            if str(parts[0]) == str(students_input):
                students_match = True
                break
    students_file.close()

    run = True
    while run:
        try:
            grade_input = int(input("Enter the grade: "))
        except ValueError:
            print("Enter the grade as an integer!")

        if grade_input > 0 and grade_input < 6:
            run = False
        else:
            print("Grade is ot a correct grade!")


    while True:
        date_input = input("Enter the date (YYYY-MM-DD): ")
        try:
            entered_date = datetime.strptime(date_input, "%Y-%m-%d")
            current_date = datetime.now()
            
            if entered_date > current_date:
                print("Input date is later than today. Try again.")
                continue
            
            days_difference = (current_date - entered_date).days
            if days_difference > 30:
                print("Input date is older than 30 days. Contact \"opinto\".")
                continue
            
            break
            
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD. Try again.")

    # Checking for existion completion
    passed_file = open("passed.txt", "r")
    has_any = False
    for i in passed_file:
        parts = i.strip().split(",")
        if parts[0] == course_input and parts[1] == students_input and int(parts[3]) < grade_input:
            write_to_file("passed.txt", parts, date_input, grade_input)
            has_any = True

    # Otherwise just append the new completion
    if has_any == False:
        append_passed = open("passed.txt", "a")
        append_passed.write(f"\n{course_input},{students_input},{date_input},{grade_input}")
        append_passed.close()
    passed_file.close()
            
    

# Choice 5
def show_student_record():
    students_file = open("students.txt", "r")

    student = []
    students_match = False
    while students_match == False:
        students_input = input("Give the student ID: ")
        for i in students_file:
            parts = i.strip().split(",")
            if str(parts[0]) == str(students_input):
                student = [parts[0], parts[1], parts[2], parts[3], parts[4], parts[5], parts[6]]
                students_match = True
                break
    students_file.close()

    majors = {"CE": "Computational Engineering", 
              "EE": "Electrical Engineering", 
              "ET": "Energy Technology",
              "ME": "Mechanical Engineering",
              "SE": "Software Engineering"}
    s_major = ""
    for i in majors:
        if student[6] == i:
            s_major = majors[i]

    print(f"""\nStudent ID: {student[0]}
Name: {student[1]}, {student[2]} {student[3]}
Starting year: {student[5]}
Major: {s_major}
Email: {student[4]}\n""")
    
    passed_file = open("passed.txt", "r")
    courses_data = {}
    for i in passed_file:
        parts = i.strip().split(",")
        if parts[1] == student[0]:
            # Course id, grade, date
            courses_data[parts[0]] = [parts[3], parts[2]]
    
    passed_file.close()

    # Course ID, name, credits, date, teachers, grade
    courses_file = open("courses.txt", "r")
    passed_courses = {}
    total_credits = 0
    total_grade = 0
    for i in courses_file:
        parts = i.strip().split(",")
        teachers = parts[3:]
        for j in courses_data:
            if parts[0] == j:
                passed_courses[parts[0]] = [parts[1], parts[2], courses_data[parts[0]][0], ','.join(teachers), courses_data[parts[0]][0]]
                total_credits += int(parts[2])
                total_grade += int(courses_data[parts[0]][0])

    print("Passed courses:\n")
    for i in passed_courses:
        print(f"""Course ID: {i}, Name: {passed_courses[i][0]}, Credits: {passed_courses[i][1]}
Date: {passed_courses[i][2]}, Teacher(s): {passed_courses[i][3]}, grade: {passed_courses[i][4]}\n""")
    
    print(f"Total credits: {total_credits}, average grade: {round(total_grade / len(passed_courses), 1)}")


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
    for i in correct_inputs:
        if i == user_input:
            return user_input
    return "Fail"

# Main loop
while True:
    show_menu()
    inp = handle_input()
    if inp == "1":
        add_student()
    elif inp == "2":
        search_student()
    elif inp == "3":
        search_course()
    elif inp == "4":
        add_course_completion()
    elif inp == "5":
        show_student_record()
    elif inp == "0":
        break
    else:
        print("\nPlease enter a valid input!\n")