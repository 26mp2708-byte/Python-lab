import csv
data = {
    "Name": ["Anu", "Rahul", "Meera"],
    "Age": [20, 21, 19],
    "Course": ["Python", "Java", "C++"]
}
with open("student.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(data.keys())
    writer.writerows(zip(*data.values()))
print("Data written successfully!")
with open("student.csv", "r") as f:
    reader = csv.reader(f)
    print("\nContents of CSV file:")
    for row in reader:
        print(row)
