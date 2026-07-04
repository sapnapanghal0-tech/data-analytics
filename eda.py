import pandas as pd

df = pd.read_csv("books.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Books:", len(df))
df["Price"] = df["Price"].str.replace("£", "", regex=False)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

print("\nStatistics:")
print(df.describe())

print("\nHighest Price:")
print(df["Price"].max())

print("Lowest Price:")
print(df["Price"].min())

print("Average Price:")
print(df["Price"].mean())