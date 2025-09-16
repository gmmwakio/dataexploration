# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#  Load and Explore Dataset

try:
    df = pd.read_csv("BEED_Data.csv")   # make sure file is in the same folder
    print("Dataset loaded successfully!\n")
except FileNotFoundError:
    print("Error: BEED_Data.csv not found. Please check the file path.")

# Display first few rows
print("First 5 rows of dataset:")
print(df.head())

# Dataset info
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Clean dataset: drop missing values (or you could fill them)
df = df.dropna()

# Basic Data Analysis

# Compute basic statistics of numerical columns
print("\nBasic Statistics:")
print(df.describe())

# (Replace 'CategoryColumn' with your actual categorical column, e.g., 'Gender' or 'Department')
if 'CategoryColumn' in df.columns:
    group_means = df.groupby("CategoryColumn").mean(numeric_only=True)
    print("\nAverage values per CategoryColumn:")
    print(group_means)
else:
    print("\nNo column named 'CategoryColumn' found. Replace with your actual categorical column.")

# Data Visualization

# 1. Line Chart: Example with first numerical column over index
num_cols = df.select_dtypes(include=['float64', 'int64']).columns
if len(num_cols) > 0:
    plt.figure(figsize=(10,6))
    plt.plot(df.index, df[num_cols[0]], label=num_cols[0])
    plt.title(f"Line Chart: {num_cols[0]} over Index")
    plt.xlabel("Index")
    plt.ylabel(num_cols[0])
    plt.legend()
    plt.show()

# 2. Bar Chart: Average of first numerical column grouped by first categorical column
cat_cols = df.select_dtypes(include=['object']).columns
if len(cat_cols) > 0 and len(num_cols) > 0:
    plt.figure(figsize=(8,6))
    sns.barplot(x=cat_cols[0], y=num_cols[0], data=df, estimator="mean")
    plt.title(f"Bar Chart: Average {num_cols[0]} by {cat_cols[0]}")
    plt.xlabel(cat_cols[0])
    plt.ylabel(f"Average {num_cols[0]}")
    plt.show()

# 3. Histogram: Distribution of first numerical column
if len(num_cols) > 0:
    plt.figure(figsize=(8,6))
    plt.hist(df[num_cols[0]], bins=15, edgecolor="black")
    plt.title(f"Histogram: {num_cols[0]} Distribution")
    plt.xlabel(num_cols[0])
    plt.ylabel("Frequency")
    plt.show()

# 4. Scatter Plot: Relationship between first two numerical columns
if len(num_cols) >= 2:
    plt.figure(figsize=(8,6))
    sns.scatterplot(x=num_cols[0], y=num_cols[1], hue=cat_cols[0] if len(cat_cols) > 0 else None, data=df)
    plt.title(f"Scatter Plot: {num_cols[0]} vs {num_cols[1]}")
    plt.xlabel(num_cols[0])
    plt.ylabel(num_cols[1])
    if len(cat_cols) > 0:
        plt.legend(title=cat_cols[0])
    plt.show()
