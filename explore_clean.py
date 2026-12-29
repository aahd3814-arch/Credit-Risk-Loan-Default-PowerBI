import pandas as pd

df = pd.read_csv("raw_data/credit_risk_dataset.csv")
print("Shape:", df.shape)
print(df.columns.tolist())
print(df.isnull().sum())
print(df["loan_status"].value_counts(dropna=False))