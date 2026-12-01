class A:
    def show(self):
        print("class A")

class B(A):
    def show(self):
        print("class B")

class C(A):
    def show(self):
        print("class C")

class D(B, C):
    pass

obj = D()
obj.show()
print("MRO:", D.mro())

# magic methods
class Number:
    def __init__(self, val):
        self.val = val

    def __add__(self, other):
        return self.val + other.val

    def __str__(self):
        return str(self.val)

n1 = Number(10)
n2 = Number(20)
print("str:", n1)
print("addition:", n1 + n2)
