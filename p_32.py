class Student:
    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno
        print("constructor called")

    def show(self):
        print("name:", self.name, "rollno:", self.rollno)

    def __del__(self):
        print("destructor called")

s1 = Student("mitesh", 4110)
s1.show()
del s1


