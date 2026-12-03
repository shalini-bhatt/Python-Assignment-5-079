file = open("data.txt", "r")

content = file.read()

print("Total characters:", len(content))

file.close()