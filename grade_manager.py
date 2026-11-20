# Student Grade Manager

# Store student records
students = []


# Function to calculate grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Function to add a student
def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Error: Name cannot be empty.")
        return

    try:
        mark = int(input("Enter student marks (0-100): "))

        if mark < 0 or mark > 100:
            print("Error: Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Error: Please enter a valid number.")
        return

    student = {
        "name": name,
        "mark": mark,
        "grade": get_grade(mark)
    }

    students.append(student)

    print("Student added successfully!")


# Function to display results
def show_results():

    if not students:
        print("No student records available.")
        return

    print("\n" + "=" * 40)
    print(f"{'Name':<15}{'Mark':<10}{'Grade':<10}")
    print("=" * 40)

    marks = []

    for student in students:
        print(
            f"{student['name']:<15}"
            f"{student['mark']:<10}"
            f"{student['grade']:<10}"
        )

        marks.append(student["mark"])

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("=" * 40)
    print(f"Average : {average:.1f}")
    print(f"Highest : {highest}")
    print(f"Lowest  : {lowest}")
    print("=" * 40)


# Main menu
while True:

    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Thank you for using Student Grade Manager!")
        break

    else:
        print("Invalid choice. Please enter 1, 2 or 3.")