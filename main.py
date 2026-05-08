# List to store student records
students = []


# Function to calculate grade
def calculate_grades(score):
    if score >= 80:
        return "A (Excellent)"
    elif score >= 70:
        return "B (Very Good)"
    elif score >= 60:
        return "C (Good)"
    elif score >= 50:
        return "D (Pass)"
    else:
        return "F (Fail)"


# Function to add student
def add_student():
    # Validate name - letters only
    while True:
        name = input("Enter Student Name: ").strip()
        if not name:
            print("Name cannot be empty.")
            continue
        if not name.replace(" ", "").isalpha():
            print("Error: Only letters allowed. No numbers.")
            continue
        if len(name) < 2:
            print("Error: Name must be at least 2 letters.")
            continue
        break

    student_id = input("Enter Student ID: ").strip()

    # Validate score
    while True:
        try:
            score = int(input("Enter Student Score (0-100): "))
            if 0 <= score <= 100:
                break
            else:
                print("Error: Score must be between 0 and 100.")
        except ValueError:
            print("Error: Please enter a valid number.")

    grade = calculate_grades(score)

    student = {
        "name": name.title(),
        "id": student_id,
        "score": score,
        "grade": grade
    }

    students.append(student)  # FIXED: append dict, not string
    print("Student added successfully\n")


# Function to display students
def display_students():
    if len(students) == 0:  # FIXED: check students list, not "student"
        print("No student found\n")
    else:
        print("\n--- Student Records ---")
        for student in students:
            print(f"Name: {student['name']}")
            print(f"ID: {student['id']}")
            print(f"Score: {student['score']}")
            print(f"Grade: {student['grade']}")
            print("-------------------")
        print()


# Main program (menu)
while True:
    print("===== Student Record System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        print("Exit program...")
        break
    else:
        print("Invalid choice, please try again\n")