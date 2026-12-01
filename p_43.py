class InvalidAgeError(Exception):
    pass

try:
    age = int(input("enter age:"))
    if age < 18:
        raise InvalidAgeError("age must be 18 or above")
    else:
        print("valid age")
except InvalidAgeError as e:
    print("exception:", e)
