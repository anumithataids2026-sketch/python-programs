# Experiment 8: Data Cleaning and EDA
# Using Pandas and Matplotlib

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from google.colab import files

# Upload CSV file
uploaded = files.upload()

# Read CSV file
df = pd.read_csv("Experiment-8-student-performance.csv")

print("\n--- ORIGINAL DATASET ---")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# Handle missing numerical values
num_cols = df.select_dtypes(include=np.number).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values
cat_cols = df.select_dtypes(include="object").columns

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Calculate average score
df["Average-Score"] = df[
    ["Assignment-Score", "Exam-Score"]
].mean(axis=1)

# Classify student performance
df["Performance"] = pd.cut(
    df["Average-Score"],
    bins=[-1, 50, 70, 88, 100],
    labels=[
        "Needs Improvement",
        "Average",
        "Good",
        "Excellent"
    ]
)

print("\n--- CLEANED DATASET ---")
print(df.head(10))

print("\nCleaned Dataset Shape:", df.shape)

# Statistical analysis
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe().round(2))

# Department-wise analysis
dept_analysis = df.groupby(
    "Department"
)["Exam-Score"].mean()

print("\n--- DEPARTMENT WISE AVERAGE ---")
print(dept_analysis.round(2))

# Performance distribution
print("\n--- PERFORMANCE DISTRIBUTION ---")
print(df["Performance"].value_counts())

# Visualization 1: Department-wise Average Score
plt.figure(figsize=(8, 5))

dept_analysis.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 2: Student Performance Distribution
plt.figure(figsize=(8, 5))

df["Performance"].value_counts().plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)

plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

print("\nData Cleaning and EDA Completed Successfully")
