class Shape:
    def area(self):
        print("calculating area")

class Rectangle(Shape):
    def area(self):
        print("area of rectangle:", 10 * 5)

class Square(Shape):
    def area(self):
        print("area of square:", 4 * 4)

s1 = Rectangle()
s2 = Square()

s1.area()
s2.area()
