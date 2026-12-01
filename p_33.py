class Student:
    college = "marwadi university"

    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno

s1 = Student("mitesh", 110)
s2 = Student("sidh", 108)

print(s1.name, s1.rollno, s1.college)
print(s2.name, s2.rollno, s2.college)
