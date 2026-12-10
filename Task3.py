import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).parent

# ==========================================
# REQUIREMENT 1: NUMPY ARRAY
# ==========================================

print("\n========== REQUIREMENT 1: NUMPY ==========")

# 4 students and 3 subjects
marks = np.array([
    [85, 90, 88],
    [78, 82, 80],
    [92, 89, 95],
    [70, 75, 72]
])

print("Marks Array:\n", marks)

print("Shape:", marks.shape)

# Student averages
student_avg = marks.mean(axis=1)
print("Student Averages:", student_avg)

# Subject averages
subject_avg = marks.mean(axis=0)
print("Subject Averages:", subject_avg)

# Add 5 grace marks using broadcasting
grace_marks = marks + 5
print("Grace Marks:\n", grace_marks)

# Weighted scores using dot product
weights = np.array([0.5, 0.3, 0.2])

weighted_scores = np.dot(grace_marks, weights)
print("Weighted Scores:", weighted_scores)


# ==========================================
# REQUIREMENT 2: PANDAS DATA ANALYSIS
# ==========================================

print("\n========== REQUIREMENT 2: PANDAS ==========")

df = pd.read_csv(BASE_DIR / "employees.csv")

print("\nEmployee Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())

print("\nUsing LOC:")
print(df.loc[0:2])

print("\nUsing ILOC:")
print(df.iloc[0:3])

print("\nEmployees with salary above 50000:")
print(df[df["salary"] > 50000])


# ==========================================
# REQUIREMENT 3: DATA CLEANING
# ==========================================

print("\n========== REQUIREMENT 3: DATA CLEANING ==========")

# Create 2 missing salary values
df.loc[df.index[:2], "salary"] = np.nan

# Add one duplicate row
duplicate_row = df.iloc[[2]].copy()

df = pd.concat(
    [df, duplicate_row],
    ignore_index=True
)

print("\nData Before Cleaning:")
print(df)

# Correct data types
df["id"] = pd.to_numeric(df["id"], errors="coerce")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

# Correct department names
df["department"] = (
    df["department"].astype(str).str.strip().str.title()
)

# Fill missing salary using median
median_salary = df["salary"].median()

df["salary"] = df["salary"].fillna(median_salary)

# Remove duplicate rows
df = df.drop_duplicates()

# Correct ID type
df["id"] = df["id"].astype(int)

print("\nCleaned Employee Data:")
print(df)

# Save cleaned data
df.to_csv(BASE_DIR / "cleaned_employees.csv", index=False)

print("\nCleaned data saved successfully!")


# Create departments.csv
departments = pd.DataFrame({
    "department": [
        "Sales",
        "HR",
        "IT",
        "Finance",
        "Marketing"
    ],
    "head": [
        "Arun",
        "Priya",
        "Rahul",
        "Karthik",
        "Meena"
    ],
    "budget": [
        500000,
        300000,
        800000,
        600000,
        250000
    ]
})

departments.to_csv(
    BASE_DIR / "departments.csv",
    index=False
)

print("Departments CSV created successfully!")


# ==========================================
# REQUIREMENT 4: GROUPBY AND MERGE
# ==========================================

print("\n========== REQUIREMENT 4: GROUPBY AND MERGE ==========")

# Group by department
summary = df.groupby("department").agg(
    headcount=("name", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

print("\nDepartment Summary:")
print(summary)

# Inner Join
inner_join = pd.merge(
    summary,
    departments,
    on="department",
    how="inner"
)

print("\nINNER JOIN:")
print(inner_join)

# Left Join
left_join = pd.merge(
    summary,
    departments,
    on="department",
    how="left"
)

print("\nLEFT JOIN:")
print(left_join)

# Outer Join
outer_join = pd.merge(
    summary,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print("\nOUTER JOIN:")
print(outer_join)

# Department with no employees
empty_departments = outer_join[
    outer_join["_merge"] == "right_only"
]

print("\nDepartments with no employees:")
print(empty_departments["department"].tolist())


# ==========================================
# REQUIREMENT 5: MATPLOTLIB CHARTS
# ==========================================

print("\n========== REQUIREMENT 5: CHARTS ==========")

# 1. BAR CHART

plt.figure(figsize=(8, 5))

plt.bar(
    summary["department"],
    summary["average_salary"],
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()

plt.savefig(BASE_DIR / "task3_bar.png")
plt.close()

print("Bar Chart Insight: IT has the highest average salary among the departments.")


# 2. HISTOGRAM

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    label="Employee Salary"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()

plt.savefig(BASE_DIR / "task3_histogram.png")
plt.close()

print("Histogram Insight: The chart shows the distribution of employee salaries.")


# 3. SCATTER PLOT

plt.figure(figsize=(8, 5))

plt.scatter(
    df["id"],
    df["salary"],
    label="Employees"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()

plt.savefig(BASE_DIR / "task3_scatter.png")
plt.close()

print("Scatter Insight: The chart compares employee IDs with their salaries.")


# 4. LINE CHART

plt.figure(figsize=(8, 5))

plt.plot(
    df["name"],
    df["salary"],
    marker="o",
    label="Employee Salary"
)

plt.title("Employee Salary Comparison")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

plt.savefig(BASE_DIR / "task3_line.png")
plt.close()

print("Line Chart Insight: The chart displays salary differences between employees.")


print("\n========== TASK 3 COMPLETED ==========")
print("All 5 requirements executed successfully!")
print("All 4 charts saved successfully!")
