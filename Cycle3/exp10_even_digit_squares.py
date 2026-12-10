numbers = []
for i in range(1000, 10000):
    if int(i ** 0.5) ** 2 == i:
        s = str(i)
        if all(int(digit) % 2 == 0 for digit in s):
            numbers.append(i)
print("Four-digit perfect square numbers with all even digits:")
print(numbers)
