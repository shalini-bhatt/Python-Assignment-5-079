text = input("Enter text: ")

f = open("data.txt", "w")
f.write(text)
f.close()