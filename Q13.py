f = open("data.txt", "w")

lines = ["Hello\n", "Welcome\n", "Python Programming\n"]
f.writelines(lines)

f.close()