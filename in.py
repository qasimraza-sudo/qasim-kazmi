# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname

#     def printname(self):
#         print(self.firstname, self.lastname)


# class SchoolInfo:
#     def __init__(self, school_name):
#         self.schoolName = school_name


# class Student(Person, SchoolInfo):
#     def __init__(self, fname, lname, school_name, year):
#         Person.__init__(self, fname, lname)
#         SchoolInfo.__init__(self, school_name)
#         self.graduationyear = year

#     def welcome(self):
#         print("Welcome", self.firstname, self.lastname, 
#               "graduated in", self.graduationyear, 
#               "from", self.schoolName)


# obj = Student("kamran", "khan", "ABC High School", 2024)
# obj.printname()
# obj.welcome()


class person:
    def __init__(self, name):
        self.name = name
class student(person):
    def study(self):
        print(self.name, "is studying")

class teacher(person):
    def teach(self):
        print(self.name, "is teaching")

class monitor(person):
    def monitor_duty(self):
        print(self.name, "is on monitor duty")

obj_student = student("Ali")
obj_teacher = teacher("Hussain")
obj_monitor = monitor("Qasim")

obj_student.study()
obj_teacher.teach()
obj_monitor.monitor_duty()
