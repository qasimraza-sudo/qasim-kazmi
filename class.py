# from abc import ABC, abstractmethod

# class Animal(ABC):
#     @abstractmethod
#     def make_sound(self):
#         pass

#     def move(self):
#         return "moving"


# class Dog(Animal):
#     def make_sound(self):
#         return "bark"


# class Cat(Animal):
#     def make_sound(self):
#         return "meow"


# dog1 = Dog()
# cat1 = Cat()

# print(dog1.make_sound())
# print(cat1.make_sound())
# print(dog1.move())
# print(cat1.move())

from abc import ABC, abstractmethod
class coursebase(ABC):
    @abstractmethod
    def enroll_student(self, student_name):
        pass
    def drop_student(self, student_name):
        pass
    def display_course(self):
        pass

class course(coursebase):
    def __init__(self, course_name):
        self.__course_name = course_name
        self.__students = []

    def enroll_student(self, student_name):
        self.__students.append(student_name)
        print(f"{student_name} has been enrolled in {self.__course_name}.")

    def drop_student(self, student_name):
        if student_name in self.__students:
            self.__students.remove(student_name)
            print(f"{student_name} has been dropped from {self.__course_name}.")
        else:
            print(f"{student_name} is not enrolled in {self.__course_name}.")

    def display_course(self):
        print(f"Course: {self.__course_name}")
        print("Enrolled Students:")
        for student in self.__students:
            print(f"- {student}")
course1 = course("Mathematics")
course1.enroll_student("Alice")
course1.enroll_student("Bob")
course1.display_course()
course1.drop_student("Alice")
course1.display_course()