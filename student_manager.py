from student import Student

class StudentManager:

    def __init__(self):
        self.students = []

    def add_student(self):
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")

        student = Student(roll_no, name, age, course)
        self.students.append(student)

        print("Student Added Successfully!")

    def display_students(self):
        if len(self.students) == 0:
            print("No Records Found!")
            return

        for student in self.students:
            print("------------------")
            print("Roll No:", student.roll_no)
            print("Name:", student.name)
            print("Age:", student.age)
            print("Course:", student.course)

    def search_student(self):
        roll_no = input("Enter Roll No to Search: ")

        for student in self.students:
            if student.roll_no == roll_no:
                print("Student Found!")
                print(student.roll_no)
                print(student.name)
                print(student.age)
                print(student.course)
                return

        print("Student Not Found!")

    def update_student(self):
        roll_no = input("Enter Roll No to Update: ")

        for student in self.students:
            if student.roll_no == roll_no:
                student.name = input("New Name: ")
                student.age = int(input("New Age: "))
                student.course = input("New Course: ")

                print("Record Updated Successfully!")
                return

        print("Student Not Found!")

    def delete_student(self):
        roll_no = input("Enter Roll No to Delete: ")

        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)

                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")