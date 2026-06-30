class Student:
    def __init__(self, name):
        self.name = name


class StudentPrinter:
    def print_details(self, student):
        print("Student Name:", student.name)


student = Student("John")
printer = StudentPrinter()
printer.print_details(student)