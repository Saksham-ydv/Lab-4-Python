import pandas as pd

n = int(input().strip())
records = []

for _ in range(n):
    category, value = input().split()
    records.append({
        "Category": category,
        "Value": None if value.upper() == "NA" else value
    })

df = pd.DataFrame(records)
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = int(df["Value"].isna().sum())

category_means = df.groupby("Category")["Value"].transform("mean")
df["Value"] = df["Value"].fillna(category_means)

print("Missing values filled:", missing_count)
print("Category averages:")
averages = df.groupby("Category")["Value"].mean().sort_index()
for category, average in averages.items():
    print(f"{category}: {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)
print("Cleaned data saved to cleaned_data.csv")
