f = open("sample.txt", "r")
data = f.read()

word = input("Enter word: ")
count = data.split().count(word)

print("Occurrences:", count)
f.close()