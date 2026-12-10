li = []
size_li = int(input("Enter the size:"))
for value in range(size_li):
    enter_value = int(input("Enter the number:"))
    li.append(enter_value)
total = 0
for i in li:
    total = total + i
print(f"total sum of list is {total}")
