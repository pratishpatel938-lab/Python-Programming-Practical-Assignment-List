# Pratish patel (RU-25-11002)
from pathlib import Path
import pandas as pd

csv_path = Path("mobile_sales_data.csv")
df = pd.read_csv(csv_path)

# 1. Deduplicate & parse dates
df = df.drop_duplicates().reset_index(drop=True)
df["Inward Date"] = pd.to_datetime(df["Inward Date"], errors="coerce")
df["Dispatch Date"] = pd.to_datetime(df["Dispatch Date"], errors="coerce")

# 2. Defensive imputation
for col in ["Price", "Quantity Sold"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].median())

for col in ["Region", "Product", "Brand", "Core Specification", "SSD"]:
    if col in df.columns and df[col].isna().any():
        df[col] = df[col].fillna(df[col].mode(dropna=True).iloc[0])

# 3. Series alignment + Total_Sales
qty_aligned, price_aligned = df["Quantity Sold"].align(df["Price"], join="inner")
df["Total_Sales"] = qty_aligned * price_aligned

# 4. Filtering (.loc) and positional slice (.iloc)
high_value_north_laptops = df.loc[
    (df["Region"] == "North") & (df["Product"] == "Laptop") & (df["Total_Sales"] >= 500_000),
    ["Product Code", "Brand", "Quantity Sold", "Price", "Total_Sales"],
]
first_five_slice = df.iloc[:5, [0, 1, 4, 7, 10, df.columns.get_loc("Total_Sales")]]

# 5. Grouped summary & describe()
grouped = (
    df.groupby(["Region", "Product"], as_index=False)["Total_Sales"]
    .agg(total_sum="sum", mean_sales="mean", order_count="count")
    .sort_values(["Region", "Product"])
)
desc = df[["Price", "Quantity Sold", "Total_Sales"]].describe().round(2)

print(grouped.to_string(index=False))
print("\n", desc.to_string())