import pandas as pd 
from pathlib import Path 

BASE_DIR = Path(__file__).resolve().parent.parent


df = pd.read_csv(BASE_DIR / "data" / "data.csv")

correlations = df.corr(numeric_only=True)
print(correlations["final_grade"].sort_values(ascending=False))
