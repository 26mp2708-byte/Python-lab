f = open("p3.txt", "r")
lines = []
for line in f:
    lines.append(line)
f.close()
print("Lines stored in the list:")
print(lines)
