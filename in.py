class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)


class SchoolInfo:
    def __init__(self, school_name):
        self.schoolName = school_name


class Student(Person, SchoolInfo):
    def __init__(self, fname, lname, school_name, year):
        Person.__init__(self, fname, lname)
        SchoolInfo.__init__(self, school_name)
        self.graduationyear = year

    def welcome(self):
        print("Welcome", self.firstname, self.lastname, 
              "graduated in", self.graduationyear, 
              "from", self.schoolName)


obj = Student("qasim", "kazmi", "Qamar- E -Bani Hashim Higher Secondary School", 2025)
obj.printname()
obj.welcome()


class person:
    def __init__(self, name):
        self.name = name

class student(person):
    def study(self):
        print(self.name, "is studying")
    def role(self):
        print("student attend the classes")

class teacher(person):
    def teach(self):
        print(self.name, "is teaching")
    def role(self):
        print("teacher conduct classes")

class monitor(person):
    def monitor_duty(self):
        print(self.name, "is on monitor duty")
    def role(self):
        print("monitor manage classes")

def describe_role(obj):
    obj.role()

obj_student = student("Ali")
obj_teacher = teacher("Hussain")
obj_monitor = monitor("Qasim")

describe_role(obj_student)
describe_role(obj_teacher)
describe_role(obj_monitor)

obj_student.study()
obj_teacher.teach()
obj_monitor.monitor_duty()
