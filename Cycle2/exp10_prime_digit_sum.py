num = input("Enter a number: ")
sum = 0
for i in num:
    sum += int(i)
flag = True
if sum <= 1:
    flag = False
else:
    for i in range(2, int(sum/2)+1):
        if sum % i == 0:
            flag = False
            break
if flag:
    print(sum)
else:
    print("Sum is not prime")
