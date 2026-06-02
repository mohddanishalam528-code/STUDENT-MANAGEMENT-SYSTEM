import json

student = {}
code_id = 1

def load_json():
    global student,code_id
    try:
        with open("storage.json","r") as f:
            data = json.load(f)
            student = data.get("student",{})
            code_id = data.get("code_id",1)
    except FileNotFoundError:
        student = {}
        code_id = 1



def save_json():
    with open("storage.json","w") as f:
        json.dump({
            "student" : student,
            "code_id" :code_id
        },f
        )


def add_student(name,age,course):
    try:
        global student , code_id
        student[code_id] = {
            "name" : name,
            "age" : age, 
            "course" : course
        }
        print(f"YOUR STUDENT ID IS {code_id}")
        code_id += 1
        save_json()
        return("ADDED SUCCESSFULLY ")
    except Exception as err:
        return(f"YOU HAVE AN ERROR AS {err}")


def remove_student(student_id):
    try:
        #student_id = int(input("WHAT IS YOUR STUDENT ID :- "))
        if student_id in student:
            del student[student_id]
            save_json()
            return("REMOVED SUCCESSFULLY")   
        
        else:
            return("NO RESULT FOUND")
        
    except Exception as err:
        return(f"YOU HAVE AN ERROR AS {err}")



def search_student(key_code_id):
    try:
        #key_code_id = int(input("WHICH KEY ID YOU WANNA SEE :- "))
        if key_code_id in student:
            return(f"{key_code_id} : {student[key_code_id]}")
        else:
            return(f"{key_code_id} NOT FOUND IN STUDENT")
    except Exception as err:
        return(f"YOU GOT AN ERROR AS {err}")

def display_student():
    try:
        if len(student) > 0:
            result = ""
            for key , value in student.items():
                result = (f"{key} : {value}\n")
            return result
        else:
            return("NO RECORD FOUND")
    except Exception as err:
        return(f"YOU HAVE AN ERROR AS {err}")
    

def update_student(student_id,new_name,new_age,new_course):
    try:
       # student_id = int(input("ENTRE THE STUDENT ID :- "))
        if student_id in student:
            student[student_id]["name"] = new_name
            student[student_id]["age"] = new_age
            student[student_id]["course"] = new_course
            save_json()
            return "UPDATED SUCCESSFULLY"
        else:
            return("NOT FOUND ! ")
    except Exception as err:
        return(f"YOU HAVE AN ERROR AS {err}")

load_json()


while True:
    print("print 1 to add student:- ")
    print("print 2 to remove student:- ")
    print("print 3 to search student:- ")
    print("print 4 to display all student:- ")
    print("print 5 to update student:- ")
    print("print 6 to Exit :- ")


    try:
        user_query = int(input("WHAT TASK YOU WANNA PERFORM :- "))
    except Exception as err:
        print(f"YOU GOT AN ERROR AS {err}")
        continue

        

    if user_query == 1:
        name = input("ENTER YOUR NAME:- ")
        age = int(input("ENTER YOUR AGE:- "))
        course = input("ENTER THE COURSE NAME:- ")
        add = add_student(name,age,course)
        print(add)
        

    elif user_query == 2:
        student_id = int(input("WHAT IS YOUR STUDENT ID :- "))
        remove = remove_student(student_id)
        print(remove)

    elif user_query == 3:
        key_code_id = int(input("WHICH KEY ID YOU WANNA SEE :- "))
        result = search_student(key_code_id)
        print(result)

    elif user_query == 4:
        print(display_student())
        
    elif user_query == 5:
        student_id = int(input("ENTRE THE STUDENT ID :- "))
        new_name = input("ENTER NEW NAME:- ")
        new_age = int(input("ENTER NEW AGE:- "))
        new_course = input("ENTER NEW COURSE:- ")
        upd = update_student(student_id,new_name,new_age,new_course)
        print(upd)
    elif user_query == 6:
        print("THANKS FOR VISITING THIS PORTAL ! ")
        break
