student = {}
code_id = 1



def add_student():
    try:
        global student , code_id
        name = input("WHAT IS YOUR NAME ? \n")
        age = int(input("WHAT IS YOUR AGE ? \n"))
        course = input("IN WHICH COURSE YOU WANNA ENROLL ? \n")
        code_id += 1
        student[code_id] = {
            "name" : name,
            "age" : age, 
            "course" : course
        }
        print("ADDED SUCCESSFULLY ")
    except Exception as err:
        print(f"YOU HAVE AN ERROR AS {err}")


def remove_student():
    try:
        student_id = int(input("WHAT IS YOUR STUDENT ID :- "))
        if student_id in student:
            del student[student_id]
            print("REMOVED SUCCESSFULLY")
        else:
            print("NO RESULT FOUND")
    except Exception as err:
        print(f"YOU HAVE AN ERROR AS {err}")



def search_student():
    try:
        key_code_id = int(input("WHICH KEY ID YOU WANNA SEE :- "))
        if key_code_id in student:
            print(f"{key_code_id} : {student[key_code_id]}")
        else:
            print(f"{key_code_id} NOT FOUND IN STUDENT")
    except Exception as err:
        print(f"YOU GOT AN ERROR AS {err}")

def display_student():
    try:
        if len(student) > 0:
            for key , value in student.items():
                print(f"{key} : {value}\n")
        else:
            print("NO RECORD FOUND")
    except Exception as err:
        print(f"YOU HAVE AN ERROR AS {err}")
def update_student():
    try:
        student_id = int(input("ENTRE THE STUDENT ID :- "))
        if student_id in student:

            new_name = input("WHAT IS THE NEW NAME :- ")
            new_age = input("WHAT IS THE NEW AGE :- ")
            new_course = input("WHAT IS THE NEW COURSE :- ")
        
            student[student_id]["name"] = new_name
            student[student_id]["age"] = new_age
            student[student_id]["course"] = new_course
        else:
            print("NOT FOUND ! ")
    except Exception as err:
        print(f"YOU HAVE AN ERROR AS {err}")




while True:
    print("print 1 to add student:- ")
    print("print 2 to remove student:- ")
    print("print 3 to search student:- ")
    print("print 4 to display all student:- ")
    print("print 5 to update student:- ")
    print("print 6 to Exit :- ")

    user_query = int(input("WHAT TASK YOU WANNA PERFORM :- "))

    if user_query == 1:
        add_student()
    elif user_query == 2:
        remove_student()
    elif user_query == 3:
        search_student()
    elif user_query == 4:
        display_student()
    elif user_query == 5:
        update_student()
    elif user_query == 6:
        print("THANKS FOR VISITING THIS PORTAL ! ")
        break
