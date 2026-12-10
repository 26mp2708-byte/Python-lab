age = int(input("Enter the age: "))
if age < 10:
    rate = 7
elif age >= 10 and age < 60:
    rate = 10
elif age >= 60:
    rate = 5
print("the rate is", rate)
