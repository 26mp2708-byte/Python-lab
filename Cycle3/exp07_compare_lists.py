list1 = []
list2 = []
n1 = int(input("Enter the size of first list: "))
for i in range(n1):
    a = int(input("Enter a number: "))
    list1.append(a)
n2 = int(input("Enter the size of second list: "))
for i in range(n2):
    b = int(input("Enter a number: "))
    list2.append(b)
if len(list1) == len(list2):
    print("Both lists have the same length")
else:
    print("Both lists have different lengths")
if sum(list1) == sum(list2):
    print("Both lists have the same sum")
else:
    print("Both lists have different sums")
common = []
for x in list1:
    if x in list2:
        if x not in common:
            common.append(x)
if len(common) > 0:
    print("Common values are:", common)
else:
    print("No common values")
