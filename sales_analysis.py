# sales_analysis.py

# Import pandas library
import pandas as pd

# Step 1: Load the dataset
print("Loading dataset...")
df = pd.read_csv(r'C:\Users\Shreya\Documents\abc\New folder\sales_data.csv')

# Step 2: Explore Data
print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- Dataset Info ---")
print(df.info())

print("\n--- Shape of Dataset ---")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# Step 3: Data Cleaning

# Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Fill missing values (example: numeric columns with mean)
df.fillna(df.mean(numeric_only=True), inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

print("\nData cleaned successfully!")

# Step 4: Data Analysis

# Total Sales
total_sales = df['Total_Sales'].sum()

# Average Sales
average_sales = df['Total_Sales'].mean()

# Maximum and Minimum Sales
max_sales = df['Total_Sales'].max()
min_sales = df['Total_Sales'].min()

# Best-selling product
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

# Step 5: Report
print("\n--- Sales Analysis Report ---")
print(f"Total Revenue: ₹{total_sales:,.2f}")
print(f"Average Sales: ₹{average_sales:,.2f}")
print(f"Highest Sale: ₹{max_sales:,.2f}")
print(f"Lowest Sale: ₹{min_sales:,.2f}")
print(f"Best-Selling Product: {best_product}")

print("\nAnalysis Completed Successfully!")