
# Name: Daniel Eidderf P. Manaois
# Section: IV-BSIT-A
# Activity: P5 - Student Information File System
# Date: December 2, 2026

from pathlib import Path

# Locate students.txt in the same folder as this program.
FILE_NAME = Path(__file__).resolve().parent / "students.txt"


# Load existing student records from the text file.
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    student_id, name, section, average = (
                        line.strip().split("|")
                    )

                    students.append({
                        "id": student_id,
                        "name": name,
                        "section": section,
                        "average": float(average)
                    })

    except FileNotFoundError:
        print("No existing student file found.")

    return students


# Convert a student dictionary into one line of text.
def format_record(student):
    return (
        f"{student['id']}|"
        f"{student['name']}|"
        f"{student['section']}|"
        f"{student['average']:.2f}\n"
    )


# Save a new student using append mode.
def append_student(student):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(format_record(student))


# Save all records after updating a student.
def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in students:
            file.write(format_record(student))


# Validate text input to protect the file format.
def input_text(message):
    while True:
        value = input(message).strip()

        if not value or "|" in value:
            print("Error: Please enter valid information.")
        else:
            return value


# Validate the student's general average.
def input_average():
    while True:
        try:
            average = float(input("Enter general average: "))

            if 0 <= average <= 100:
                return average

            print("Error: Average must be from 0 to 100.")

        except ValueError:
            print("Error: Please enter a valid number.")


# Find a student using their student ID.
def find_student(students, student_id):
    for student in students:
        if student["id"].lower() == student_id.lower():
            return student

    return None


# Display an individual student's information.
def display_student(student):
    print(f"Student ID : {student['id']}")
    print(f"Full Name  : {student['name']}")
    print(f"Section    : {student['section']}")
    print(f"Average    : {student['average']:.2f}")


# Add a new student record.
def add_student(students):
    print("\n=== ADD STUDENT ===")

    student_id = input_text("Enter student ID: ")

    if find_student(students, student_id):
        print("Error: Student ID already exists.")
        return

    name = input_text("Enter full name: ")
    section = input_text("Enter course/section: ")
    average = input_average()

    student = {
        "id": student_id,
        "name": name,
        "section": section,
        "average": average
    }

    try:
        append_student(student)
        students.append(student)
        print("Student added and saved successfully.")

    except OSError:
        print("Error: Unable to save student record.")


# Display all saved student records.
def display_students(students):
    print("\n=== STUDENT RECORDS ===")

    if not students:
        print("No student records available.")
        return

    for number, student in enumerate(students, start=1):
        print(f"\nStudent #{number}")
        display_student(student)
        print("-" * 40)

    print(f"Total students: {len(students)}")


# Search for a student by ID.
def search_student(students):
    print("\n=== SEARCH STUDENT ===")

    student_id = input_text("Enter student ID: ")
    student = find_student(students, student_id)

    if student:
        print("\nStudent found!")
        display_student(student)
    else:
        print("Student not found.")


# Update an existing student's information.
def update_student(students):
    print("\n=== UPDATE STUDENT ===")

    student_id = input_text("Enter student ID: ")
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    print("\nCurrent information:")
    display_student(student)

    print("\nEnter new information:")

    updated_student = {
        "id": student["id"],
        "name": input_text("Enter new full name: "),
        "section": input_text("Enter new course/section: "),
        "average": input_average()
    }

    index = students.index(student)

    # Prepare the updated records before saving.
    updated_records = students.copy()
    updated_records[index] = updated_student

    try:
        save_students(updated_records)
        students[index] = updated_student

        print("\nStudent updated and saved successfully.")
        display_student(updated_student)

    except OSError:
        print("Error: Unable to save updated record.")


# Main menu of the program.
def main():
    print("=" * 45)
    print("    STUDENT INFORMATION FILE SYSTEM")
    print("=" * 45)
    print("Name: Daniel Eidderf P. Manaois")
    print("Section: IV-BSIT-A")
    print("Activity: P5 - File Input and Output")
    print("=" * 45)

    try:
        students = load_students()

    except (OSError, ValueError):
        print("Error: Unable to load student records.")
        return

    print(f"Student records loaded: {len(students)}")

    while True:
        print("\n=== MAIN MENU ===")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
