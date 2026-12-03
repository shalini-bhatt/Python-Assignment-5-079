file = open("data.txt", "r")

word = input("Enter a word to search: ")

for line in file:
    if word in line:
        print(line, end="")

file.close()