n = int(input("Enter a number: "))
num = n
l = len(str(num))
s = 0
while (num > 0):
    d = num % 10
    s = s + d ** l
    num = num // 10
if (n == s):
    print("Armstrong")
else:
    print("Not Armstrong")
