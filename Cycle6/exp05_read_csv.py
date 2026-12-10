import csv
f = open("s.csv", "r")
reader = csv.reader(f)
for row in reader:
    print(row)
f.close()
