# Import pandas
import pandas as pd

# -----------------------------
# 1. Load CSV File
# -----------------------------
df = pd.read_csv("data.csv")

# -----------------------------
# 2. Inspect the Dataset
# -----------------------------
print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# 3. Data Cleaning
# -----------------------------
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())

df["Name"] = df["Name"].fillna("Unknown")
df["Gender"] = df["Gender"].fillna("Unknown")
df["Department"] = df["Department"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# -----------------------------
# 4. Filtering
# -----------------------------
print("\nStudents with Marks greater than 80")
filtered = df[df["Marks"] > 80]
print(filtered)

# -----------------------------
# 5. Grouping
# -----------------------------
print("\nAverage Marks by Department")
group = df.groupby("Department")["Marks"].mean()
print(group)

# -----------------------------
# 6. Aggregation
# -----------------------------
print("\nAggregation Results")
agg = df.groupby("Department")["Marks"].agg(
    ['count', 'sum', 'mean', 'max', 'min']
)
print(agg)

# -----------------------------
# Save Cleaned Dataset
# -----------------------------
df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully.")
