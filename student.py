class student:
    all_students = []
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks


    def update_marks(self, new_marks):
        self.marks = new_marks

    def show_details(self):
        print(f"\n Student Details:")
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Marks: {self.marks}")

    @classmethod
    def find_student_by_roll_number(cls, roll_number):
        for student in cls.all_students:
            if student.roll_number == roll_number:
                return student
        return None

    
    @classmethod
    def add_student(cls):
        name = input("Enter student name: ")
        roll_number = input("Enter student roll number: ")
        marks = int(input("Enter student marks: "))
        student = cls(name, roll_number, marks)
        cls.all_students.append(student)
        print(f"Student {name} added successfully.")

    @classmethod
    def update_student_marks(cls):
        roll_number = input("Enter student roll number to update marks:")
        student = cls.find_student_by_roll_number(roll_number)
        if student:
            new_marks = int(input("Enter new marks: "))
            student.update_marks(new_marks)
            print(f"Marks for student {student.name} updated successfully.!")
        else:
            print("Student not found.")


    @classmethod
    def show_all_students(cls):
        if not cls.all_students:
            print("No students found.")
            return
        for student in cls.all_students:
            student.show_details()
                                  
            

def menu():
    while True:
        print("\n ========== Student Management System ========== ")
        print("1. Add Student")
        print("2. update Marks")
        print("3. Show All Students")
        print("4. Exit")

        choice = int(input("Enter your option(1-4): "))
        if choice == 1:
            student.add_student()
        elif choice == 2:
            student.update_student_marks()
        elif choice == 3:
            student.show_all_students()
        elif choice == 4:
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()