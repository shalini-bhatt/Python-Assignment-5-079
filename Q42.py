import os

name = "sample.txt"

print("File name:", os.path.basename(name))
print("File size:", os.path.getsize(name), "bytes")
print("File path:", os.path.abspath(name))