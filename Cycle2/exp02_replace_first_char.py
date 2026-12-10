s = input("Enter a String: ")
result = s[0] + s[1:].replace(s[0], '$')
print("Modified String:", result)
