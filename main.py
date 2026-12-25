import json
FILE_NAME="students.json"

def save_students():
    with open(FILE_NAME,"w") as file:
        json.dump(students,file,indent=4)

    print("Student records saved successfully!")

def load_students():
    global students

    try:
        with open(FILE_NAME,"r") as file:
            students=json.load(file)

    except(FileNotFoundError,json.JSONDecodeError):
        students=[]

students=[]
def add_student():
    print("\n---Add Student---")

    while True:
        student_id=input("Enter Student ID:").strip()
        if not student_id:
            print("Student ID cannot be empty!")
        elif not student_id.isdigit():
            print("Student ID must contain number only!")
        elif any(student["id"]==student_id for student in students):
            print("Student ID already exists!")
        else:
            break

    while True:
        name=input("Enter Name of the Student:").strip()

        if name.replace(" ","").isalpha():
            break
        else:
            print("Invalid name! \n Please enter a valid name.")

    while True:
        age=input("Enter Age:")
        if age.isdigit() and int(age)>0:
            break
        else:
            print("Invalid age! \n Please enter a valid age:")
    while True:
        gender=input("Enter Gender:").strip().capitalize()
        if gender in["Male","Female","Other"]:
            break 
        else:
            print("Invalid gender! \n Enter Male , Female or Other.")

    while True:
        course=input("Enter Course:").strip()
        if course:
            break
        else:
            print("Course cannot be empty!")

    student={
        "id":student_id,
        "name":name,
        "age":age,
        "gender":gender,
        "course":course,
    }
    students.append(student)
    save_students()
    print("\nStudent Added Successfully!")

def view_students():
    print("\n---All Student Records---")

    if len(students)==0:
        print("No student record found.")
    else:
        for student in sorted(students,key=lambda x:int(x["id"])):
            print("------------------")
            print("Student ID:",student["id"])
            print("Name:",student["name"])
            print("Age:",student["age"])
            print("Gender:",student["gender"])
            print("Course:",student["course"])

def search_student():

    print("\n--- Search Student ---")

    search_id = input("Enter Student ID to search: ").strip()
    if not search_id.isdigit():
        print("Invalid Student ID!")
        return
      
    found = False

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found!")
            print("----------------------")
            print("Student ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Gender:", student["gender"])
            print("Course:", student["course"])

            found = True
            break

    if found == False:
        print("Student not found!")


def update_student():

    print("\n--- Update Student ---")

    search_id = input("Enter Student ID to update: ").strip()

    found = False

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found!")

            print("Current Name:", student["name"])
            print("Current Age:", student["age"])
            print("Current Gender:", student["gender"])
            print("Current Course:", student["course"])

            print("\nEnter Updated Details")

            # Validate Name
            while True:
                name = input("Enter New Name: ").strip()

                if name.replace(" ", "").isalpha():
                    break
                else:
                    print("Invalid name! Enter a valid name.")

            # Validate Age
            while True:
                age = input("Enter New Age: ").strip()

                if age.isdigit() and int(age) > 0:
                    break
                else:
                    print("Invalid age! Enter a valid age.")

            # Validate Gender
            while True:
                gender = input("Enter New Gender: ").strip().capitalize()

                if gender in ["Male", "Female", "Other"]:
                    break
                else:
                    print("Enter Male, Female or Other.")

            # Validate Course
            while True:
                course = input("Enter New Course: ").strip()

                if course:
                    break
                else:
                    print("Course cannot be empty!")

            student["name"] = name
            student["age"] = age
            student["gender"] = gender
            student["course"] = course

            save_students()

            print("\nStudent Updated Successfully!")

            found = True
            break

    if found == False:
        print("Student not found!")

def delete_student():

    print("\n--- Delete Student ---")

    search_id = input("Enter Student ID to delete: ").strip()

    found = False

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found!")
            print("Student Name:", student["name"])

            confirm = input("Are you sure you want to delete? (yes/no): ").strip().lower()

            if confirm == "yes":
                students.remove(student)

                save_students()
                print("\nStudent Deleted Successfully!")
            else:
                print("\nDeletion Cancelled!")

            found = True
            break

    if found == False:
        print("Student not found!")

load_students()


print("\nWElcome to Student Management System!")
print("\nManage student records easily.")

while True:

    print("================================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Total registered students")
    print("7. Exit")

    choice = input("Enter your choice: ")
  
    print("You selected option:", choice)

    if choice=="1":
        add_student()
    elif choice=="2":
        view_students()
        input("\nPress Enter to continue...")
    elif choice=="3":
        search_student()
        input("\nPress Enter to continue...")
    elif choice=="4": 
        update_student()
        input("\nPress Enter to continue...")
    elif choice=="5":
        delete_student()
        input("\nPress Enter to continue...")
    elif choice=="6":
        print("\n--- Total Students ---")
        print("Total Registered Students:", len(students))

        if len(students)==0:
            print("No student registered yet!")
        input("\nPress Enter to continue...")
    elif choice=="7":
        confirm = input("Are you sure , You want to exit?(yes/no):").strip().lower()

        if confirm=="yes":
            print("Thank You for using our System!")
            break
        else:
            print("Returning to the main menu...")
    
    else:
            print("Invalid choice! Please select between 1 to 7!")