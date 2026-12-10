s1 = input("Enter first String: ")
s2 = input("Enter second String: ")
temp = s1[1]
s1 = s1[0] + s2[1] + s1[2:]
s2 = s2[0] + temp + s2[2:]
print(s1 + " " + s2)
