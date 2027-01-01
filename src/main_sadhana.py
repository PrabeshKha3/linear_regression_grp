import pandas as pd
df = pd.read_csv("data/data.csv")
print(df.head())
print("Dataset Shape:")
print(df.shape)
print("Dataset Information:")
print(df.info())
print("Statistical Summary:")
print(df.describe())
X = df.drop("final_grade", axis=1)
y = df["final_grade"]
print("Feature shape:", X.shape)
print("Target shape:", y.shape)