f1 = open("input.txt", "r")
f2 = open("output.txt", "w")
lines = f1.readlines()
for i in range(len(lines)):
    if i % 2 == 0: # 0-based index -> odd lines (1st, 3rd, ...)
        f2.write(lines[i])
f1.close()
f2.close()
print("Odd lines copied successfully!")
