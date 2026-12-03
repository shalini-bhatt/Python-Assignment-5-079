name = input("Enter name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")

f = open("student.txt", "w")
f.write("Name: " + name + "\n")
f.write("Roll Number: " + roll + "\n")
f.write("Marks: " + marks)
f.close()