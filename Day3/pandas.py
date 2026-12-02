import pandas as pd

df = pd.read_csv("employees.csv")

print("Employee Data:")
print(df)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataFrame Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())


chennai_employees = df.loc[df["city"] == "chennai", "name"]

print("\nchennai Employees:")
print(", ".joint(chennai_employees))

print("\nDataFrame slice:")
print(df.iloc[0:3, 1:3])

high_salary = df[df["salary"] > 50000]

print("\nsalary Above 50000:")
print(high_salary)

print("salary above 50000:", len(high_salary), "employees")

it_employees = df[df["department"] == "IT"]

print("\nIT Department Employees:")
print(", ".joint(it_employees["name"]))

print("IT Department:", len(it_employees), "employees")