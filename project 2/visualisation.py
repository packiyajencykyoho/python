import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("employees.csv")

required_columns = [
    "employee_id", 
    "name", 
    "department", 
    "gender", 
    "age", 
    "salary"
]

for col in required_columns:
    if col not in df.columns:
        raise ValueError(f"Missing required column: {col}")

df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

df = df.dropna(
    subset=["employee_id", "name", "department", "gender", "age", "salary"]
).copy()

os.makedirs("reports/figures", exist_ok=True)

colors = {
    "blue": "#287885",
    "orange": "#F28E28",
    "green": "#59A14F",
    "red": "#E15759",
    "purple": "#9467BD"
}

plt.rcParams["figure.figsize"] = (9, 5)
plt.rcParams["font.size"] = 11
plt.rcParams["axes.titlesize"] = 1
department_salary = (
    df.groupby("department")["salary"]
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots()
bars = ax.bar(
    department_salary.index, 
    department_salary.values, 
    color=colors["blue"], 
    label="Average salary"
)

ax.set_title("Department-wise Average salary")
ax.set_xlabel("Department")
ax.set_ylabel("Average salary (INR)")
ax.legend(
ax.bar_label(
    bars, 
    labels=[f"{value:,.0f}" for value in department_salary.values], 
    padding=3 
)

fig.text(
    0.5, 0.02, 
    "Insight: The department with the tallest bar has the highest average", 
    ha="center", fontsize=10
)

plt.tight_layout(rect=[0, 0.09, 1, 1])
plt.savefig(
    "reports/figures/1_bar_chart.png", dpi=300, bbox_inches="tight"
)
plt.show()
plt.close()

fig, ax = plt.subplots()
ax.hist(
    df["salary"], bins=5, color=colors["green"], edgecolor="black", label="Employees"
)
ax.set_title("Employees salary Distribution")
ax.set_xlabel("salary (INR)")
ax.set_ylabel("Number of Employees")
ax.legend()

fig.text(
    0.5, 0.02, 
    "Insight: The histogram shows how employee salaries are distributed across salary ranges.", 
    ha="center", fontsize=10
)

plt.tight_layout(rect=[0, 0.09, 1, 1])
plt.savefig(
    "reports/figures/2_histogram.png", dpi=300, bbox_inches="tight"
)
plt.show()
plt.close()
fig, ax = plt.subplots()

gender_colors = {
    "Male": colors["blue"], 
    "Female": colors["orange"]
}

for gender, group in df.groupby("gender"):
    ax.scatter(
        group["age"], group["salary"], 
        color=gender_colors.get(gender, colors["purple"]), 
        label=gender, s=80, alpha=0.8
    )

ax.set_title("Age vs salary")
ax.set_xlabel("Age (Years)")
ax.set_ylabel("salary (INR)")
ax.legend(title="Gender")
ax.grid(True, alpha=0.3)

fig.text(
    0.5, 0.02, 
    "Insight: The scatter plot helps identify the relationship between employee age and salary.", 
    ha="center", fontsize=10
)

plt.tight_layout(rect=[0, 0.09, 1, 1])
plt.savefig(
    "reports/figures/3_scatter_plot.png", dpi=300, bbox_inches="tight"
)
plt.show()
plt.close()

sorted_salary = df["salary"].sort_values().reset_index(drop=True)
employee_rank = range(1, len(sorted_salary) + 1)

fig, ax = plt.subplots()
ax.plot(
    employee_rank, sorted_salary, color=colors["red"], 
    marker="o", linewidth=2, label="salary"
)
ax.set_title("Employees salary Trend (sorted values)")
ax.set_xlabel("Employee Rank (sorted by salary)")
ax.set_ylabel("salary (INR)")
ax.legend()
ax.grid(True, alpha=0.3)

fig.text(
    0.5, 0.02, 
    "Insight: salary values increase from the lowest-paid employee to the highest-paid employee.", 
    ha="center", fontsize=10
)

plt.tight_layout(rect=[0, 0.09, 1, 1])
plt.savefig(
    "reports/figures/4_line_chart.png", dpi=300, bbox_inches="tight"
)
plt.show()
plt.close()

fig, ax = plt.subplots()
ax.boxplot(
    df["salary"], patch_artist=True, 
    boxprops=dict(facecolor=colors["purple"]), 
    medianprops=dict(color="black", linewidth=2), 
    whiskerprops=dict(color=colors["blue"]), 
    capprops=dict(color=colors["blue"]), 
    flierprops=dict(
        marker="o",
        markerfacecolor=colors["orange"], 
        markersize=8
    )
)
ax.set_title("Employee salary Box plot")
ax.set_xlabel("All Employees")
ax.set_ylabel("salary (INR)")

ax.set_xticks([1])
ax.set_xticklabels(["salary"])

fig.text(
    0.5, 0.02, 
    "Insight: The box plot shows salary spread, median salary and potential outliers.", 
    ha="center", fontsize=10
)

plt.tight_layout(rect=[0, 0.09, 1, 1])
plt.savefig(
    "reports/figures/5_box_plot.png", dpi=300, bbox_inches="tight"
)
plt.show()
plt.close()

print("\nFIVE VISUALISATIONS COMPLETED")
print("=============================")
print("1. Bar chart - Saved")
print("2. Histogram - Saved")
print("3. Scatter plot - Saved")
print("4. Line Chart - Saved")
print("5. Box plot - Saved")
print("\nAll charts saved successfully!")
print("Location: reports/figures/")
