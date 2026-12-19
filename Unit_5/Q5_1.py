# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np
from pathlib import Path

folder = Path(__file__).resolve().parent

df = pd.DataFrame({
    "Order_ID": range(101, 116),
    "Date": pd.date_range("2026-12-01", periods=15),
    "Region": ["North","South","East","West",np.nan]*3,
    "Category": ["Electronics","Clothing","Food"]*5,
    "Product": ["Mouse","Shirt","Rice"]*5,
    "Units_Sold": [5,8,10,4,np.nan,7,12,6,9,3,8,11,5,7,10],
    "Unit_Price": [500,800,60,500,800,np.nan,500,800,60,500,800,60,500,800,60]
})

df = pd.concat([df, df.iloc[:2]], ignore_index=True)
df.to_csv(folder / "raw_sales.csv", index=False)

print("Original Data:\n", df)
print("\nMissing Values:\n", df.isna().sum())
print("Duplicate Rows:", df.duplicated().sum())

df = df.drop_duplicates().copy()

for c in ["Units_Sold", "Unit_Price"]:
    df[c] = df[c].fillna(df[c].median())

for c in ["Region", "Category", "Product"]:
    df[c] = df[c].fillna(df[c].mode()[0])

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Data:\n", df)
print("\nLOC - Sales Above 3000:\n", df.loc[df["Total_Sales"] > 3000])
print("\nILOC - First Five Rows:\n", df.iloc[:5])

for c in ["Region", "Category"]:
    print(f"\nSales by {c}:\n", df.groupby(c)["Total_Sales"].agg(["sum","mean","count"]))

print("\nStatistical Summary:\n", df.describe())
print("\nRemaining Missing Values:", df.isna().sum().sum())
print("Remaining Duplicates:", df.duplicated().sum())

df.to_csv(folder / "cleaned_sales.csv", index=False)
print("CSV files generated successfully.")
