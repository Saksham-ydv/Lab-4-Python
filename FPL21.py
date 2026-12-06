import pandas as pd

file_name = input("Enter CSV file name (for example, sample_data.csv): ")
group_column = input("Enter grouping column (for example, Department): ")
numeric_column = input("Enter numeric column to clean (for example, Salary): ")

df = pd.read_csv(file_name)

if group_column not in df.columns or numeric_column not in df.columns:
    raise ValueError("The entered column name was not found in the CSV file.")

df[numeric_column] = pd.to_numeric(df[numeric_column], errors="coerce")
overall_mean = df[numeric_column].mean()

if pd.isna(overall_mean):
    raise ValueError("The selected numeric column has no valid values.")

group_means = df.groupby(group_column)[numeric_column].transform("mean")
df[numeric_column] = df[numeric_column].fillna(group_means)
df[numeric_column] = df[numeric_column].fillna(overall_mean)

output_file = "cleaned_data.csv"
df.to_csv(output_file, index=False)

print("\nCleaned data:")
print(df.to_string(index=False))
print(f"\nCleaned file saved as {output_file}")
