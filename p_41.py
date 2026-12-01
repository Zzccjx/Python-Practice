try:
    print(10 / 0)
except ZeroDivisionError:
    print("ZeroDivisionError occurred")

try:
    num = int("abc")
except ValueError:
    print("ValueError occurred")

try:
    list1 = [10, 20]
    print(list1[5])
except IndexError:
    print("IndexError occurred")
