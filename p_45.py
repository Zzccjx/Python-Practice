import pandas as pd

data = {
    "name": ["mitesh", "sidh", "keval", "vimal"],
    "marks": [85, 90, 78, 88]
}

df = pd.DataFrame(data)
print(df)
print("head:\n", df.head(2))
print("describe:\n", df.describe())
print("max marks:", df["marks"].max())
print("min marks:", df["marks"].min())
