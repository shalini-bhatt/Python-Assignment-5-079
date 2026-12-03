f = open("sample.txt", "w+")
f.write("Hello Python")

f.seek(0)
print(f.read())

f.close()