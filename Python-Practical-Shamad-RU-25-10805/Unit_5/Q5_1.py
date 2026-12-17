
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 5
# Question No: 5.1

import pandas as pd
import numpy as np

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115, 101, 105],

    "Date": ["2026-12-01", "2026-12-02", "2026-12-03",
             "2026-12-04", "2026-12-05", "2026-12-06",
             "2026-12-07", "2026-12-08", "2026-12-09",
             "2026-12-10", "2026-12-11", "2026-12-12",
             "2026-12-13", "2026-12-14", "2026-12-15",
             "2026-12-01", "2026-12-05"],

    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", np.nan, "East",
               "North", "North"],

    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 np.nan, "Electronics", "Clothing",
                 "Electronics", "Clothing"],

    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
                "Jacket", "Oil", "Mobile", "Laptop", "Shoes",
                "Laptop", "Jeans"],

    "Units_Sold": [2, 5, 10, 3, np.nan, 8, 4, 6, 12,
                   2, 3, 7, 5, 4, 6, 2, np.nan],

    "Unit_Price": [50000, 800, 60, 20000, 1500, 50,
                   15000, 2000, 45, np.nan, 2500, 120,
                   22000, 55000, 1800, 50000, 1500]
}

df = pd.DataFrame(data)

print("========== ORIGINAL DATA ==========")
print(df)

print("\nOriginal Rows:", len(df))

# Removing duplicate records
df = df.drop_duplicates()

print("\n========== AFTER REMOVING DUPLICATES ==========")
print(df)

print("\nRemaining Rows:", len(df))

# Handling missing values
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

# Converting Date column
df["Date"] = pd.to_datetime(df["Date"])

# Calculating total sales using Series alignment
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n========== CLEANED DATA ==========")
print(df)

# Filtering using loc
print("\n========== SALES ABOVE 10000 ==========")
print(df.loc[df["Total_Sales"] > 10000])

# Filtering using iloc
print("\n========== FIRST FIVE RECORDS ==========")
print(df.iloc[0:5])

# Region-wise summary
print("\n========== REGION-WISE SUMMARY ==========")

region_summary = df.groupby("Region").agg({
    "Total_Sales": ["sum", "mean", "count"]
})

print(region_summary)

# Category-wise summary
print("\n========== CATEGORY-WISE SUMMARY ==========")

category_summary = df.groupby("Category").agg({
    "Total_Sales": ["sum", "mean", "count"]
})

print(category_summary)

# Descriptive statistics
print("\n========== DESCRIPTIVE STATISTICS ==========")
print(df.describe())

print("\n========== PROGRAM COMPLETED ==========")
