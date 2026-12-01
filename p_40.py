f = open("pointer.txt", "w")
f.write("marwadi university")
f.close()

f = open("pointer.txt", "r")
print("initial position:", f.tell())
print("read 7 chars:", f.read(7))
print("current position:", f.tell())

f.seek(0)
print("after seek(0):", f.tell())
print("full text:", f.read())
f.close()
