class Person:
    def show_person(self):
        print("this is person class")

class Student(Person):
    def show_student(self):
        print("this is student class")

class MCAStudent(Student):
    def show_mca(self):
        print("this is mca student class")

obj1 = MCAStudent()
obj1.show_person()
obj1.show_student()
obj1.show_mca()

# multiple inheritance
class Sports:
    def show_sports(self):
        print("sports activity")

class Result(Student, Sports):
    def show_result(self):
        print("final result")

obj2 = Result()
obj2.show_student()
obj2.show_sports()
obj2.show_result()
