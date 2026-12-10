import math
print("Quadratic Solution")
a = int(input("Enter first coeff: "))
b = int(input("Enter second coeff: "))
c = int(input("Enter third coeff: "))
d = b * b - 4 * a * c
if d > 0:
    r1 = (-b - math.sqrt(d)) / (2 * a)
    r2 = (-b + math.sqrt(d)) / (2 * a)
    print("roots are", r1, r2)
elif d == 0:
    r = -b / (2 * a)
    print("root is", r)
else:
    print("no real roots")
