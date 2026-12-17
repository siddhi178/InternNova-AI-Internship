import os
import matplotlib.pyplot as plt
import pandas as pd


def main():
  print("=== Task 4: Data Visualization with Matplotlib ===\n")

  # Load and clean dataset
  base_dir = os.path.dirname(__file__)
  df = pd.read_csv(os.path.join(base_dir, "student_performance.csv"))
  df = df.drop_duplicates().copy()
  df["Hours_Studied"] = df["Hours_Studied"].fillna(
      round(df["Hours_Studied"].mean(), 1)
  )
  df["Marks"] = df["Marks"].fillna(round(df["Marks"].mean())).astype(int)

  # 1. Bar Chart: Average Marks by Department
  dept_avg = df.groupby("Department")["Marks"].mean()
  plt.figure(figsize=(7, 4.5))
  plt.bar(
      dept_avg.index,
      dept_avg.values,
      color=["#2563EB", "#10B981", "#F59E0B", "#EF4444"],
  )
  plt.title("Average Student Marks by Department", fontsize=13, fontweight="bold")
  plt.xlabel("Department")
  plt.ylabel("Average Marks")
  plt.ylim(0, 105)
  plt.grid(axis="y", linestyle="--", alpha=0.5)
  plt.tight_layout()
  plt.savefig(os.path.join(base_dir, "chart1_bar_dept_marks.png"), dpi=150)
  plt.show()

  # 2. Line Chart: Marks Trend Across Student IDs
  df_sorted = df.sort_values("Student_ID")
  plt.figure(figsize=(8, 4.5))
  plt.plot(
      df_sorted["Name"],
      df_sorted["Marks"],
      marker="o",
      color="#2563EB",
      linewidth=2,
  )
  plt.title("Marks Comparison Across Students", fontsize=13, fontweight="bold")
  plt.xlabel("Student Name")
  plt.ylabel("Marks")
  plt.xticks(rotation=45)
  plt.grid(True, linestyle="--", alpha=0.5)
  plt.tight_layout()
  plt.savefig(os.path.join(base_dir, "chart2_line_student_marks.png"), dpi=150)
  plt.show()

  # 3. Histogram: Distribution of Student Marks
  plt.figure(figsize=(7, 4.5))
  plt.hist(df["Marks"], bins=5, color="#10B981", edgecolor="black", alpha=0.85)
  plt.title("Distribution of Student Marks", fontsize=13, fontweight="bold")
  plt.xlabel("Marks Range")
  plt.ylabel("Number of Students")
  plt.grid(axis="y", linestyle="--", alpha=0.5)
  plt.tight_layout()
  plt.savefig(os.path.join(base_dir, "chart3_hist_marks_dist.png"), dpi=150)
  plt.show()

  # 4. Scatter Plot: Hours Studied vs. Marks Scored
  plt.figure(figsize=(7, 4.5))
  plt.scatter(
      df["Hours_Studied"], df["Marks"], color="#7C3AED", s=80, alpha=0.85
  )
  plt.title("Hours Studied vs. Marks Scored", fontsize=13, fontweight="bold")
  plt.xlabel("Hours Studied per Day")
  plt.ylabel("Marks")
  plt.grid(True, linestyle="--", alpha=0.5)
  plt.tight_layout()
  plt.savefig(os.path.join(base_dir, "chart4_scatter_hours_marks.png"), dpi=150)
  plt.show()

  print("All 4 charts generated and saved in InternNova_Week2!")


if __name__ == "__main__":
  main()