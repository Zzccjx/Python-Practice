from abc import ABC, abstractmethod

# encapsulation
class Account:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        print("balance:", self.__balance)

acc = Account(1000)
acc.deposit(500)
acc.get_balance()

# abstraction
class Course(ABC):
    @abstractmethod
    def duration(self):
        pass

class MCA(Course):
    def duration(self):
        print("MCA duration is 2 years")

c = MCA()
c.duration()
