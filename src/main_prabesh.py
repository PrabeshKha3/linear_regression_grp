import pandas as pd 

df = pd.read_csv("data.csv")

print("Shape: ", df.shape)

print("\nFirst 5 rows: ", df.head())

print("\nSummary stats: ", df.describe())