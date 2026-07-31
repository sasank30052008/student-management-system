import json
def load_data():
    with open("students.json","r") as file:
        return json.load(file)
def save_data(students):
    with open("students.json","w") as file:
        json.dump(students,file,indent=4)
students=load_data()
def add_student():
    name=input("enter the name of the student:").upper()
    roll=input("enter roll no of the student:")
    for i in students:
        if roll==i["roll"]:
            print("roll number already exist")
            return
    branch=input("enter branch:")
    year=int(input("enter which year the student currently"))
    if 2<=year<=4:
        cgpa=float(input("enter cgpa of the student in previous semister:"))
        if 0<=cgpa<=10:
            student={"name":name,
                        "roll":roll,
                        "branch":branch,
                        "year":year,
                        "cgpa":cgpa}
            students.append(student)
            save_data(students)
            print("student added successfully")
        else:
            print("invalid cgpa")
            return
    elif year==1:
        print("cgpa: not avaliable")
        student={"name":name,
                     "roll":roll,
                     "branch":branch,
                     "year":year}
        students.append(student)
        print("student added successfully")
        save_data(students)
    else:
        print("invalid year")
        print("student details are not valid ")
        
        
#viewing student

def view_student():
    if len(students)==0:
        print("student data is empty")
    else:
        for i in students:
            for key,value in i.items():
                print(f"{key}:{value}")
            print("\n")
            
#searching student

def search_student():
        roll_no=input("enter roll no to search:")
        for i in students:
            if roll_no == i["roll"]:
                for key,value in i.items():
                    print(f"{key}:{value}")
                break
        else:
            print("student not found")
            
            
#updating student details

def update_student():
    roll_no=input("enter the roll no of student")
    found=False
    valid_choice=False
    for i in students:
        if roll_no == i["roll"]:
            found=True
            print("what details you need to change or update\n1.name\n2.branch\n3.year\n4.cgpa")
            choice=int(input("enter your choice"))
            match choice:
                case 1:
                    valid_choice=True
                    i["name"]=input("enter new name")
                    save_data(students)
                    print("name updated successfull")
                    break
                case 2:
                    valid_choice=True
                    i["branch"]=input("enter branch")
                    save_data(students)
                    print("branch updated successfull")
                    break
                case 3:
                    valid_choice=True
                    a=int(input("enter new year"))
                    if 2<=a<=4:
                        i["year"]=a
                        if "cgpa" not in i:
                            a=float(input("enter cgpa: "))
                            if 0<=a<=10:
                                i["cgpa"]=a
                            else:
                                print("invalid cgpa")
                                break
                                
                        elif isinstance(i["cgpa"],str):
                            i["cgpa"]=float(input("enter cgpa: "))
                        print(i)
                        print(students)
                        save_data(students)
                        print("year updated successfull")
                    elif a==1:
                        i["year"]=a
                        if "cgpa" in i:
                            del i["cgpa"]
                        print(i)
                        print(students)
                        save_data(students)
                        print("student updated successfully")
                    else:
                        print("invalid year")
                    break
                case 4:
                    valid_choice=True
                    if i["year"]==1:
                        print("1st year student does not have cgpa")
                        break
                    a=float(input("enter new cgpa"))                   
                    if 0<=a<=10:
                        i["cgpa"]=a
                        save_data(students)
                        print("cgpa updated successfull")
                        break
                    else:
                        print("invalid cgpa")
                        break
                case _:
                    print("invalid choice")
            
    if not found:
        print("no student exist with that roll no")
    elif not valid_choice:
        print("invalid choice")
        
        
#delete student
def delete_student():
    found=False
    a=input("enter roll no of the student to delete:")
    for i in students:
        if a==i.get("roll"):
            found=True
            print("student found")
            students.remove(i)
            print("student deleted successfully.....") 
            save_data(students)
            
            break 
    if found==False:
        print("no student present with that roll no")
         
print("welcome to student management system")
while True:
    print("1. Add student")
    print("2. view student")
    print("3. search student")
    print("4. update student")
    print("5. delete student")
    print("6. exit")
    choice=int(input("enter your choice: "))
    if choice==1:
        print("Adding student....")
        add_student()
    elif choice==2:
        print("viewing student....")
        view_student()
    elif choice==3:
        print("serching student....")
        search_student()
    elif choice==4:
        print("updating student details...")
        update_student()
    elif choice==5:
        print("deleting student...")
        delete_student()
    elif choice==6:
        print("Thank you for visiting student management system")
        break
    else:
        print("invalid choice")

