students = []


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


def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    try:
        mark = int(input("Enter student mark: "))

        if mark < 0 or mark > 100:
            print("Invalid mark. Enter 0 to 100.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    grade = get_grade(mark)

    student = {
        "name": name,
        "mark": mark,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully.")


def show_results():
    if not students:
        print("No students added yet.")
        return

    print(f"{'Name':<20}{'Mark':<10}{'Grade'}")
    print("-" * 35)

    for student in students:
        print(f"{student['name']:<20}{student['mark']:<10}{student['grade']}")

    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 35)
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")


while True:
    print("\nStudent Grade Manager")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
