n = int(input("Enter number: "))

f = open("table.txt", "w")

for i in range(1, 11):
    f.write(str(n) + " x " + str(i) + " = " + str(n * i) + "\n")

f.close()