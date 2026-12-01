try:
    num1 = int(input("enter first number:"))
    num2 = int(input("enter second number:"))
    res = num1 / num2
except ZeroDivisionError:
    print("cannot divide by zero")
except ValueError:
    print("invalid input")
else:
    print("division is:", res)
finally:
    print("execution completed")
