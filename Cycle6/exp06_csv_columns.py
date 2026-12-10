import csv
f = open("student.csv", "r")
data = csv.reader(f)
for row in data:
    print(row[0], row[2])
f.close()
