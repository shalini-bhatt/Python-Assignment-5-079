f = open("sample.txt", "a+")
f.write("\nNew text")

f.seek(0)
print(f.read())

f.close()