import os
import pandas as pd


def main():
  print("=== Task 3: Data Cleaning ===\n")

  # Load raw dataset
  csv_path = os.path.join(os.path.dirname(__file__), "student_performance.csv")
  df = pd.read_csv(csv_path)

  # --- BEFORE CLEANING ANALYSIS ---
  print("=========================================")
  print("BEFORE CLEANING DATASET ANALYSIS")
  print("=========================================")
  print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns")

  # 1. Identify & Count Missing Values
  print("\n1. Missing Values Check (isnull):")
  print(df.isnull())
  print("\n2. Missing Values Count per Column:")
  print(df.isnull().sum())

  # 3. Identify Duplicate Records
  print("\n3. Duplicate Records Count:", df.duplicated().sum())
  print("Duplicate Rows:\n", df[df.duplicated()])

  # Check data types before cleaning
  print("\n4. Data Types Before Cleaning:\n", df.dtypes)

  # --- DATA CLEANING PROCESS ---
  # 5. Remove duplicate records
  df_clean = df.drop_duplicates().copy()

  # 6. Fill missing values using column mean
  df_clean["Hours_Studied"] = df_clean["Hours_Studied"].fillna(
      round(df_clean["Hours_Studied"].mean(), 1)
  )
  df_clean["Marks"] = df_clean["Marks"].fillna(round(df_clean["Marks"].mean()))

  # 7. Correct inappropriate data types (convert Marks from float64 to int64, Result to category)
  df_clean["Marks"] = df_clean["Marks"].astype(int)
  df_clean["Result"] = df_clean["Result"].astype("category")
  df_clean.reset_index(drop=True, inplace=True)

  # --- AFTER CLEANING ANALYSIS ---
  print("\n=========================================")
  print("AFTER CLEANING DATASET ANALYSIS")
  print("=========================================")
  print(f"Cleaned Shape: {df_clean.shape[0]} rows, {df_clean.shape[1]} columns")
  print("\nMissing Values After Cleaning:\n", df_clean.isnull().sum())
  print("\nDuplicate Records After Cleaning:", df_clean.duplicated().sum())
  print("\nData Types After Cleaning:\n", df_clean.dtypes)

  # 8. Display the cleaned dataset
  print("\nCleaned Dataset:\n", df_clean.to_string())


if __name__ == "__main__":
  main()