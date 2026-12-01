f = open("data.txt", "w")
f.write("hello mitesh\n")
f.close()

f = open("data.txt", "a")
f.write("course mca\n")
f.close()

f = open("data.txt", "r")
print("file content:")
print(f.read())
f.close()


