import pandas as pd 
from pathlib import Path 

BASE_DIR = Path(__file__).resolve().parent.parent


df = pd.read_csv(BASE_DIR / "data" / "data.csv")

