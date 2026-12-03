f = open("sample.txt", "r")

f.seek(5)
data = f.read()
print(data)

f.close()