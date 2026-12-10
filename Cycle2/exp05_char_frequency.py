s = input("Enter a String: ")
s2 = ""
for char in s:
    if s2.find(char) == -1:
        print(f"{char}: {s.count(char)}")
        s2 += char
