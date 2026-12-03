f = open("sample.txt", "r+")
print(f.read())

f.write("\nNew text")
f.close()