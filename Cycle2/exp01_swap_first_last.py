s = input("Enter a String: ")
if len(s) > 1:
    s = s[-1] + s[1:-1] + s[0]
print("Modified String:", s)
