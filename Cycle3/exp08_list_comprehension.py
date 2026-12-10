numbers = [-5, 10, -2, 8, -3, 15]
positive = [x for x in numbers if x > 0]
print("Positive numbers:", positive)
n = int(input("Enter how many numbers: "))
numbers = []
for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)
square = [x*x for x in numbers]
print("Squares:", square)
word = input("Enter a word: ")
vowels = [x for x in word if x in "aeiouAEIOU"]
print("Vowels:", vowels)
word = input("Enter a word: ")
ordinal = [ord(x) for x in word]
print("Ordinal values:", ordinal)
