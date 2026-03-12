# -------------------------------
# Student Gradebook Program
# -------------------------------

# Dictionary to store students and their grades
gradebook = {}


# Function to check and return a valid student name
# Only letters are allowed (no numbers)
def get_valid_name():
    while True:
        name = input("Enter student name: ")

        if name.isalpha():  # Accept only alphabetic names
            return name
        else:
            print("Error: Name must contain only letters.")


# Function to add a new student
def add_student(name):
    if name not in gradebook:
        gradebook[name] = {}  # Create empty dictionary for subjects
        print(f"{name} added successfully.")
    else:
        print("Student already exists.")


# Function to add subject and grade
def add_grade(name, subject, grade):
    if name in gradebook:
        gradebook[name][subject] = grade
        print(f"Grade added for {subject}.")
    else:
        print("Student not found.")


# Function to calculate average grade
def calculate_average(name):
    if name in gradebook:
        grades = gradebook[name].values()

        if len(grades) == 0:
            return 0

        return sum(grades) / len(grades)

    return 0


# Function to display all students and their grades
def display_students():

    if len(gradebook) == 0:
        print("No students in the gradebook.")
        return

    for student, subjects in gradebook.items():

        print("\n----------------------")
        print("Student:", student)

        for subject, grade in subjects.items():
            print(f"{subject} : {grade}")

        avg = calculate_average(student)
        print("Average:", avg)


# -------------------------------
# Main Menu
# -------------------------------

while True:

    print("\n====== Gradebook Menu ======")
    print("1. Add Student")
    print("2. Add Grade")
    print("3. Show Gradebook")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = get_valid_name()   # Name validation used here
        add_student(name)

    elif choice == "2":
        name = get_valid_name()   # Name validation used here
        subject = input("Enter subject name: ")
        grade = float(input("Enter grade: "))
        add_grade(name, subject, grade)

    elif choice == "3":
        display_students()

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")