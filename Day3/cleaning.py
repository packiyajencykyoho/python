import pandas as pd

# Fixed the missing comma in the raw data string (row 2: 1,102) to ensure correct parsing
data = """order_id,customer_id,amount
1,101,500
1,102,
3,101,700
3,101,700
4,103,300
5,104,900
"""

with open("orders.csv", "w") as file:
    file.write(data)

df = pd.read_csv("orders.csv")
print("Original Data:")
print(df)

missing = df.isna().sum()
duplicates = df.duplicated().sum()
print("\nMissing:", missing["amount"], "Duplicates:", duplicates)

# Clean up data
df = df.drop_duplicates().copy()
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Calculate median and safely fill missing values
median_value = df["amount"].median()
df["amount"] = df["amount"].fillna(median_value)  # Fixed typo: 'def' changed to 'df'

df["order_id"] = df["order_id"].astype(str)

# Aggregate results
result = df.groupby("customer_id").agg(
    total=("amount", "sum"), 
    orders=("order_id", "count")
).reset_index()  # Added reset_index() to keep customer_id as a clean column

print("\nAggregated Result:")
print(result)
