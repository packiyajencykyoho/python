import pandas as pd

data = """customer_id,name,city
101,Arun,Chennai
102,Priya,Mumbai
103,Rahul,chennai
105,Divya,Bangalore
"""
with open("customers.csv", "w") as file:
    file.write(data)

customers = pd.read_csv("customers.csv")
orders = pd.DataFrame({
    "order_id": ["1", "2", "3", "4", "5"],
    "customer_id": [101, 102, 101, 103, 104],
    "amount": [500, 600, 700, 300, 900]
})

inner = pd.merge(orders, customers, on="customer_id", how="inner")
print("Inner join rows:", len(inner))
print("(customer 104 dropped)")
print(inner)

left = pd.merge(customers, orders, on="customer_id", how="left")
no_orders = left[left["order_id"].isna()]
print("\nNo orders:")
for name in no_orders["name"]:
    print(name)

outer = pd.merge(orders, customers, on="customer_id", how="outer", indicator=True)
no_customer = outer[outer["_merge"] == "left_only"]
print("\nOrder without customer:")
for customer_id in no_customer["customer_id"]:
    print("customer_id", customer_id)

print("\nJoin Types Explanation:")
print("Inner Join: Use when you need only matching records from both datasets.")
print("Left Join: Use when you need all records from the left dataset.")
print("Outer Join: Use when you need all records from both datasets.")
