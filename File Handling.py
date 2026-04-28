# R - Read
# A - Append
# W - Write
# X - Create

# READ - read if it doesn't exist
import os
f = open("firstfile.txt")
#print(f.read())
#print(f.read(4))
print(f.readline())

for lines in f:
    print(lines)
f.close()

# Append - add to a file
f = open("firstfile.txt", "a")
print(f.write("Jude"))
f.close()

f = open("firstfile.txt")
print(f.read())
f.close()

# Write - overwrite
f = open("ant.txt","w")
f.close()

if os.path.exists("outline.txt"):
    os.remove("outline.txt")
else:
    print("the file youu wish to delete does not exist")

with open("ant.txt", "w") as f:
    content = f.write("we are getting there")
    print(content)

with open("ant.txt") as f:
    content=f.read()
    print(content)
