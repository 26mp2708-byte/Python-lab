limit = int(input("Enter limit: "))
sum = 0
for i in range(1, limit+1):
    if i % 6 == 0 and i % 4 != 0:
        sum += i
print(sum)
