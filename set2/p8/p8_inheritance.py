
# Name: Daniel Eidderf P. Manaois
# Section: IV-BSIT-A
# Activity: P8 - Inheritance and Polymorphism
# Date: December 5, 2026


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Name: {self.name} | Age: {self.age}")


# Child class
class Student(Person):
    def __init__(self, name, age, course, year_level):
        super().__init__(name, age)
        self.course = course
        self.year_level = year_level

    # Method overriding
    def introduce(self):
        print(f"Student: {self.name} | Age: {self.age}")
        print(f"Course: {self.course} | Year: {self.year_level}")


# Child class
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Method overriding
    def introduce(self):
        print(f"Teacher: {self.name} | Age: {self.age}")
        print(f"Subject: {self.subject}")


def main():
    print("=== INHERITANCE AND POLYMORPHISM ===")
    print("Name: Daniel Eidderf P. Manaois")
    print("Section: IV-BSIT-A")

    # Create objects
    student1 = Student("Jay-R Cadorna", 21, "BSIT", 4)
    student2 = Student("John Louie Caasi", 22, "BSIT", 4)
    teacher1 = Teacher("Sir Carl Ferrer", 28, "Python Programming")

    # Store different objects in one list
    people = [student1, student2, teacher1]

    # Demonstrate polymorphism
    print("\n--- PERSON INTRODUCTIONS ---")

    for person in people:
        person.introduce()
        print("-" * 40)


if __name__ == "__main__":
    main()


# Inheritance allows Student and Teacher to reuse the
# name and age attributes from the Person class.
# The super() method calls the parent constructor.
# Both child classes override the introduce() method.
# Polymorphism allows the same method call to produce
# different outputs depending on the object's class.
