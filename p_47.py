import pandas as pd

data = {
    "name": ["mitesh", "sidh", "raj"],
    "marks": [85, None, 78]
}

df = pd.DataFrame(data)
print("original:\n", df)

print("after fillna:\n", df.fillna(0))
print("after dropna:\n", df.dropna())
