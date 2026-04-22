import pandas as pd
import numpy as np

# 1. CREATING A DATAFRAME
data = [
  {"Name": "Aarav", "Age": 22, "Marks": 88},
  {"Name": "Priya", "Age": 21, "Marks": 73},
  {"Name": "Rohan", "Age": 23, "Marks": 55},
]

df = pd.DataFrame(data)
print("1. DataFrame Created:\n", df)

# 2. DISPLAYING DATA
'''
print("\n2. First 3 rows:\n", df.head())
print("Last 3 rows:\n", df.tail())
print("Shape:", df.shape)
print("Column Names:", df.columns.tolist())
print("Data Types:\n", df.dtypes)

# 3. ACCESSING DATA
print("\n3. Marks Column:\n", df["Marks"])
print("Name and Marks:\n", df[["Name", "Marks"]])
print("Row by index (iloc):\n", df.iloc[0])
print("Row by label (loc):\n", df.loc[0])
'''
# 4. FILTERING DATA
high_marks = df[df["Marks"] > 60]
print("\n4. Students with Marks > 60:\n", high_marks)

young = df[df["Age"] < 23]
print("Students with Age < 23:\n", young)

# 5. ADDING A COLUMN
df["Grade"] = ["A", "B", "C"]
print("\n5. After Adding Grade Column:\n", df)

# 6. UPDATING A COLUMN
df.loc[df["Marks"] < 60, "Marks"] += 5
print("\n6. After Marks Boost for students below 60:\n", df)

# 7. COMBINED COLUMN AND BOOLEAN VALUED COLUMN
# percentage out of 100
df["Percent"] = (df["Marks"] / 100) * 100

# pass or fail flag (boolean column)
df["Pass"] = df["Marks"] >= 60

# grade label using apply()
df["Grade"] = df["Marks"].apply(lambda x:
    "A" if x > 80 else "B" if x > 60 else "C")

# combine two columns
df["Name_Grade"] = df["Name"] + " - " + df["Grade"]

print("\n7. Combined columns and boolean valued column:\n", df)

# 8. DELETING A COLUMN
df = df.drop(columns=["Grade"])
print("\n8. After Deleting Grade Column:\n", df)
df = df.drop(columns=['Percent', 'Pass', 'Name_Grade'])
print("\n8. After Deleting multiple Columns\n", df)

# 9. SORTING DATA
asc_df = df.sort_values("Marks")
print("\n9. Sorted by Marks (Ascending):\n", asc_df)

desc_df = df.sort_values("Marks", ascending=False)
print("Sorted by Marks (Descending):\n", desc_df)

# 10. GROUPING DATA
df["Stream"] = ["Science", "Science", "Arts"]

avg_marks = df.groupby("Stream")["Marks"].mean()
print("\n10. Average Marks per Stream:\n", avg_marks)

stream_count = df.groupby("Stream")["Name"].count()
print("Student Count per Stream:\n", stream_count)

# 11. STATISTICAL SUMMARY
print("\n11. Statistical Summary:\n", df.describe())
print("Mean Marks:", df["Marks"].mean())
print("Max Marks:", df["Marks"].max())
print("Min Marks:", df["Marks"].min())

# 12. HANDLING MISSING VALUES
#     - Add Karan with NaN Age
#     - fillna on Priya
#     - dropna removes Karan
df.loc[1, "Age"] = None

new_row = {"Name": "Karan", "Age": np.nan, "Marks": 67, "Stream": "Arts"}
df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

print("\n12. DataFrame with missing values:\n", df)
print("Null Count:\n", df.isnull().sum())

df.loc[df["Name"] == "Priya", "Age"] = df.loc[df["Name"] == "Priya", "Age"].fillna(21)
print("After fillna for Priya:\n", df)

df = df.dropna(subset=["Age"])
print("After dropna (Karan removed):\n", df)

# 13. SAVING AND READING A CSV
df.to_csv("students.csv", index=False)
print("\n13. Data saved to students.csv")

df_read = pd.read_csv("students.csv")
print("Data read from students.csv:\n", df_read)