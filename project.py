# GLOBAL VARIABLES
user_input = ""


def show_menu():
    print("""You may select one of the following:
                1) Add student
                2) Search student
                3) Search course
                4) Add course completion
                5) Show student's record
                0) Exit
          """)
    
def handle_input() -> str:
    correct_inputs = ["1", "2", "3", "4", "5", "0"]

    user_input = input("What is your selection? ")
    if user_input in correct_inputs:
        return user_input
    return "Fail"

# Choice 1
def add_student():
    pass

# Choice 2
def search_student():
    pass

# Choice 3
def search_course():
    pass

# Choice 4
def add_course_completion():
    pass

# Choice 5
def show_student_record():
    pass

# Main loop
while user_input != "0":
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
        case "Fail":
            print("Please enter a valid input!")
        case _:
            print("Something unexpected happened")
