class Student:
    college = "marwadi"

    def __init__(self, name):
        self.name = name

    def instance_method(self):
        print("student name:", self.name)

    @classmethod
    def class_method(cls):
        print("college name:", cls.college)

    @staticmethod
    def static_method(a, b):
        print("total:", a + b)

s1 = Student("mitesh")
s1.instance_method()
Student.class_method()
Student.static_method(10, 20)
