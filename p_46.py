import pandas as pd

data = {"rollno": [110, 108], "name": ["mitesh", "sidh"]}
df1 = pd.DataFrame(data)
df1.to_csv("students.csv", index=False)

df_csv = pd.read_csv("students.csv")
print("DataFrame from CSV:")
print(df_csv)
