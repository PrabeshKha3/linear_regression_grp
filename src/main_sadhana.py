import pandas as pd
df = pd.read_csv("data/data.csv")
print(df.head())
print("Dataset Shape:")
print(df.shape)
print("Dataset Information:")
print(df.info())
print("Statistical Summary:")
print(df.describe())