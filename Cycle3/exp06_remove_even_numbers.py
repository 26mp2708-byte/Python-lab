list1 = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    num = int(input("Enter a number: "))
    list1.append(num)
list2 = []
for num in list1:
    if num % 2 != 0:
        list2.append(num)
print("Original list:", list1)
print("List after removing even numbers:", list2)
