import os

os.rename("sample.txt", "new.txt")

f = open("new.txt", "r")
print(f.read())
f.close()