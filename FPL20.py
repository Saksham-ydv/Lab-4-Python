import pandas as pd

n = int(input("Enter number of students: "))
records = []

for i in range(n):
    name = input(f"Enter name of student {i + 1}: ")
    marks = float(input(f"Enter marks of {name}: "))
    records.append({"Name": name, "Marks": marks})

df = pd.DataFrame(records)
threshold = float(input("Enter minimum marks to qualify: "))

qualified = df[df["Marks"] >= threshold].sort_values(
    by="Marks", ascending=False
)

print("\nAll students:")
print(df.to_string(index=False))

print("\nStudents meeting the threshold (highest marks first):")
if qualified.empty:
    print("No students qualified.")
else:
    print(qualified.to_string(index=False))
