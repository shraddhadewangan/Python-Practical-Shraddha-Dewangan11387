
# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 5
# Question No: 5.1

import pandas as pd
import numpy as np

# Create sales dataset with 18 transactions
data = {
    "Order_ID": range(101, 119),
    "Date": pd.date_range("2026-12-01", periods=18),
    "Region": [
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food"
    ],
    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile",
        "Jeans", "Wheat", "Mouse", "Shoes",
        "Oil", "Tablet", "Jacket", "Sugar",
        "Keyboard", "Tshirt", "Tea", "Monitor",
        "Cap", "Coffee"
    ],
    "Units_Sold": [
        2, 5, 10, np.nan, 4, 8, 3, 6,
        12, 2, np.nan, 9, 5, 7, 11, 3, 4, 6
    ],
    "Unit_Price": [
        50000, 800, 60, 15000, np.nan, 55,
        600, 1200, 140, 25000, 2000, 50,
        700, 500, 300, 18000, 400, 450
    ]
}

df = pd.DataFrame(data)

# Add 2 duplicate rows intentionally
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("===== ORIGINAL DATA =====")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Impute missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

# Calculate total sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n===== CLEANED DATA =====")
print(df)

# loc filtering
print("\nNorth Region Sales:")
print(df.loc[df["Region"] == "North"])

# iloc filtering
print("\nFirst Five Transactions:")
print(df.iloc[0:5])

# Group by Region
print("\n===== REGION SUMMARY =====")
region_summary = df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)
print(region_summary)

# Group by Category
print("\n===== CATEGORY SUMMARY =====")
category_summary = df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)
print(category_summary)

# Statistical description
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

# Save output
df.to_csv("Unit_5/cleaned_sales.csv", index=False)
region_summary.to_csv("Unit_5/region_summary.csv")
category_summary.to_csv("Unit_5/category_summary.csv")

print("\nAll sales reports saved successfully!")
