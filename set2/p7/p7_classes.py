
# Name: Daniel Eidderf P. Manaois
# Section: IV-BSIT-A
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026
# Output layout inspired by a classmate's demonstration.


# Subject class
class Subject:
    def __init__(self, code, name):
        self.code = code
        self.name = name


# Student class
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    # Getter
    def get_grade(self):
        return self.__grade

    # Setter with validation
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True

        print(f"Invalid grade: {grade}. Grade must be 0-100.")
        return False

    # Update student information
    def update_info(self, name, grade):
        if self.set_grade(grade):
            self.name = name
            print("Student updated successfully.")

    # Display student information
    def display_info(self):
        print(f"ID: {self.student_id} | Name: {self.name} | Grade: {self.get_grade()}")


# Section class
class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"Section: {self.name} | Subject: {self.subject.code} - {self.subject.name}")

        for student in self.students:
            student.display_info()


def main():
    print("=== STUDENT MANAGEMENT SYSTEM ===")
    print("Name: Daniel Eidderf P. Manaois")

    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT-A", subject)

    # Create three student objects
    student1 = Student("001", "Jay-R Cadorna", 85)
    student2 = Student("002", "Matt Zacarias", 92)
    student3 = Student("003", "John Louie Caasi", 89)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Display original records
    print("\n--- ORIGINAL RECORDS ---")
    section.display_students()

    # Update the first student
    print("\n--- UPDATE STUDENT ---")
    student1.update_info("Ace Pacopac", 95)

    # Test invalid grade
    student1.set_grade(105)

    # Display updated records
    print("\n--- UPDATED RECORDS ---")
    section.display_students()


if __name__ == "__main__":
    main()
