f = open("students.txt", "w")

for i in range(5):
    name = input("Enter student name: ")
    f.write(name + "\n")

f.close()