import os
import pandas as pd


def main():
  print("=== Task 2: Pandas & Dataset Handling ===\n")

  # 1. Create a DataFrame from a Python dictionary
  sample_data = {
      "Course": ["Python for AI", "Machine Learning", "Deep Learning"],
      "Duration_Weeks": [2, 3, 4],
      "Difficulty": ["Beginner", "Intermediate", "Advanced"],
  }
  sample_df = pd.DataFrame(sample_data)
  print("1. Created Sample DataFrame:\n", sample_df)

  # 2. Load the CSV dataset
  csv_path = os.path.join(os.path.dirname(__file__), "student_performance.csv")
  df = pd.read_csv(csv_path)
  print("\n2. Loaded 'student_performance.csv' successfully!")

  # 3. Display first and last rows
  print("\n3a. First 5 rows (head):\n", df.head())
  print("\n3b. Last 5 rows (tail):\n", df.tail())

  # 4. Check rows and columns
  print(f"\n4. Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")
  print("Column Names:", list(df.columns))

  # 5. Check data types
  print("\n5. Data Types (dtypes):\n", df.dtypes)

  # 6. Find basic statistical information
  print("\n6. Basic Statistical Summary (describe):\n", df.describe())

  # 7. Select specific columns
  selected_cols = df[["Name", "Department", "Marks"]]
  print("\n7. Selected Columns (Name, Department, Marks):\n", selected_cols.head())

  # 8. Filter rows based on a condition (Marks > 80)
  high_scorers = df[df["Marks"] > 80]
  print("\n8. Filtered Rows (Students with Marks > 80):\n", high_scorers)


if __name__ == "__main__":
  main()