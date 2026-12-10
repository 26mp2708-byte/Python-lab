color_list1 = input("Enter colors for list 1: ").split()
color_list2 = input("Enter colors for list 2: ").split()
result = []
for color in color_list1:
    if color not in color_list2:
        result.append(color)
print("Colors in list 1 but not in list 2:", result)
