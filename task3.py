import pandas as pd

df = pd.read_csv("data.csv")

print(df.isna().sum())

#drop rows
df_clean = df.dropna()

#fill missing value
df_clean = df.copy()
df_clean["age"] = df_clean["age"].fillna(df_clean["age"].mean())

df_clean["gender"] = df_clean["gender"].fillna(df_clean["gender"].mode()[0])

numeric_cols = df.select_dtypes(include="number").columns
df_clean[numeric_cols] = df_clean[numeric_cols].fillna(df_clean[numeric_cols].mean())

print(df_clean)

df_clean.to_csv("cleaned_data.csv")


