limit = int(input("Enter a limit: "))
prime = []
for i in range(2, limit+1):
    flag = True
    for j in range(2, int(i/2)+1):
        if i % j == 0:
            flag = False
            break
    if flag:
        prime.append(i)
for i in range(0, len(prime), 2):
    print(prime[i])
