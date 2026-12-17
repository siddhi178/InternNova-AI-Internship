import os
import matplotlib.pyplot as plt
import pandas as pd


def main():
  print("=== Task 5: Mini Project — Student Performance Data Analysis ===\n")

  # 1. Data Handling: Load Dataset & Inspect
  base_dir = os.path.dirname(__file__)
  df = pd.read_csv(os.path.join(base_dir, "student_performance.csv"))

  print("--- Dataset Info (Before Cleaning) ---")
  print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
  print("Important Columns:", list(df.columns))
  print("\nMissing Values:\n", df.isnull().sum())
  print("Duplicate Rows:", df.duplicated().sum())

  # 2. Data Cleaning: Remove Duplicates & Handle Missing Values
  df_clean = df.drop_duplicates().copy()
  df_clean["Hours_Studied"] = df_clean["Hours_Studied"].fillna(
      round(df_clean["Hours_Studied"].mean(), 1)
  )
  df_clean["Marks"] = (
      df_clean["Marks"].fillna(round(df_clean["Marks"].mean())).astype(int)
  )
  df_clean.reset_index(drop=True, inplace=True)

  print("\n--- Cleaned Dataset Summary ---")
  print(f"Cleaned Rows: {df_clean.shape[0]}, Columns: {df_clean.shape[1]}")

  # 3. Data Analysis: Key Metrics
  avg_marks = df_clean["Marks"].mean()
  highest_marks = df_clean["Marks"].max()
  lowest_marks = df_clean["Marks"].min()
  topper = df_clean.loc[df_clean["Marks"].idxmax(), "Name"]
  lowest_student = df_clean.loc[df_clean["Marks"].idxmin(), "Name"]

  pass_count = (df_clean["Result"] == "Pass").sum()
  fail_count = (df_clean["Result"] == "Fail").sum()

  print("\n--- Performance Analysis Metrics ---")
  print(f"Average Marks: {avg_marks:.2f}")
  print(f"Highest Marks: {highest_marks} ({topper})")
  print(f"Lowest Marks: {lowest_marks} ({lowest_student})")
  print(f"Number of Students Passed: {pass_count}")
  print(f"Number of Students Failed: {fail_count}")
  print(f"Pass Percentage: {(pass_count / len(df_clean)) * 100:.2f}%")

  # 4. Data Visualization (3 Charts)
  # Chart 1: Pass vs Fail Count (Bar Chart)
  result_counts = df_clean["Result"].value_counts()
  plt.figure(figsize=(6, 4.5))
  plt.bar(result_counts.index, result_counts.values, color=["#10B981", "#EF4444"])
  plt.title("Student Pass vs. Fail Count", fontsize=13, fontweight="bold")
  plt.xlabel("Result")
  plt.ylabel("Number of Students")
  plt.grid(axis="y", linestyle="--", alpha=0.5)
  plt.tight_layout()
  plt.savefig(os.path.join(base_dir, "mini_chart1_pass_fail.png"), dpi=150)
  plt.show()

  # Chart 2: Attendance vs Marks (Scatter Plot)
  plt.figure(figsize=(6.5, 4.5))
  plt.scatter(
      df_clean["Attendance"], df_clean["Marks"], color="#2563EB", s=85, alpha=0.85
  )
  plt.title("Attendance (%) vs. Marks Scored", fontsize=13, fontweight="bold")
  plt.xlabel("Attendance (%)")
  plt.ylabel("Marks")
  plt.grid(True, linestyle="--", alpha=0.5)
  plt.tight_layout()
  plt.savefig(
      os.path.join(base_dir, "mini_chart2_attendance_marks.png"), dpi=150
  )
  plt.show()

  # Chart 3: Department-wise Pass Distribution (Pie Chart)
  dept_counts = df_clean["Department"].value_counts()
  plt.figure(figsize=(6, 4.5))
  plt.pie(
      dept_counts.values,
      labels=dept_counts.index,
      autopct="%1.1f%%",
      colors=["#3B82F6", "#10B981", "#F59E0B", "#EF4444"],
      startangle=140,
  )
  plt.title("Student Distribution by Department", fontsize=13, fontweight="bold")
  plt.tight_layout()
  plt.savefig(os.path.join(base_dir, "mini_chart3_dept_pie.png"), dpi=150)
  plt.show()

  print("\nAll 3 Mini Project charts generated and saved in InternNova_Week2!")


if __name__ == "__main__":
  main()